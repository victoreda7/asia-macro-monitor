// GET  →  {ok, items}  lista de favoritos (Cache/favoritos.json no GitHub)
// POST {acao:"add", item} | {acao:"remove", id}  →  grava e devolve a lista
//
// O favorito guarda a manchete inteira, não só o id: o feed só segura 30
// dias, e a manchete favoritada tem de continuar lá depois de sair dele.
import { atualizarJson, autorizado, lerArquivo, semCache } from "./_comum.js";

const ARQUIVO = "Cache/favoritos.json";
const CAMPOS = ["id", "source_id", "source_name", "title_en", "title_original", "url",
  "published_utc", "region", "topics", "lang_original", "translated", "live_wire", "manual"];
const LIMITE = 1000;

function limpar(item) {
  const out = {};
  for (const k of CAMPOS) if (item[k] !== undefined) out[k] = item[k];
  return out;
}

export default async function handler(req, res) {
  if (!autorizado(req, res)) return;
  semCache(res);

  if (req.method === "GET") {
    try {
      const dados = JSON.parse(await lerArquivo(ARQUIVO));
      return res.status(200).json({ ok: true, items: dados.items || [] });
    } catch (e) {
      // arquivo ainda não existe: lista vazia, não erro
      if (/404/.test(e.message)) return res.status(200).json({ ok: true, items: [] });
      return res.status(502).json({ ok: false, error: e.message });
    }
  }
  if (req.method !== "POST") return res.status(405).json({ ok: false, error: "use GET ou POST" });

  let corpo;
  try { corpo = typeof req.body === "string" ? JSON.parse(req.body) : req.body || {}; }
  catch { return res.status(400).json({ ok: false, error: "corpo não é JSON" }); }

  const acao = corpo.acao;
  let mudar, msg;
  if (acao === "add") {
    const it = corpo.item || {};
    if (!it.id || typeof it.title_en !== "string" || !/^https?:\/\//.test(it.url || "")) {
      return res.status(400).json({ ok: false, error: "item precisa de id, title_en e url" });
    }
    const novo = { ...limpar(it), favoritado_em: new Date().toISOString() };
    mudar = (d) => {
      const lista = ((d && d.items) || []).filter((x) => x.id !== novo.id);
      return { items: [novo, ...lista].slice(0, LIMITE), updated_at_utc: new Date().toISOString() };
    };
    msg = `favorito: ${novo.title_en.slice(0, 60)}`;
  } else if (acao === "remove") {
    if (!corpo.id) return res.status(400).json({ ok: false, error: "falta id" });
    mudar = (d) => ({
      items: ((d && d.items) || []).filter((x) => x.id !== corpo.id),
      updated_at_utc: new Date().toISOString(),
    });
    msg = `favorito removido: ${corpo.id}`;
  } else {
    return res.status(400).json({ ok: false, error: "acao deve ser add ou remove" });
  }

  try {
    const final = await atualizarJson(ARQUIVO, mudar, msg);
    res.status(200).json({ ok: true, items: final.items });
  } catch (e) {
    res.status(502).json({ ok: false, error: e.message });
  }
}
