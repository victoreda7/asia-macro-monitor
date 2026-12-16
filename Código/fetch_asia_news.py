#!/usr/bin/env python3
"""
Asia Macro News Monitor — pipeline principal.

    python3 fetch_asia_news.py             coleta uma vez
    python3 fetch_asia_news.py --watch     loop a cada 300s
    python3 fetch_asia_news.py --no-live   pula Investing e TradingView
    python3 fetch_asia_news.py --explain   mostra por que cada manchete caiu
    python3 fetch_asia_news.py --check     testa as fontes, não grava nada

Ordem: coleta em paralelo → filtro macro → tradução → dedupe → grava
Cache/feed.json e regenera "Monitor de Notícias Macro.html".
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asia_config as cfg
import filters
import render_html
import sources
from filters import NewsItem
from translate import TranslationCache, detect_lang, resumo_uso, translate_items

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "Cache"
FEED_PATH = CACHE / "feed.json"
TRANSLATION_CACHE = CACHE / "translation_cache.json"
SEEN_CACHE = CACHE / "first_seen_cache.json"
MANUAL_PATH = CACHE / "manual_additions.json"
HTML_PATH = ROOT / "Monitor de Notícias Macro.html"

# Fração mínima de fontes respondendo para a coleta valer como boa. Abaixo
# disso o problema é a rede desta máquina, não as fontes — e uma coleta
# assim não pode passar por cima do que já estava bom no disco.
MIN_FONTES_OK_RATIO = 0.25
MIN_FONTES_OK_ABS = 3
# Folga para relógio de servidor adiantado: acima disso a data é considerada
# errada (fuso trocado na fonte) e o item usa a hora do primeiro encontro.
FUTURO_TOLERANCIA = timedelta(minutes=15)


# ---------------------------------------------------------------------------
# Data de primeira vista — para fontes sem pubDate
# ---------------------------------------------------------------------------

class SeenCache:
    """Trava a data de um item sem pubDate confiável no primeiro encontro.

    O RSS 1.0 do Nikkei Asia (e qualquer fonte parecida) não traz data
    nenhuma no item — só title e link. Sem isso, `to_iso(None)` caía para
    "agora", e a mesma matéria de duas semanas atrás voltava com "1 min"
    a cada coleta, para sempre: o item nunca envelhecia porque o próprio
    pipeline reescrevia a data dele em todo run. Este cache resolve isso
    lembrando quando a gente viu o item pela primeira vez e reusando essa
    data nas coletas seguintes, em vez de gerar uma nova a cada vez.
    """

    def __init__(self, path: Path):
        self.path = path
        self._data: dict[str, str] = {}
        self._dirty = False
        if path.exists():
            try:
                self._data = json.loads(path.read_text("utf-8"))
            except (json.JSONDecodeError, OSError):
                self._data = {}

    def get_or_set(self, key: str, now: datetime) -> datetime:
        cached = self._data.get(key)
        if cached:
            dt = filters.parse_dt(cached)
            if dt:
                return dt
        self._data[key] = now.isoformat()
        self._dirty = True
        return now

    def save(self) -> None:
        if not self._dirty:
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self._data, ensure_ascii=False), "utf-8")
        tmp.replace(self.path)
        self._dirty = False


# ---------------------------------------------------------------------------
FALHAS_PARA_ALERTA = 2   # coletas seguidas sem resposta até a fonte ficar vermelha
RETRADUZIR_MAX = 80   # herdados sem tradução reprocessados por coleta


# Feed anterior — o feed é acumulativo, não uma fotografia
# ---------------------------------------------------------------------------

def carregar_feed_anterior() -> dict:
    """Lê o feed.json que já está no disco. Nunca levanta: feed ilegível vira
    dicionário vazio e a coleta segue."""
    try:
        return json.loads(FEED_PATH.read_text("utf-8"))
    except (json.JSONDecodeError, OSError, ValueError):
        return {}


def itens_anteriores(feed: dict) -> list[NewsItem]:
    """Reidrata os itens da coleta anterior — menos os curados à mão.

    Cada coleta é uma fotografia rasa: RSS e Google News só mostram os
    últimos itens, então o que saiu da janela sumia do feed mesmo tendo
    poucas horas de vida. Somar o que já estava no disco faz de cada coleta
    um acréscimo em vez de uma substituição — e é isso que impede que uma
    coleta ruim (sem rede, fonte fora do ar) apague um feed bom.

    Item curado à mão fica de fora de propósito: ele volta inteiro de
    manual_additions.json a cada coleta, e reaproveitar a cópia antiga
    ressuscitaria justamente o que o curador tirou do arquivo.
    """
    campos = NewsItem.__dataclass_fields__
    saida: list[NewsItem] = []
    for row in feed.get("items", []) or []:
        if not isinstance(row, dict) or row.get("manual"):
            continue
        try:
            item = NewsItem(**{k: v for k, v in row.items() if k in campos})
        except (TypeError, ValueError):
            continue
        if item.region not in cfg.REGIONS:
            continue
        if filters.is_too_old(item.published_utc):
            continue
        saida.append(item)
    return saida


# ---------------------------------------------------------------------------
# Curadoria manual
# ---------------------------------------------------------------------------

def load_manual() -> tuple[list[NewsItem], list[str]]:
    """Lê Cache/manual_additions.json. Nunca apaga o arquivo — só lê e mistura.

    Devolve (itens, avisos). Entradas inválidas são puladas com aviso, não
    derrubam a carga: uma vírgula errada do curador não pode custar a coleta.
    """
    if not MANUAL_PATH.exists():
        return [], []
    try:
        data = json.loads(MANUAL_PATH.read_text("utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        return [], [f"manual_additions.json ilegível: {exc}"]

    rows = data.get("items", data) if isinstance(data, dict) else data
    if not isinstance(rows, list):
        return [], ["manual_additions.json: esperava uma lista em 'items'"]

    out, warns = [], []
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            warns.append(f"item {i}: não é objeto")
            continue
        title = (row.get("title_en") or "").strip()
        url = (row.get("url") or "").strip()
        region = (row.get("region") or "").strip().lower()
        if not title or not url:
            warns.append(f"item {i}: sem title_en ou url")
            continue
        if region not in cfg.REGIONS:
            warns.append(f"item {i}: region '{region}' inválida")
            continue
        topics = row.get("topics") or ["signaling"]
        topics = [t for t in topics if t in cfg.TOPIC_PATTERNS] or ["signaling"]
        out.append(NewsItem(
            source_id="manual_ia",
            source_name=row.get("source_name") or "Curadoria IA",
            title_en=title,
            title_original=row.get("title_original") or title,
            url=url,
            published_utc=filters.to_iso(filters.parse_dt(row.get("published_utc"))),
            region=region,
            topics=topics,
            lang_original=row.get("lang_original") or "en",
            translated=bool(row.get("title_original")
                            and row.get("title_original") != title),
            manual=True,
        ))
    return out, warns


# ---------------------------------------------------------------------------
# Pipeline
# ---------------------------------------------------------------------------

def aplicar_tetos(itens: list[NewsItem]) -> list[NewsItem]:
    """Corta o feed no tamanho final, com duas proteções.

    Item curado à mão nunca é cortado: alguém escolheu ele de propósito, e o
    corte por data eliminava justamente os mais valiosos — comunicado oficial
    de ministério é publicado uma vez por trimestre e fica velho rápido, mas
    não deixa de importar.

    E nenhuma fonte pode ocupar mais que PER_SOURCE_DAILY_CAP num mesmo dia,
    para que um wire tagarela não empurre para fora as fontes que publicam
    pouco e bem.

    O corte é feito do mais novo para o mais velho. Antes ele seguia a ordem
    de chegada (coleta nova primeiro, herdados depois): item velho que ainda
    aparecia no RSS — o BOJ lista semanas de comunicados — tomava a vaga de
    manchete de ontem que só existia no acumulado.
    """
    data = lambda i: (filters.parse_dt(i.published_utc)
                      or datetime.min.replace(tzinfo=timezone.utc))
    curados = [i for i in itens if i.manual]
    espaco = max(cfg.FEED_ITEM_CAP - len(curados), 0)

    por_fonte_dia: Counter = Counter()
    automaticos: list[NewsItem] = []
    for it in sorted((i for i in itens if not i.manual), key=data, reverse=True):
        chave = (it.source_id, (it.published_utc or "")[:10])
        if por_fonte_dia[chave] >= cfg.PER_SOURCE_DAILY_CAP:
            continue
        por_fonte_dia[chave] += 1
        automaticos.append(it)
        if len(automaticos) >= espaco:
            break

    juntos = curados + automaticos
    juntos.sort(
        key=lambda i: filters.parse_dt(i.published_utc)
        or datetime.min.replace(tzinfo=timezone.utc),
        reverse=True,
    )
    return juntos


def revalidar_herdados(herdados: list[NewsItem]) -> tuple[list[NewsItem], Counter, int]:
    """Reaplica as regras de país (e de fora-de-escopo) no feed acumulado.

    Sem isso, regra nova só valia para manchete nova: o que entrou antes
    ficava 30 dias no feed com a etiqueta errada. Usa o título original (é
    sobre ele que o filtro roda na entrada).
    """
    meta = sources.meta_por_fonte()
    padrao = {"scope": "global", "fixed_region": None}
    ficam: list[NewsItem] = []
    saidas: Counter = Counter()
    mudaram = 0
    for it in herdados:
        m = meta.get(it.source_id, padrao)
        region, motivo = filters.revalidar_regiao(
            it.title_original or it.title_en,
            scope=m["scope"], fixed_region=m["fixed_region"])
        if motivo:
            saidas[motivo] += 1
            continue
        if region != it.region:
            it.region = region
            mudaram += 1
        ficam.append(it)
    return ficam, saidas, mudaram


def run_once(include_live: bool = True, explain: bool = False, write: bool = True) -> dict:
    started = time.time()
    print("→ coletando fontes…", flush=True)
    raw, statuses = sources.collect_all(include_live=include_live)
    print(f"  {len(raw)} itens brutos de {len(statuses)} fontes "
          f"({sum(1 for s in statuses if not s.ok)} com problema)", flush=True)

    # Medido aqui, antes de a marcação de "fonte parada" lá embaixo mexer no
    # .ok: o que interessa neste ponto é quantas fontes a máquina conseguiu
    # alcançar de fato. Zero significa rede caída, não 41 sites fora do ar.
    responderam = sum(1 for s in statuses if s.ok)
    minimo_ok = max(MIN_FONTES_OK_ABS, int(len(statuses) * MIN_FONTES_OK_RATIO))
    degradada = responderam < minimo_ok

    kept: list[NewsItem] = []
    rejected = Counter()
    examples: dict[str, str] = {}
    newest_by_source: dict[str, datetime] = {}
    seen = SeenCache(SEEN_CACHE)
    now = datetime.now(timezone.utc)
    datas_futuras = 0

    for row, meta in raw:
        title = row.get("title", "")
        pub = filters.parse_dt(row.get("published"))
        if pub:
            sid = meta["source_id"]
            if sid not in newest_by_source or pub > newest_by_source[sid]:
                newest_by_source[sid] = pub
        extra = row.get("extra", "")
        reason = filters.reject_reason(
            title,
            scope=meta["scope"],
            fixed_region=meta["fixed_region"],
            domestic_jp=meta["domestic_jp"],
            extra=extra,
        )
        if reason:
            rejected[reason] += 1
            examples.setdefault(reason, title[:90])
            continue

        region, topics = filters.classify(
            title, scope=meta["scope"], fixed_region=meta["fixed_region"],
            domestic_jp=meta["domestic_jp"], extra=extra)
        if region not in cfg.REGIONS:
            rejected["sem-regiao"] += 1
            continue

        pub_dt = filters.parse_dt(row.get("published"))
        if pub_dt is not None and pub_dt > now + FUTURO_TOLERANCIA:
            # Fonte com fuso errado manda data no futuro, e o painel mostra
            # "agora" até o relógio alcançá-la (Kantei ficou 9 h assim em
            # 30/09). Data do futuro não vale: usa o primeiro encontro.
            datas_futuras += 1
            examples.setdefault("data-futura", f"{meta['source_id']}: {title[:70]}")
            pub_dt = None
        if pub_dt is None:
            # Sem data na fonte (RSS 1.0 do Nikkei e afins): trava no
            # primeiro encontro em vez de gerar "agora" de novo a cada run.
            seen_key = f"{meta['source_id']}|{filters.dedupe_key(title)}"
            pub_dt = seen.get_or_set(seen_key, now)
        published = filters.to_iso(pub_dt)
        if filters.is_too_old(published):
            rejected["antigo"] += 1
            continue

        kept.append(NewsItem(
            source_id=meta["source_id"],
            source_name=row.get("source_name") or meta["source_name"],
            title_en=title,
            title_original=title,
            url=row.get("url", ""),
            published_utc=published,
            region=region,
            topics=topics,
            live_wire=meta["live_wire"],
            # fonte que troca o título da mesma matéria (FT) manda um uid
            id=filters.id_estavel(meta["source_id"], row["uid"]) if row.get("uid") else "",
        ))

    print(f"→ filtro: {len(kept)} passaram, {sum(rejected.values())} descartados",
          flush=True)
    if datas_futuras:
        print(f"  ! {datas_futuras} item(ns) com data no futuro — usei a hora do primeiro "
              f"encontro (ex.: {examples.get('data-futura','')})", flush=True)
    if explain:
        for reason, n in rejected.most_common():
            print(f"    {reason:<16} {n:>5}   ex.: {examples.get(reason,'')}")

    # Fonte pode responder 200 e ainda assim estar parada. Marca as travadas
    # para elas aparecerem em vermelho no painel em vez de passarem por vivas.
    limite = datetime.now(timezone.utc) - timedelta(days=cfg.STALE_SOURCE_DAYS)
    paradas = 0
    for st in statuses:
        novo = newest_by_source.get(st.source_id)
        if novo:
            st.newest = novo.isoformat()
            if novo < limite and st.ok:
                st.ok = False
                st.error = f"parada desde {novo:%d/%m/%Y}"
                paradas += 1
    if paradas:
        print(f"  ! {paradas} fonte(s) respondem mas estão desatualizadas", flush=True)

    seen.save()

    manual, warns = load_manual()
    for w in warns:
        print(f"  ! {w}", flush=True)
    if manual:
        print(f"→ curadoria: +{len(manual)} itens manuais", flush=True)

    print("→ traduzindo títulos…", flush=True)
    cache = TranslationCache(TRANSLATION_CACHE)
    before = len(cache)
    translate_items(kept, cache)
    print(f"  {len(cache) - before} traduções novas, {len(cache)} em cache", flush=True)

    # Reclassifica tópicos com o título em inglês: um título japonês que só
    # entrou por 'signaling' pode revelar 'fiscal' depois de traduzido.
    for it in kept:
        if it.translated:
            richer = cfg.topics_of_title(it.title_en)
            if richer:
                it.topics = sorted(set(it.topics) | set(richer),
                                   key=cfg.TOPIC_ORDER.index)

    anterior = carregar_feed_anterior()
    herdados = itens_anteriores(anterior)
    if herdados:
        print(f"→ acumulado: {len(herdados)} itens de coletas anteriores", flush=True)
        herdados, saidas, mudaram = revalidar_herdados(herdados)
        if saidas or mudaram:
            resumo_saidas = ", ".join(f"{m} {n}" for m, n in saidas.most_common())
            print(f"  revalidação de país: {sum(saidas.values())} removidos "
                  f"({resumo_saidas or '—'}), {mudaram} trocaram de país", flush=True)

    # Herdado que ficou sem tradução (tradutor bloqueado no dia em que entrou)
    # ganha outra chance a cada coleta. Antes, uma falha valia para sempre:
    # o item atravessava as coletas seguintes com o título original.
    sem_traducao = [h for h in herdados if not h.translated and not h.manual
                    and detect_lang(h.title_original) not in ("en", "pt")]
    sem_traducao.sort(key=lambda h: h.published_utc or "", reverse=True)
    sem_traducao = sem_traducao[:RETRADUZIR_MAX]
    if sem_traducao:
        translate_items(sem_traducao, cache)
        refeitas = sum(1 for h in sem_traducao if h.translated)
        print(f"  {refeitas} de {len(sem_traducao)} títulos antigos traduzidos agora", flush=True)
        for it in sem_traducao:
            if it.translated:
                richer = cfg.topics_of_title(it.title_en)
                if richer:
                    it.topics = sorted(set(it.topics) | set(richer),
                                       key=cfg.TOPIC_ORDER.index)
    print(f"  tradutor: {resumo_uso()}", flush=True)

    # Ordem importa: o dedupe é estável e o item novo entra antes do herdado,
    # então a versão recém-coletada vence a cópia velha dela.
    merged = aplicar_tetos(filters.dedupe(kept + manual + herdados))
    by_region = Counter(i.region for i in merged)

    agora_iso = datetime.now(timezone.utc).isoformat()
    # generated_at_utc = última coleta que de fato alcançou as fontes. Numa
    # coleta degradada ele fica parado no valor anterior de propósito: é o
    # que faz o painel dizer "coleta há 5 h" em vez de "agora" com o feed
    # velho na tela. A tentativa em si fica em collected_at_utc.
    ultimo_bom = agora_iso if not degradada else (
        anterior.get("generated_at_utc") or agora_iso)

    # Falha de rede pontual não pinta a fonte de vermelho: só a segunda
    # coleta seguida sem resposta. Uma query do Google News que falha uma vez
    # volta 10 min depois, e o feed é acumulativo, então nada se perde — mas
    # o painel mostrava "1 fonte com problema" quase toda hora. "Parada desde"
    # (fonte que responde mas não traz nada novo) continua aparecendo na hora.
    falhas_antes = anterior.get("falhas_seguidas") or {}
    falhas_seguidas: dict[str, int] = {}
    for st in statuses:
        if st.ok or st.error.startswith("parada desde"):
            continue
        n = int(falhas_antes.get(st.source_id, 0)) + 1
        falhas_seguidas[st.source_id] = n
        if n < FALHAS_PARA_ALERTA and not degradada:
            st.ok = True
            st.error = f"falha pontual ({st.error}) — tenta de novo na próxima coleta"

    feed = {
        "generated_at_utc": ultimo_bom,
        "collected_at_utc": agora_iso,
        "degraded": degradada,
        "sources_ok": responderam,
        "sources_total": len(statuses),
        "count": len(merged),
        "by_region": {r: by_region.get(r, 0) for r in cfg.REGIONS},
        "elapsed_s": round(time.time() - started, 1),
        "sources": [s.to_dict() for s in statuses],
        "falhas_seguidas": falhas_seguidas,
        "items": [i.to_dict() for i in merged],
    }

    if write:
        CACHE.mkdir(parents=True, exist_ok=True)
        tmp = FEED_PATH.with_suffix(".tmp")
        tmp.write_text(json.dumps(feed, ensure_ascii=False, indent=1), "utf-8")
        tmp.replace(FEED_PATH)
        render_html.render(feed, HTML_PATH)
        print(f"→ gravado: {FEED_PATH.name} e {HTML_PATH.name}", flush=True)

    resumo = "  ".join(f"{cfg.REGION_FLAG[r]} {by_region.get(r,0)}" for r in cfg.REGIONS)
    if degradada:
        print(f"⚠ coleta incompleta: {responderam} de {len(statuses)} fontes responderam "
              f"(rede caída?) — feed anterior preservado", flush=True)
    print(f"✓ {len(merged)} manchetes em {feed['elapsed_s']}s   {resumo}", flush=True)
    return feed


def check_sources() -> int:
    """Testa cada fonte e imprime um relatório. Não grava nada."""
    _, statuses = sources.collect_all(include_live=True)
    bad = [s for s in statuses if not s.ok]
    for s in sorted(statuses, key=lambda x: (x.ok, x.name)):
        mark = "ok  " if s.ok else "FALHA"
        print(f"{mark} {s.name:<26} {s.count:>4}  {s.error}")
    print(f"\n{len(statuses) - len(bad)}/{len(statuses)} fontes respondendo.")
    return 1 if len(bad) > len(statuses) // 2 else 0


def main() -> int:
    p = argparse.ArgumentParser(description="Asia Macro News Monitor")
    p.add_argument("--watch", action="store_true", help="loop contínuo")
    p.add_argument("--interval", type=int, default=300, help="segundos entre coletas")
    p.add_argument("--no-live", action="store_true", help="pula Investing e TradingView")
    p.add_argument("--explain", action="store_true", help="mostra os motivos de descarte")
    p.add_argument("--check", action="store_true", help="só testa as fontes")
    args = p.parse_args()

    if args.check:
        return check_sources()

    if not args.watch:
        run_once(include_live=not args.no_live, explain=args.explain)
        return 0

    print(f"modo watch: a cada {args.interval}s. Ctrl+C para sair.\n", flush=True)
    while True:
        try:
            run_once(include_live=not args.no_live, explain=args.explain)
        except KeyboardInterrupt:
            print("\nencerrado.")
            return 0
        except Exception as exc:
            print(f"! erro na coleta: {type(exc).__name__}: {exc}", flush=True)
        try:
            time.sleep(args.interval)
        except KeyboardInterrupt:
            print("\nencerrado.")
            return 0


if __name__ == "__main__":
    raise SystemExit(main())
