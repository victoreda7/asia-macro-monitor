#!/usr/bin/env python3
"""
Saídas para o iPhone — roda logo depois de fetch_asia_news.py na coleta.

    python3 saida_iphone.py            gera Cache/widget.json e manda o aviso
    python3 saida_iphone.py --teste    mostra o aviso que sairia, sem enviar
    python3 saida_iphone.py --enviar-teste    manda um aviso de teste ao canal

1. Cache/widget.json: versão leve do feed (o widget do iPhone lê no máximo
   512 KB e o feed.json passa de 2 MB).
2. Aviso (pop-up) pelo ntfy: um só por coleta, com as manchetes novas dos
   países e temas abaixo. Só envia se NTFY_TOPICO existir no ambiente (secret
   do repositório). Nunca escreva o nome do canal aqui: o repositório é
   público e quem souber o nome pode mandar avisos para o celular.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

CACHE = Path(__file__).resolve().parent.parent / "Cache"
FEED_PATH = CACHE / "feed.json"
WIDGET_PATH = CACHE / "widget.json"
ESTADO_PATH = CACHE / "avisos_enviados.json"

# O que vira pop-up.
AVISO_PAISES = {"japan", "china"}
AVISO_TEMAS = {"monetary", "inflation", "activity"}
# Notícia que a fonte só publicou muito depois não vira aviso.
AVISO_IDADE_MAX = timedelta(hours=12)
AVISO_LINHAS = 6

WIDGET_ITENS = 30
NTFY_URL = "https://ntfy.sh/"
BRT = timezone(timedelta(hours=-3))
PAIS = {"japan": "Japão", "china": "China", "korea": "Coreia", "taiwan": "Taiwan"}
TEMA = {"monetary": "Monetária", "inflation": "Inflação", "activity": "Atividade"}


def quando(item: dict) -> datetime | None:
    try:
        d = datetime.fromisoformat(item["published_utc"].replace("Z", "+00:00"))
    except (KeyError, TypeError, ValueError, AttributeError):
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def endereco(item: dict) -> str:
    u = item.get("url") or ""
    return "https://" + u[7:] if u.startswith("http://") else u


def titulo(item: dict, maximo: int = 150) -> str:
    """Título sem espaços invisíveis do tradutor, cortado entre palavras."""
    t = " ".join((item.get("title_en") or "").replace("\u200b", "").split())
    return t if len(t) <= maximo else t[:maximo].rsplit(" ", 1)[0].rstrip(" ,.;:-—") + "…"


# Formas que o mercado usa, para a manchete caber inteira.
ABREVIA = [(re.compile(a), b) for a, b in (
    (r"\b([Tt]he )?Bank of Japan('s)?( \(BOJ\))?", r"BOJ\2"), (r"\b([Tt]he )?Bank of Korea('s)?( \(BOK\))?", r"BOK\2"),
    (r"\b([Tt]he )?People[’']s Bank of China( \(PBOC\))?", "PBOC"), (r"\b([Tt]he )?Ministry of Finance\b", "MOF"),
    (r"\bMinistry of Education, Culture, Sports, Science and Technology", "MEXT"),
    (r"\b[Pp]rime [Mm]inister\b", "PM"), (r"\bUnited States\b|\bU\.S\.", "US"), (r"(?<=\d) ?percent\b", "%"),
    (r"(?<=\d) [Bb]illion\b", "bn"), (r"(?<=\d) [Tt]rillion\b", "tn"), (r"(?<=\d) [Mm]illion\b", "mn"),
    (r"\byear[- ]on[- ]year\b|\bfrom a year (earlier|ago)\b", "YoY"), (r"\bmonth[- ]on[- ]month\b", "MoM"),
    (r"\binterest rate", "rate"), (r"\b[Ss]mall and medium-sized enterprises\b", "SMEs"), (r"\bfiscal year\b", "FY"),
)]


def titulo_curto(item: dict, maximo: int = 66) -> str:
    """Manchete que cabe inteira no widget: tira rótulos entre colchetes, nome
    da coluna ou agência no fim e, se ainda for longa, as frases seguintes."""
    cheio = t = titulo(item, 600)
    t = re.sub(r"^(\s*[\[【][^\]】]*[\]】]\s*)+", "", t)
    t = re.sub(r"\s+[—–|]\s+(Market Talk|[A-Z][\w .]{2,24})$", "", t)
    t = re.sub(r"\s*\([^()]{2,30}\)$", "", t)
    if len(t) > maximo:
        for padrao, forma in ABREVIA:
            t = padrao.sub(forma, t)
        for corte in (r"(?<=[a-z0-9%\"”])[.?!]\s+(?=[A-Z\"“])", r"\s+=\s+", r"\s+[—–|]\s+", r";\s+", r":\s+"):
            frase = re.split(corte, t)[0].strip()
            if 35 <= len(frase) < len(t):
                t = frase
            if len(t) <= maximo:
                break
    if len(t) < 15:
        t = cheio
    return titulo({"title_en": t.rstrip(" .")}, maximo)


def gravar(path: Path, dados) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(dados, ensure_ascii=False, separators=(",", ":")), "utf-8")
    tmp.replace(path)


def gerar_widget(feed: dict, agora: datetime) -> dict:
    datados = [(d, i) for i in feed["items"] if (d := quando(i)) and d <= agora + timedelta(minutes=15)]
    datados.sort(key=lambda par: par[0], reverse=True)
    dia = [(d, i) for d, i in datados if agora - d < timedelta(hours=24)]
    por_pais = Counter(i["region"] for _, i in dia)
    # 12 blocos de 2 h, do mais antigo ao mais novo.
    blocos = [0] * 12
    for d, _ in dia:
        atras = max(0, int((agora - d).total_seconds() // 7200))
        blocos[11 - min(atras, 11)] += 1
    return {
        "at": feed.get("generated_at_utc") or agora.isoformat(),
        "dia": {r: por_pais.get(r, 0) for r in PAIS},
        "blocos": blocos,
        "itens": [{
            "id": i["id"], "t": titulo_curto(i), "f": i["source_name"],
            "u": endereco(i), "p": int(d.timestamp() * 1000), "r": i["region"],
        } for d, i in datados[:WIDGET_ITENS]],
    }


def novas_para_aviso(feed: dict, vistos: set[str], agora: datetime) -> list[dict]:
    novas = []
    for i in feed["items"]:
        d = quando(i)
        if (i["id"] not in vistos and d and agora - d < AVISO_IDADE_MAX
                and i["region"] in AVISO_PAISES and AVISO_TEMAS & set(i.get("topics") or [])):
            novas.append((d, i))
    return [i for _, i in sorted(novas, key=lambda par: par[0], reverse=True)]


def montar_aviso(novas: list[dict]) -> dict:
    if len(novas) == 1:
        i = novas[0]
        tema = next((TEMA[t] for t in i["topics"] if t in TEMA), "")
        return {"title": f"{PAIS[i['region']]} · {tema}", "click": endereco(i),
                "message": f"{titulo(i, 300)}\n{i['source_name']}, {quando(i).astimezone(BRT):%H:%M}"}
    paises = " e ".join(PAIS[r] for r in PAIS if any(i["region"] == r for i in novas))
    linhas = [f"• {PAIS[i['region']]}: {titulo(i)}" for i in novas[:AVISO_LINHAS]]
    if len(novas) > AVISO_LINHAS:
        linhas.append(f"e mais {len(novas) - AVISO_LINHAS} no monitor")
    aviso = {"title": f"{len(novas)} notícias · {paises}", "message": "\n".join(linhas),
             "actions": [{"action": "view", "label": f"Abrir {n}ª", "url": endereco(i)}
                         for n, i in enumerate(novas[:3], 1)]}
    aviso["click"] = os.environ.get("PAINEL_URL") or endereco(novas[0])
    return aviso


def enviar(topico: str, aviso: dict) -> bool:
    corpo = json.dumps({"topic": topico, **aviso}).encode("utf-8")
    for tentativa in range(3):
        try:
            req = urllib.request.Request(NTFY_URL, data=corpo, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=10) as r:
                return 200 <= r.status < 300
        except Exception as e:  # rede, limite do ntfy: tenta de novo e, se não der, na próxima coleta
            print(f"  aviso: tentativa {tentativa + 1} falhou ({type(e).__name__} {getattr(e, 'code', '')})", flush=True)
            if tentativa < 2:
                time.sleep(3)
    return False


def main() -> int:
    if "--enviar-teste" in sys.argv:
        ok = enviar(os.environ.get("NTFY_TOPICO", "").strip(), {
            "title": "Teste · Ásia Macro", "message": "O pop-up do monitor está funcionando."})
        print("→ teste: " + ("enviado" if ok else "falhou"), flush=True)
        return 0 if ok else 1
    teste = "--teste" in sys.argv
    agora = datetime.now(timezone.utc)
    feed = json.loads(FEED_PATH.read_text("utf-8"))

    widget = gerar_widget(feed, agora)
    if not teste:
        gravar(WIDGET_PATH, widget)
    print(f"→ widget: {len(widget['itens'])} manchetes", flush=True)

    ids = [i["id"] for i in feed["items"]]
    try:
        vistos = set(json.loads(ESTADO_PATH.read_text("utf-8")))
    except (OSError, ValueError):
        vistos = None if not teste else set()
    topico = os.environ.get("NTFY_TOPICO", "").strip()

    # Primeira vez, ou aviso ainda desligado: só marca tudo como visto, para
    # não despejar o histórico no celular quando o canal for ligado.
    if not teste and (vistos is None or not topico):
        gravar(ESTADO_PATH, ids)
        print("→ aviso: " + ("sem NTFY_TOPICO, desligado" if not topico else "primeira coleta, nada enviado"), flush=True)
        return 0

    novas = novas_para_aviso(feed, vistos, agora)
    if teste:
        print(json.dumps(montar_aviso(novas), ensure_ascii=False, indent=1) if novas else "nada novo")
        return 0
    if novas and not enviar(topico, montar_aviso(novas)):
        pendentes = {i["id"] for i in novas}
        ids = [x for x in ids if x not in pendentes]
        print(f"→ aviso: falhou, {len(pendentes)} ficam para a próxima coleta", flush=True)
    else:
        print(f"→ aviso: {len(novas)} manchetes novas", flush=True)
    gravar(ESTADO_PATH, ids)
    return 0


if __name__ == "__main__":
    sys.exit(main())
