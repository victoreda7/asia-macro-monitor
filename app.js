// Ásia Macro — app de avisos. O ntfy entrega o push; este app só põe o nome e o ícone.
// O canal fica guardado no aparelho e nunca entra neste repositório, que é público.
const NTFY = "https://ntfy.sh";
// chave pública de push do ntfy.sh (https://ntfy.sh/config.js → web_push_public_key)
const CHAVE = "BEMjM0sNxh41x0a6Lz3YaqkJ7AUhZefxsOQgw-at69i0fM1CybVBcj7-QQXf4N_tPCgFnOXdRbQ5jrSrr9Yg9Lc";
const FEED = "https://raw.githubusercontent.com/victoreda7/asia-macro-monitor/main/Cache/widget.json";
const PAIS = { japan: "Japão", china: "China", korea: "Coreia", taiwan: "Taiwan" };
const $ = id => document.getElementById(id);
const mostrar = (id, sim) => { $(id).hidden = !sim; };
const estado = texto => { $("estado").textContent = texto; mostrar("estado", !!texto); };
const lerCanal = () => { try { return localStorage.getItem("canal") || ""; } catch { return ""; } };
const guardarCanal = c => { try { c ? localStorage.setItem("canal", c) : localStorage.removeItem("canal"); } catch {} };

const bytes = s => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/") + "=".repeat((4 - s.length % 4) % 4)), c => c.charCodeAt(0));

async function registrar(metodo, inscricao, canal) {
  const { endpoint, keys } = inscricao.toJSON();
  const r = await fetch(NTFY + "/v1/webpush", { method: metodo, body: JSON.stringify({ endpoint, auth: keys.auth, p256dh: keys.p256dh, topics: canal ? [canal] : [] }) });
  if (!r.ok) throw new Error("o ntfy respondeu " + r.status);
}

async function inscrever(canal) {
  const sw = await navigator.serviceWorker.ready;
  const inscricao = await sw.pushManager.getSubscription()
    || await sw.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: bytes(CHAVE) });
  await registrar("POST", inscricao, canal);
}

function tela() {
  const temPush = "serviceWorker" in navigator && "PushManager" in window && "Notification" in window;
  const ativo = temPush && !!lerCanal() && Notification.permission === "granted";
  mostrar("instalar", !temPush);
  mostrar("ativar", temPush && !ativo);
  mostrar("ativo", ativo);
  if (!$("canal").value) $("canal").value = lerCanal();
  return ativo;
}

$("form").addEventListener("submit", async e => {
  e.preventDefault();
  const canal = $("canal").value.trim().toLowerCase();
  if (!/^[-_a-z0-9]{1,64}$/.test(canal)) return estado("O nome do canal só tem letras, números e hífen.");
  // a permissão tem de ser pedida logo no toque, antes de qualquer espera
  const permissao = await Notification.requestPermission();
  if (permissao !== "granted") return estado("As notificações estão bloqueadas. Libere em Ajustes > Notificações > Ásia Macro.");
  estado("Ativando");
  try {
    await inscrever(canal);
    guardarCanal(canal);
    estado("");
    tela();
  } catch (erro) { estado("Não deu para ativar: " + erro.message + ". Tente de novo."); }
});

$("desligar").addEventListener("click", async () => {
  try {
    const inscricao = await (await navigator.serviceWorker.ready).pushManager.getSubscription();
    if (inscricao) { await registrar("DELETE", inscricao, "").catch(() => {}); await inscricao.unsubscribe(); }
  } finally { guardarCanal(""); tela(); }
});

async function manchetes() {
  try {
    const r = await fetch(FEED, { cache: "no-cache" });
    if (!r.ok) throw new Error(r.status);
    const agora = Date.now();
    const linhas = (await r.json()).itens.filter(i => /^https:\/\//.test(i.u)).map(i => {
      const a = Object.assign(document.createElement("a"), { href: i.u, target: "_blank", rel: "noopener" });
      const esq = document.createElement("span"), dir = document.createElement("span");
      const hora = Object.assign(document.createElement("b"), { textContent: new Date(i.p).toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" }) });
      if (agora - i.p < 3600000) hora.className = "novo";
      esq.append(hora, Object.assign(document.createElement("small"), { textContent: PAIS[i.r] || "" }));
      dir.append(Object.assign(document.createElement("span"), { className: "t", textContent: i.t }), document.createElement("br"), Object.assign(document.createElement("small"), { textContent: i.f }));
      a.append(esq, dir);
      const li = document.createElement("li"); li.append(a); return li;
    });
    $("lista").replaceChildren(...linhas);
  } catch { if (!$("lista").querySelector("a")) $("lista").innerHTML = "<li><p>Sem conexão agora</p></li>"; }
}

async function abrir() {
  if (navigator.clearAppBadge) navigator.clearAppBadge().catch(() => {});
  manchetes();
  // o ntfy esquece quem passa semanas sem abrir o app: renova a cada abertura
  if (tela()) inscrever(lerCanal()).catch(() => {});
}

if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});
document.addEventListener("visibilitychange", () => { if (!document.hidden) abrir(); });
abrir();
