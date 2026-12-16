// Recebe o push do ntfy e mostra com o nome e o ícone do Ásia Macro.
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil(self.clients.claim()));

self.addEventListener("push", e => {
  let d = {};
  try { d = e.data.json(); } catch {}
  const m = d.message || {};
  // O iPhone cancela a inscrição de quem recebe um push e não mostra nada: sempre mostra algo.
  let titulo = "Ásia Macro", corpo = "Há novidade no monitor.", url = "";
  if (d.event === "subscription_expiring") corpo = "Abra o app para continuar recebendo os avisos.";
  else if (m.event === "message" || m.message) { titulo = m.title || titulo; corpo = m.message || corpo; url = m.click || ""; }
  e.waitUntil(Promise.all([
    self.registration.showNotification(titulo, { body: corpo, icon: "icone-192.png", tag: m.id || "asia-macro", data: { url } }),
    self.navigator.setAppBadge ? self.navigator.setAppBadge().catch(() => {}) : null,
  ]));
});

self.addEventListener("notificationclick", e => {
  e.notification.close();
  const url = /^https:\/\//.test(e.notification.data?.url || "") ? e.notification.data.url : self.registration.scope;
  e.waitUntil(self.clients.openWindow(url));
});
