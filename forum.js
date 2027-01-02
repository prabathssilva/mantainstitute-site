// The Manta forum page. Everything people wrote is shown as text, never as HTML. The server is in the private repository mantaai-apps, aws/forum.
(() => {
  // Signed in, root holds the bar, the list at the side (side) and the open post (main), as in Piazza.
  let side, main;
  const root = document.getElementById("forum"), SIGN_IN = root.dataset.signin + "#forum";
  const FOLDERS = { introductions: "Introductions", application: "Application help", course: "Course questions" };
  const el = (tag, props = {}, ...kids) => {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(props)) if (v !== undefined && v !== false) k === "class" ? (n.className = v) : k.includes("-") ? n.setAttribute(k, v) : (n[k] = v);
    n.append(...kids.flat(Infinity).filter((k) => k != null && k !== false && k !== ""));
    return n;
  };
  const api = async (path, input) => {
    let r, out = {};
    try { r = await fetch("/api/forum/" + path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(input || {}), signal: AbortSignal.timeout(40000) }); out = await r.json(); } catch {}
    if (!r?.ok || !out) throw Object.assign(new Error(), { shown: out?.message || "We could not reach the forum. Please check your connection and try again.", status: r?.status });
    return out;
  };
  const problem = () => el("p", { class: "f-err", role: "alert" });
  const button = (text, work, cls = "f-btn", err) => {
    const b = el("button", { type: "button", class: cls, textContent: text, onclick: async () => {
      if (err) err.textContent = ""; b.disabled = true;
      try { await work(b); } catch (e) { if (e.status === 401) return signedOut(e.shown); if (err) err.textContent = e.shown || "Something went wrong. Please try again."; else alertLine(e.shown); } finally { b.disabled = false; }
    } });
    return b;
  };
  const alertLine = (text) => { const p = problem(); p.textContent = text || "Something went wrong. Please try again."; (main || root).prepend(p); p.scrollIntoView({ block: "center" }); };
  const label = (text, input) => el("label", { class: "f-field" }, el("span", {}, text), input);
  const when = (t) => { const m = (Date.now() - t) / 60000; return m < 1 ? "just now" : m < 60 ? `${Math.floor(m)} min ago` : m < 1440 ? `${Math.floor(m / 60)} h ago` : new Date(t).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" }); };
  const count = (n, one, many) => `${n} ${n === 1 ? one : many}`;

  // ---------- what people wrote: ``` code ```, `code`, $$ formula $$, \( formula \), \[ formula \] and links ----------
  let katex;
  const formula = (tex, big) => {
    const n = el(big ? "div" : "span", { class: "f-math" }, tex);
    katex ??= new Promise((ok, bad) => document.head.append(el("script", { src: "/katex.min.js", onload: ok, onerror: bad })));
    katex.then(() => window.katex.render(tex, n, { output: "mathml", displayMode: big, throwOnError: false, trust: false, maxExpand: 200, maxSize: 20 })).catch(() => {});
    return n;
  };
  function inline(text) {
    const out = []; let at = 0;
    for (const m of text.matchAll(/`([^`\n]+)`|\$\$([\s\S]+?)\$\$|\\\(([\s\S]+?)\\\)|https?:\/\/[^\s<>"'`]+/g)) {
      let all = m[0]; out.push(text.slice(at, m.index));
      if (m[1]) out.push(el("code", {}, m[1]));
      else if (m[2] || m[3]) out.push(formula((m[2] || m[3]).trim(), false));
      else { all = all.replace(/[.,;:!?)\]]+$/, ""); out.push(el("a", { href: all, target: "_blank", rel: "noopener noreferrer nofollow ugc" }, all)); }
      at = m.index + all.length;
    }
    return [...out, text.slice(at)];
  }
  function rich(text) {
    const box = el("div", { class: "f-body" });
    // As in Piazza, $$ x $$ inside a sentence stays in the sentence. On a line of its own, it is shown large.
    text.split(/(```[^\n`]*\n[\s\S]*?(?:```|$))/).forEach((part) => {
      const code = part.match(/^```([^\n]*)\n([\s\S]*?)\n?(?:```)?$/);
      if (code) { const b = button("Copy", async () => { await navigator.clipboard.writeText(code[2]); b.textContent = "Copied"; setTimeout(() => { b.textContent = "Copy"; }, 2000); }, "f-link"); return box.append(el("div", { class: "f-code-box" }, el("div", {}, el("span", {}, code[1].trim() || "code"), b), el("pre", { tabIndex: 0 }, el("code", {}, code[2])))); }
      part.split(/((?<=^|\n)[ \t]*(?:\$\$(?:(?!\$\$)[\s\S])+\$\$|\\\[[\s\S]+?\\\])[ \t]*(?=\n|$))/).forEach((bit, i) => {
        if (i % 2) box.append(formula(bit.trim().slice(2, -2).trim(), true));
        else for (const p of bit.split(/\n{2,}/)) if (p.trim()) box.append(el("p", {}, inline(p.trim())));
      });
    });
    return box;
  }

  // ---------- signing in ----------
  let me = null;
  const alone = (...kids) => { side = main = null; root.className = "f-alone"; root.replaceChildren(...kids.flat().filter(Boolean)); };
  const secret = (auto) => el("input", { type: "password", maxLength: 100, autocomplete: auto });
  const form = (work, text, err, ...fields) => { const b = button(text, work, "f-btn", err), run = b.onclick; b.type = "submit"; b.onclick = null; return el("form", { onsubmit: (e) => { e.preventDefault(); if (!b.disabled) run(); } }, fields, err, b); };
  const signedOut = (note) => {
    me = null; const err = problem(), name = el("input", { type: "text", maxLength: 40, autocomplete: "username", autocapitalize: "none" }), pass = secret("current-password");
    alone(note && note !== "Please sign in." ? el("p", { class: "f-note" }, note) : "", el("section", { class: "f-card" }, el("h2", {}, "Sign in"),
      form(async () => { await api("login", { name: name.value, password: pass.value }); history.replaceState(null, "", "#/"); await boot(); }, "Sign in", err, label("Forum name", name), label("Password", pass))),
    el("section", { class: "f-card" }, el("h3", {}, "First time here, or forgot your password?"), el("p", {}, "Students make their forum login in step 2 of the MantaAI application. Open the forum from there, and you can choose a new password too."), el("p", {}, el("a", { class: "f-btn quiet", href: SIGN_IN }, "Go to my application")), el("p", { class: "f-soft" }, "Not applied yet? ", el("a", { href: "/mantaai" }, "Read about MantaAI"), ".")));
  };
  function join(j) {
    const err = problem(), name = el("input", { type: "text", value: j.first || "", maxLength: 30, autocomplete: "username" }), pass = secret("new-password"), again = secret("new-password"), yes = el("input", { type: "checkbox" });
    alone(el("section", { class: "f-card" }, el("h2", {}, "Make your forum login"),
      el("ul", {}, el("li", {}, "Be kind, and ask anything. There are no silly questions."), el("li", {}, "Write in your own words. Don't share application answers."), el("li", {}, "Don't share phone numbers, addresses, passwords or NIC numbers, yours or anyone else's. Nobody from Manta will ask for them here.")),
      el("h3", {}, "What happens to what you write"),
      el("ul", {}, el("li", {}, "Everyone who signs in can read it, with the forum name you choose below. Moderators at Manta also see your application code."), el("li", {}, "Claude, an AI made by Anthropic, reads each post before others can. If it is unsure, a person at Manta looks first. Anthropic normally keeps what it reads for up to 30 days."), el("li", {}, "Posts are stored with Amazon Web Services (AWS) in the United States. You can delete your posts or your whole forum account at any time, and we delete them if your application is deleted. Recovery copies last up to 7 days more."), el("li", {}, "Your password is stored scrambled, so nobody at Manta can read it.")),
      j.canPost ? "" : el("p", { class: "f-note" }, "You are under 18, so you can read everything now. To write, your parent or guardian needs to agree first. Please write to info@mantainstitute.org."),
      form(async () => { if (pass.value !== again.value) throw { shown: "The two passwords are not the same." }; me = (await api("join", { agree: yes.checked, name: name.value, password: pass.value })).me; go("#/"); }, "Open the forum", err,
        label(j.minor ? "Forum name. Students see it, and you sign in with it. Use only your first name, or another name you like." : "Forum name. Students see it, and you sign in with it.", name), label("Password, at least 8 characters. Don't use your email password.", pass), label("The same password again", again), el("label", { class: "f-tick" }, yes, el("span", {}, "I agree to this use of what I write here.")))));
  }
  function invited(token) {
    const err = problem(), name = el("input", { type: "text", maxLength: 40, autocomplete: "name" });
    alone(el("section", { class: "f-card" }, el("h2", {}, "You are invited to help as a moderator"), el("p", {}, "You will see posts that Claude held or that students reported, and decide if others can see them. Some students are under 18, so please keep what you read here private. Students see your name and that you are from Manta. This works on this device for 30 days."),
      label("Your name", name), err, button("Start", async () => { await api("enter", { invite: token, name: name.value }); history.replaceState(null, "", "#/"); await boot(); }, "f-btn", err)));
  }

  // ---------- pages ----------
  const go = (hash) => { if (location.hash === hash) route(); else location.hash = hash; };
  const flag = (x) => x.state === "held" ? el("span", { class: "f-tag warn" }, x.mine ? "Only you can see this for now" : "Waiting for a moderator") : x.state === "hidden" ? el("span", { class: "f-tag warn" }, "Hidden") : "";
  const who = (x) => [el("b", {}, x.name || "Someone who left"), x.staff ? el("span", { class: "f-tag" }, "Manta") : "", " · ", when(x.at), x.edited ? " · edited" : "", x.code && !x.staff ? ` · ${x.code}${x.minor ? " · under 18" : ""}` : ""];
  const bar = () => el("div", { class: "f-bar" }, me.canPost ? button("New post", () => go("#/new")) : "", el("span", { class: "f-gap" }), me.mod ? el("a", { href: "#/moderate" }, `Moderate${me.queue ? ` (${me.queue})` : ""}`) : "", el("a", { href: "#/me" }, me.name));
  const told = (r, next) => { if (!r.note) return next(); draw(el("section", { class: "f-card" }, el("h2", {}, "Your post is saved"), el("p", {}, r.note), button("Go on", next))); };

  // Which posts this browser has opened, and how new they were then.
  let seen = {}; try { seen = JSON.parse(localStorage.getItem("forum-seen") || "{}"); } catch {}
  const saw = (x, last) => { seen[x] = last; const k = Object.keys(seen); if (k.length > 500) delete seen[k[0]]; try { localStorage.setItem("forum-seen", JSON.stringify(seen)); } catch {} };
  let folder = "", words = "", only = "", open = "";
  const back = () => el("a", { class: "f-back", href: "#/" }, "← All posts");
  const draw = (...kids) => main.replaceChildren(back(), ...kids.flat().filter(Boolean));
  function shell() {
    if (main) return root.querySelector(".f-bar").replaceWith(bar());
    side = el("nav", { class: "f-side", "aria-label": "Posts" }); main = el("section", { class: "f-main", "aria-live": "polite" });
    root.replaceChildren(bar(), el("div", { class: "f-app" }, side, main));
  }
  const group = (x) => { const d = Math.floor((new Date().setHours(24, 0, 0, 0) - (x.last || x.at)) / 864e5); return x.pinned ? "📌 Pinned" : d < 1 ? "Today" : d < 2 ? "Yesterday" : d < 7 ? "This week" : "Earlier"; };
  async function list(from = 0) {
    const r = await api("list", { folder, q: words, only, from });
    const item = (x) => { const fresh = !x.mine && !(seen[x.id] >= x.last); return el("li", {}, el("a", { href: "#/t/" + x.id, id: "s-" + x.id, class: fresh ? "new" : "", "aria-current": String(x.id === open) }, el("strong", {}, fresh ? el("span", { class: "f-dot", title: "New", role: "img", "aria-label": "New" }) : "", x.title), el("span", { class: "f-cut" }, x.body),
      el("small", {}, x.name || "Someone who left", " · ", when(x.last), x.replies ? ` · ${count(x.replies, "reply", "replies")}` : ""), x.kind === "question" ? el("span", { class: "f-tag" + (x.answered ? " ok" : "") }, x.answered ? "Answered" : "Question") : el("span", { class: "f-tag" }, x.staff ? "Announcement" : "Note"), flag(x))); };
    let box = side.querySelector(".f-groups");
    if (!from || !box) {
      const q = el("input", { type: "search", value: words, placeholder: "Search posts", "aria-label": "Search posts", maxLength: 100 }), pick = (now, set, all) => { const s = el("select", { onchange: () => { set(s.value); list().catch(fail); } }, all.map(([k, t]) => el("option", { value: k }, t))); s.value = now; return s; };
      const where = pick(folder, (v) => { folder = v; }, [["", "All sections"], ...Object.entries(FOLDERS)]), which = pick(only, (v) => { only = v; }, [["", "All posts"], ["open", "No answer yet"], ["mine", "My posts"]]);
      where.setAttribute("aria-label", "Section"); which.setAttribute("aria-label", "Which posts");
      side.replaceChildren(el("form", { class: "f-search", onsubmit: (e) => { e.preventDefault(); words = q.value.trim(); list().catch(fail); } }, q, el("button", { class: "f-btn quiet", type: "submit" }, "Search")), el("div", { class: "f-picks" }, where, which), box = el("div", { class: "f-groups" }));
      if (!r.topics.length) box.append(el("p", { class: "f-soft" }, words || only || folder ? "Nothing found here." : "Nothing here yet. Be the first to write."));
    }
    document.getElementById("f-more")?.remove();
    for (const x of r.topics) { const g = group(x); let ul = [...box.querySelectorAll("ul")].find((u) => u.dataset.g === g); if (!ul) { ul = el("ul", { class: "f-list" }); ul.dataset.g = g; box.append(el("h3", {}, g), ul); } ul.append(item(x)); }
    if (r.more) box.append(el("p", { id: "f-more" }, button("Show more", () => list(from + r.topics.length), "f-btn quiet")));
  }
  const welcome = () => draw(el("div", { class: "f-empty" }, el("h2", {}, `Hello, ${me.name}`), el("p", {}, "Choose a post on the left to read it here."), el("p", { class: "f-soft" }, me.canPost ? "Have a question? Search first, because someone may have asked it already. Then press New post." : "You can read everything. To write, your parent or guardian needs to agree first. Please write to info@mantainstitute.org.")));
  const KINDS = { question: ["Question", "You would like an answer."], note: ["Note", "News, an introduction or an idea to talk about."] };
  function editor({ title, body, folder: f, kind: k, name, small }, save, text) {
    const err = problem(), t = title === undefined ? null : el("input", { type: "text", value: title, maxLength: 140 }), b = el("textarea", { value: body, maxLength: 8000, rows: small ? 3 : 8 }), see = el("div", { class: "f-see", hidden: true });
    const s = f === undefined ? null : el("select", {}, el("option", { value: "" }, "Choose one"), Object.entries(FOLDERS).map(([k, v]) => el("option", { value: k }, v))); if (s) s.value = f;
    const group = "k" + Math.random(), kinds = t ? Object.entries(KINDS).map(([v, [n, more]]) => el("label", { class: "f-tick" }, el("input", { type: "radio", name: group, value: v, checked: v === k }), el("span", {}, el("b", {}, n), " ", more))) : [];
    // The preview follows the writing as soon as there is a formula or code in it.
    let wait; const look = () => { const on = /\$\$|`|\\[([]/.test(b.value); see.hidden = !on; if (on) see.replaceChildren(el("small", {}, "How it will look"), rich(b.value)); };
    b.oninput = () => { clearTimeout(wait); wait = setTimeout(look, 250); };
    const put = (a, z, example) => { const from = b.selectionStart, to = b.selectionEnd, mid = b.value.slice(from, to) || example, line = a.includes("\n") && from && b.value[from - 1] !== "\n" ? "\n" : ""; b.focus(); b.setRangeText(line + a + mid + z, from, to, "end"); const at = from + line.length + a.length; b.setSelectionRange(at, at + mid.length); look(); };
    const tool = (n, a, z, example) => el("button", { type: "button", onclick: () => put(a, z, example) }, n);
    look();
    return el("div", { class: "f-card" + (small ? " small" : "") }, kinds.length ? el("fieldset", { class: "f-kinds" }, el("legend", {}, "What is it?"), kinds) : "", s ? label("Where does it belong?", s) : "", t ? label("Title", t) : "",
      label(name || "Your post", b), el("div", { class: "f-put", role: "group", "aria-label": "Add to your text" }, tool("Formula", "$$ ", " $$", "x^2"), tool("Large formula", "$$\n", "\n$$\n", "\\int_0^1 x^2\\,dx = \\frac{1}{3}"), tool("Code", "`", "`", "code"), tool("Code block", "```python\n", "\n```\n", "print(\"Hello\")")),
      el("p", { class: "f-soft" }, "Formulas are LaTeX between $$ and $$, as in Piazza."), see, err, el("div", { class: "f-row" }, button(text, () => save({ title: t?.value, body: b.value, folder: s?.value, kind: kinds.map((n) => n.firstChild).find((n) => n.checked)?.value }), "f-btn", err)));
  }
  function write() { draw(el("h2", {}, "New post"), editor({ title: "", body: "", folder, kind: "question" }, async (v) => { const r = await api("post", v); list().catch(() => {}); told(r, () => go("#/t/" + r.id)); }, "Post")); }

  async function topic(id) {
    const { topic: x, replies } = await api("topic", { id }), again = async () => { await topic(id); await list(); };
    saw(x.id, x.last); const row = document.getElementById("s-" + x.id); row?.classList.remove("new"); row?.querySelector(".f-dot")?.remove();
    const asked = x.kind === "question", post = (p, ref, isTopic) => {
      const top = isTopic || !p.to, box = el("article", { class: (top ? "f-post" : "f-reply") + (p.id === x.answered ? " ok" : ""), id: "p-" + p.id });
      const tools = [
        isTopic || !asked || p.to || (!x.mine && !me.mod) || !p.body || p.state !== "shown" ? "" : button(p.id === x.answered ? "Not the answer" : "This answered it", async () => { await api("answer", { id, reply: p.id === x.answered ? "" : p.id }); await again(); }, "f-link"),
        p.mine && p.state !== "hidden" && me.canPost ? button("Edit", () => box.replaceChildren(editor({ title: isTopic ? p.title : undefined, body: p.body, kind: p.kind, small: !isTopic, name: isTopic ? "Your post" : "Your text" }, async (v) => { const r = await api("edit", { ref, ...v }); told(r, again); }, "Save")), "f-link") : "",
        (p.mine || me.mod) && p.body ? sure("Delete", "Delete for good?", async () => { await api("delete", { ref }); if (isTopic) { go("#/"); await list(); } else await again(); }) : "",
        !p.mine && p.name ? sure("Report", "Report this post?", async (b) => { await api("report", { ref }); b.replaceWith(el("span", { class: "f-soft" }, "Thank you. A moderator will look.")); }) : "",
        me.mod && p.body ? modTools(p, ref, again) : ""];
      box.append(...[p.id === x.answered ? el("span", { class: "f-tag ok" }, "This answered it") : "", flag(p), !p.body ? el("p", { class: "f-soft" }, "The person who wrote this deleted it.") : rich(p.body), el("small", {}, who(p)), el("div", { class: "f-tools" }, tools)].filter(Boolean));
      return box;
    };
    const under = (id) => replies.filter((r) => r.to === id), open = x.state === "shown" || me.mod, tops = replies.filter((r) => !r.to).sort((a, b) => (b.id === x.answered) - (a.id === x.answered));
    // One follow-up discussion, with its replies and a box to add one, which opens when it is needed.
    const thread = (r) => {
      const more = under(r.id), ref = `${x.id}/${r.id}`, may = r.mine || x.mine || me.mod, say = el("div", { class: "f-say" });
      const ask = button("Reply to this", () => { const e = editor({ body: "", small: true, name: "Your reply" }, async (v) => { const a = await api("reply", { id, to: r.id, body: v.body }); told(a, again); }, "Reply"); say.replaceChildren(e); e.querySelector("textarea").focus(); }, "f-btn quiet small"); if (me.canPost && open && r.state === "shown") say.append(ask);
      return el("section", { class: "f-thread" + (r.resolved ? " done" : "") }, asked ? "" : el("div", { class: "f-state" }, el("span", { class: "f-tag" + (r.resolved ? " ok" : " warn") }, r.resolved ? "Resolved" : "Open"), may ? button(r.resolved ? "Open it again" : "Mark as resolved", async () => { await api("resolve", { ref, on: !r.resolved }); await again(); }, "f-link") : ""),
        post(r, ref, false), more.length ? el("div", { class: "f-under" }, more.map((m) => post(m, `${x.id}/${m.id}`, false))) : "", say);
    };
    draw(el("p", { class: "f-soft" }, el("span", { class: "f-tag kind" }, asked ? "Question" : x.staff ? "Announcement" : "Note"), " ", x.pinned ? "📌 Pinned · " : "", FOLDERS[x.folder]), el("h2", {}, x.title), post(x, x.id, true),
      el("h3", {}, asked ? count(tops.length, "answer or follow-up", "answers and follow-ups") : count(tops.length, "follow-up discussion", "follow-up discussions")), ...tops.map(thread),
      !me.canPost ? el("p", { class: "f-note" }, "To write here, your parent or guardian needs to agree first. Please write to info@mantainstitute.org.") : open ? editor({ body: "", small: true, name: asked ? "Write an answer or a follow-up" : "Start a new follow-up discussion" }, async (v) => { const r = await api("reply", { id, body: v.body }); told(r, again); }, asked ? "Post it" : "Start discussion") : "");
  }
  // Asks once more in place, instead of a pop-up.
  function sure(text, ask, work) {
    const b = button(text, async () => { if (b.textContent !== ask) { b.textContent = ask; setTimeout(() => { b.textContent = text; }, 4000); return; } await work(b); }, "f-link");
    return b;
  }
  const modTools = (p, ref, after) => [p.state !== "shown" ? button("Show to everyone", async () => { await api("moderate", { ref, act: "show" }); await after(); }, "f-link") : button("Hide", async () => { await api("moderate", { ref, act: "hide" }); await after(); }, "f-link"),
    p.title !== undefined ? button(p.pinned ? "Unpin" : "Pin", async () => { await api("moderate", { ref, act: "pin" }); await after(); }, "f-link") : "",
    p.code && !p.staff ? sure("Block this person", "Block them from the forum?", async (b) => { await api("ban", { code: p.code, on: true }); const undo = button("Blocked. Undo", async () => { await api("ban", { code: p.code, on: false }); undo.remove(); }, "f-link"); b.replaceWith(undo); }) : ""];

  async function moderate() {
    const { posts } = await api("queue"); me.queue = posts.length; shell();
    const mods = me.owner ? (await api("mods")).mods : [], out = el("p", { class: "f-code", hidden: true }), err = problem();
    const act = (p, text, call, cls) => button(text, async () => { await call(); await moderate(); await list(); }, cls);
    draw(el("h2", {}, posts.length ? `Posts to look at (${posts.length})` : "Nothing to look at"),
      ...posts.map((p) => el("article", { class: "f-post" + (p.urgent ? " bad" : "") }, el("p", {}, el("span", { class: "f-tag warn" }, p.why), p.reports ? ` Reported ${count(p.reports, "time", "times")}` : ""), p.title ? el("h3", {}, p.title) : "", rich(p.body), el("small", {}, who(p), p.state === "shown" ? " · others can see it now" : " · others can't see it"),
        el("div", { class: "f-row" }, act(p, p.state === "shown" ? "It is fine" : "Show to everyone", () => api("moderate", { ref: p.ref, act: "show" }), "f-btn"), act(p, "Keep it hidden", () => api("moderate", { ref: p.ref, act: "hide" }), "f-btn quiet"), el("a", { href: "#/t/" + p.ref.split("/")[0] }, "Open")))),
      me.owner ? el("section", { class: "f-card" }, el("h3", {}, "Moderators"), el("p", {}, "Invite an adult you trust. They can read held posts, show, hide or delete posts, and block people. They can't open applications."), mods.length ? el("ul", {}, mods.map((m) => el("li", {}, m.name, " ", sure("Remove", "Remove them and their posts?", async () => { await api("unmod", { code: m.id }); await moderate(); })))) : "", err,
        button("Make an invitation link", async () => { out.textContent = `${location.origin}/forum#invite=${(await api("invite")).token}`; out.hidden = false; }, "f-btn quiet", err), out, el("p", { class: "f-soft" }, "Each link works once, within 7 days. Send it only to the person it is for.")) : "");
  }
  function account() {
    const err = problem(), old = secret("current-password"), fresh = secret("new-password"), done = el("p", { class: "f-soft", role: "status" });
    draw(el("section", { class: "f-card" }, el("h2", {}, me.name), el("div", { class: "f-row" }, button("Sign out", async () => { await api("out"); signedOut(); }, "f-btn quiet"), me.mod ? "" : sure("Delete my forum account and all my posts", "This can't be undone. Press again to delete.", async () => { await api("leave"); signedOut("Your forum account and posts are deleted."); }))),
      me.mod ? "" : el("section", { class: "f-card" }, el("h3", {}, "Change my password"), form(async () => { done.textContent = ""; await api("password", { old: old.value, password: fresh.value }); old.value = fresh.value = ""; done.textContent = "Your new password is saved."; }, "Save the new password", err, label("Old password. Leave it empty if you just came from your application.", old), label("New password, at least 8 characters", fresh)), done));
  }
  const fail = (e) => { if (e.status === 401) return signedOut(e.shown); const kids = [el("p", { class: "f-err", role: "alert" }, e.shown || "Something went wrong."), button("Try again", boot)]; if (main) draw(...kids); else alone(...kids); };
  async function route() {
    if (!me) return;
    const [, page, id] = location.hash.split("/"), first = !main, was = open; open = page === "t" && id ? id : "";
    shell(); root.className = page && !(page === "new" && !me.canPost) ? "f-read" : "f-pick";
    document.getElementById("s-" + was)?.setAttribute("aria-current", "false"); document.getElementById("s-" + open)?.setAttribute("aria-current", "true");
    try {
      await Promise.all([first ? list() : 0, page === "t" && id ? topic(id) : page === "new" && me.canPost ? write() : page === "moderate" && me.mod ? moderate() : page === "me" ? account() : welcome()]);
      if (root.getBoundingClientRect().top < 0) root.scrollIntoView();
    } catch (e) { fail(e); }
  }
  async function boot() {
    const h = new URLSearchParams(location.hash.slice(1));
    if (h.has("invite")) return invited(h.get("invite"));
    try {
      if (h.has("pass")) { const pass = h.get("pass"); history.replaceState(null, "", "#/"); await api("enter", { pass }); }
      const r = await api("me"); if (r.join) return join(r.join);
      me = r.me; await route();
    } catch (e) { fail(e); }
  }
  addEventListener("hashchange", () => { if (/^#(pass|invite)=/.test(location.hash)) boot(); else route(); });
  boot();
})();
