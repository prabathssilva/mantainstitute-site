// MantaAI chat box. Loaded only on /mantaai:
// <script src="/manta-chat.js" data-endpoint="https://..." defer></script>
(() => {
  const endpoint = document.currentScript?.dataset.endpoint?.replace(/\/$/, "");
  const EMAIL = "info@mantainstitute.org", MAX = 1000;
  const el = (tag, props = {}, ...kids) => {
    const n = Object.assign(document.createElement(tag), props);
    n.append(...kids);
    return n;
  };

  // window.mantaChatAsk lets the preview page stand in for the server.
  const post = async (path, data) => {
    const r = await fetch(endpoint + path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data), signal: AbortSignal.timeout(50000) });
    const body = await r.json().catch(() => ({}));
    if (!r.ok) throw Object.assign(new Error(body.message || ""), { shown: body.message, code: body.error, id: body.id });
    return body;
  };
  const ask = window.mantaChatAsk || ((data) => post("/chat", data));
  const forget = window.mantaChatForget || ((id) => post("/forget", { id }));

  document.head.append(el("style", { textContent: `
.mc-open{position:fixed;right:20px;bottom:20px;z-index:30;border:0;border-radius:999px;padding:14px 22px;background:#1f5c66;color:#fff;font:600 1rem/1.2 var(--sans,sans-serif);cursor:pointer;box-shadow:0 4px 16px rgba(27,35,40,.25)}
.mc-open:hover{background:#15434b}
.mc{position:fixed;right:20px;bottom:20px;z-index:31;width:min(400px,calc(100vw - 24px));height:min(620px,calc(100dvh - 40px));display:flex;flex-direction:column;background:#fbf8ee;color:#1b2328;border:1px solid #ddd5bf;border-radius:10px;box-shadow:0 10px 40px rgba(27,35,40,.28);font:400 16px/1.5 var(--sans,sans-serif);overflow:hidden}
.mc[hidden],.mc [hidden],.mc-open[hidden]{display:none}
.mc *{box-sizing:border-box}
.mc-head{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:12px 8px 12px 16px;background:#1f5c66;color:#fff}
.mc-head b{display:block;font-family:var(--serif,serif);font-size:1rem}
.mc-head small{font-size:.85rem}
.mc-head button{width:44px;height:44px;border:0;background:none;color:#fff;font-size:1.6rem;line-height:1;cursor:pointer;border-radius:4px}
.mc-intro,.mc-log{flex:1;overflow-y:auto;padding:16px}
.mc p{margin:0 0 .8em}
.mc-intro label{display:flex;gap:10px;align-items:flex-start;margin:0 0 .8em;cursor:pointer}
.mc-intro input{width:20px;height:20px;margin:2px 0 0;flex:none;accent-color:#1f5c66}
.mc details{margin:0 0 1em;font-size:.95rem}.mc summary{cursor:pointer;color:#1f5c66;font-weight:600;padding:6px 0}
.mc-go{min-height:44px;border:0;border-radius:4px;padding:10px 18px;background:#1f5c66;color:#fff;font:inherit;font-weight:600;line-height:1.2;cursor:pointer}
.mc-go:hover{background:#15434b}.mc-go:disabled{opacity:.5;cursor:default}
.mc-msg{max-width:88%;width:fit-content;margin:0 0 12px;padding:9px 13px;border-radius:10px;white-space:pre-wrap;overflow-wrap:anywhere;background:#fff;border:1px solid #ddd5bf}
.mc-msg.me{margin-left:auto;background:#1f5c66;border-color:#1f5c66;color:#fff}
.mc-msg.info{background:none;border-style:dashed;color:#4a555c}
.mc-chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}
.mc-chips button{border:1.5px solid #1f5c66;background:none;color:#1f5c66;border-radius:999px;padding:9px 14px;min-height:44px;font:inherit;font-weight:600;font-size:.95rem;line-height:1.2;text-align:left;cursor:pointer}
.mc-foot{border-top:1px solid #ddd5bf;padding:10px 12px;background:#f3eedd}
.mc-row{display:flex;gap:8px;align-items:flex-end}
.mc textarea{flex:1;min-width:0;min-height:44px;max-height:120px;resize:none;border:1px solid #8a8570;border-radius:4px;padding:9px 11px;font:inherit;background:#fff;color:inherit}
.mc-under{display:flex;justify-content:space-between;gap:10px;align-items:center;font-size:.85rem;color:#4a555c}
.mc-under button{border:0;background:none;color:#1f5c66;font:inherit;font-weight:600;text-decoration:underline;min-height:36px;padding:0;cursor:pointer;flex:none}
.mc :focus-visible,.mc-open:focus-visible{outline:3px solid #c98a1b;outline-offset:2px}
@media(max-width:480px){.mc{right:0;bottom:0;width:100vw;height:100dvh;border:0;border-radius:0}}` }));

  const open = el("button", { className: "mc-open", type: "button", textContent: "Ask a question" });
  const close = el("button", { type: "button", textContent: "×", ariaLabel: "Close chat" });
  const age = el("input", { type: "checkbox", id: "mc-age" });
  const keep = el("input", { type: "checkbox", id: "mc-keep" });
  const start = el("button", { type: "button", className: "mc-go", textContent: "Start chat", disabled: true });
  const intro = el("div", { className: "mc-intro" },
    el("p", {}, "Ask about the free AI course: who it is for, what you need, and how it is paid for."),
    el("p", {}, el("strong", { textContent: "You will be talking to an AI, not a person. " }), "It can make mistakes, so trust this page over the chat. It can't take applications."),
    el("p", {}, "Please don't type ID or exam index numbers, phone numbers or passwords."),
    el("label", {}, age, el("span", { textContent: "I am 16 or older." })),
    el("label", {}, keep, el("span", { textContent: "Optional: Manta Institute may keep this chat for up to 30 days and read it to improve its answers." })),
    el("details", {}, el("summary", { textContent: "What happens to what you type" }),
      el("p", {}, "Manta Institute, Arizona, USA, runs this chat. Your messages go to Claude, an AI service made by Anthropic in the USA, so it can answer. Anthropic may hold them for a limited time under its own rules."),
      el("p", {}, "If you leave the second box empty, our copy is deleted about 2 to 3 hours after your last message. If you tick it, our copy is deleted within about 30 days. Your internet address is kept only in scrambled form, for about a day, to stop misuse."),
      el("p", {}, "Chats are stored with Cloudflare in the USA. After we delete a chat, its system could still restore it for up to 30 days. We don't do that."),
      el("p", {}, `“Delete chat” removes our copy straight away. For questions about your data, write to ${EMAIL}. You can also complain to Sri Lanka's Data Protection Authority.`)),
    start);
  const log = el("div", { className: "mc-log", hidden: true, role: "log", ariaLive: "polite", ariaLabel: "Chat messages", tabIndex: 0 });
  const box = el("textarea", { id: "mc-box", rows: 1, maxLength: MAX, placeholder: "Type your question", ariaLabel: "Your question" });
  const send = el("button", { type: "button", className: "mc-go", textContent: "Send" });
  const wipe = el("button", { type: "button", textContent: "Delete chat" });
  const foot = el("div", { className: "mc-foot", hidden: true }, el("div", { className: "mc-row" }, box, send),
    el("div", { className: "mc-under" }, el("span", { textContent: "AI answers can be wrong." }), wipe));
  const panel = el("section", { className: "mc", hidden: true, role: "dialog", ariaLabel: "MantaAI chat" },
    el("div", { className: "mc-head" }, el("div", {}, el("b", { textContent: "MantaAI assistant" }), el("small", { textContent: "AI chat, not a person" })), close),
    intro, log, foot);
  document.body.append(open, panel);

  let id = null, busy = false, round = 0;
  const say = (text, kind = "") => {
    const n = el("div", { className: `mc-msg ${kind}`, textContent: text });
    log.append(n);
    log.scrollTop = log.scrollHeight;
    return n;
  };
  const STARTERS = ["Who can apply?", "What do I need?", "How do I apply?", "Is it really free?"];
  const begin = () => {
    round++; id = null; busy = false; send.disabled = false;
    log.replaceChildren();
    say("Hello! What would you like to know about MantaAI?");
    log.append(el("div", { className: "mc-chips" }, ...STARTERS.map((q) => el("button", { type: "button", textContent: q, onclick: () => submit(q) }))));
  };
  const submit = async (text) => {
    text = text.trim();
    if (!text || busy) return;
    const mine = round;
    busy = send.disabled = true;
    log.querySelector(".mc-chips")?.remove();
    say(text, "me");
    box.value = ""; box.style.height = "";
    const wait = say("Writing…", "info");
    try {
      const r = await ask({ id, message: text, age16: age.checked, keep: keep.checked });
      if (mine !== round) return void (r.id && forget(r.id).catch(() => {}));
      id = r.id;
      wait.remove();
      say(r.reply);
    } catch (e) {
      if (mine !== round) return;
      if (e.id) id = e.id;
      wait.remove();
      say(e.shown || `I can't answer right now. Please try again, or write to ${EMAIL}.`, "info");
      if (["long", "expired"].includes(e.code)) {
        log.append(el("div", { className: "mc-chips" }, el("button", { type: "button", textContent: "Start a new chat", onclick: begin })));
      } else box.value = text;
    }
    busy = send.disabled = false;
    log.scrollTop = log.scrollHeight;
  };

  const show = (on) => {
    panel.hidden = !on; open.hidden = on;
    if (!on) open.focus(); else (intro.hidden ? box : age).focus();
  };
  open.onclick = () => show(true);
  close.onclick = () => show(false);
  panel.addEventListener("keydown", (e) => e.key === "Escape" && show(false));
  age.onchange = () => { start.disabled = !age.checked; };
  start.onclick = () => { intro.hidden = true; log.hidden = foot.hidden = false; begin(); box.focus(); };
  send.onclick = () => submit(box.value);
  box.oninput = () => { box.style.height = "auto"; box.style.height = box.scrollHeight + 2 + "px"; };
  box.onkeydown = (e) => { if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); submit(box.value); } };
  wipe.onclick = async () => {
    const old = id;
    begin();
    if (!old) return;
    try { await forget(old); say("Your last chat was deleted.", "info"); }
    catch { say(`We could not delete it just now. Please write to ${EMAIL}.`, "info"); }
  };
})();
