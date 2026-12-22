// Builds class/index.html (interactive) and pdf/week-NN.pdf from lessons/*.md. No packages needed.
// node tools/build.mjs          page and PDFs
// node tools/build.mjs --no-pdf page only
import fs from "node:fs"; import path from "node:path"; import os from "node:os";
import { execFileSync } from "node:child_process"; import { fileURLToPath, pathToFileURL } from "node:url";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const p = (...a) => path.join(ROOT, ...a), read = (...a) => fs.readFileSync(p(...a), "utf8");
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const fail = (m) => { console.error("BUILD FAILED: " + m); process.exit(1); };
const hash = (s) => { let h = 5381; for (const c of s) h = ((h * 33) ^ c.codePointAt(0)) >>> 0; return h.toString(36); };

function inline(s) {
  const code = [];
  s = s.replace(/`([^`]+)`/g, (_, c) => `\u0000${code.push(c) - 1}\u0000`);
  s = esc(s).replace(/\[([^\]]+)\]\((https:\/\/[^)\s]+)\)/g, '<a href="$2">$1</a>').replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  return s.replace(/\u0000(\d+)\u0000/g, (_, i) => `<code>${esc(code[i])}</code>`);
}
const fields = (body, where, need) => {
  const o = {}; let k;
  for (const l of body.split("\n")) { const m = l.match(/^(Q|A|Why|Task|Hint|Answer):\s*(.*)$/); if (m) o[k = m[1]] = m[2]; else if (k && l.trim()) o[k] += "\n" + l; }
  for (const n of need) if (!o[n]?.trim()) fail(`${where}: missing "${n}:"`);
  return o;
};
const para = (s) => s.trim().split("\n").map(inline).join("<br>");
const BLOCK = {
  quiz(body, where) {
    const f = fields(body.replace(/^[-+] .*$/gm, ""), where, ["Q", "Why"]);
    const opts = [...body.matchAll(/^([-+]) (.*)$/gm)].map((m) => ({ ok: m[1] === "+", t: m[2] }));
    if (opts.length < 2 || opts.filter((o) => o.ok).length !== 1) fail(`${where}: a quiz needs 2 or more options and exactly one marked "+"`);
    return `<div class="quiz"><p class="q">${para(f.Q)}</p><div class="opts">${opts.map((o) => `<button type="button" data-ok="${o.ok ? 1 : 0}">${inline(o.t)}</button>`).join("")}</div><p class="why" hidden>${para(f.Why)}</p></div>`;
  },
  card(body, where, ctx) {
    const f = fields(body, where, ["Q", "A"]);
    return `<details class="card" data-card="${ctx.id}-${hash(f.Q)}"><summary>${para(f.Q)}</summary><div class="ans">${para(f.A)}</div></details>`;
  },
  try(body, where) {
    const f = fields(body, where, ["Task", "Answer"]);
    return `<div class="try"><p class="lab">Try it yourself</p><p>${para(f.Task)}</p>${f.Hint ? `<details><summary>Give me a hint</summary><p>${para(f.Hint)}</p></details>` : ""}<details><summary>Show one good answer</summary><p>${para(f.Answer)}</p></details></div>`;
  },
  flow(body, where) {
    const L = body.split("\n").filter((l) => l.trim());
    const get = (k) => L.find((l) => l.startsWith(k + ":"))?.slice(k.length + 1).trim();
    const nodes = (get("nodes") || "").split(",").map((x) => x.trim()).filter(Boolean);
    if (nodes.length < 2 || nodes.length > 6) fail(`${where}: a flow needs 2 to 6 nodes`);
    const steps = L.filter((l) => l.includes("->")).map((l) => {
      const m = l.match(/^(.+?)\s*->\s*(.+?):\s*(.+)$/); if (!m) fail(`${where}: bad step "${l}"`);
      const a = nodes.indexOf(m[1].trim()), b = nodes.indexOf(m[2].trim()); if (a < 0 || b < 0) fail(`${where}: step uses a name that is not in nodes: "${l}"`);
      return { a, b, t: m[3] };
    });
    if (!steps.length) fail(`${where}: a flow needs steps like "A -> B: text"`);
    return `<figure class="flow" style="--n:${nodes.length}"><figcaption>${esc(get("title") || "Step by step")}</figcaption><div class="track"><i class="dot"></i>${nodes.map((n) => `<span>${esc(n)}</span>`).join("")}</div><ol>${steps.map((s) => `<li data-a="${s.a}" data-b="${s.b}"><b>${esc(nodes[s.a])} to ${esc(nodes[s.b])}.</b> ${inline(s.t)}</li>`).join("")}</ol><div class="ctl"><button type="button" class="prev">Back</button><button type="button" class="next">Next step</button><span class="count"></span></div></figure>`;
  },
  mine(body) { return `<section class="mine"><p class="lab">In my own words</p>${md(body, "mine", {})}</section>`; },
};
function md(src, where, ctx) {
  const L = src.replace(/\r/g, "").split("\n"), out = []; let i = 0;
  const list = (ind) => {
    const ord = /^\s*\d+\. /.test(L[i]); let h = ord ? "<ol>" : "<ul>";
    while (i < L.length) {
      const m = L[i].match(/^(\s*)(?:-|\d+\.) (.*)$/); if (!m || m[1].length < ind) break;
      if (m[1].length > ind) { h = h.replace(/<\/li>$/, "") + list(m[1].length) + "</li>"; continue; }
      h += `<li>${inline(m[2])}</li>`; i++;
    }
    return h + (ord ? "</ol>" : "</ul>");
  };
  while (i < L.length) {
    const l = L[i]; let m;
    if (!l.trim()) { i++; continue; }
    if ((m = l.match(/^```(\w*)/))) {
      const from = i + 1; i++; while (i < L.length && !L[i].startsWith("```")) i++;
      if (i >= L.length) fail(`${where}: a \`\`\` block starting at line ${from} is never closed`);
      const body = L.slice(from, i).join("\n"); i++;
      out.push(BLOCK[m[1]] ? BLOCK[m[1]](body, `${where}, ${m[1]} block at line ${from}`, ctx) : `<pre><code>${esc(body)}</code></pre>`);
    } else if ((m = l.match(/^(#{1,4}) (.*)$/))) { const n = m[1].length; out.push(`<h${n}>${inline(m[2])}</h${n}>`); i++; }
    else if ((m = l.match(/^> \[!(key|trap|example)\]\s*(.*)$/))) {
      const t = [m[2]]; i++; while (i < L.length && L[i].startsWith(">")) t.push(L[i++].replace(/^>\s?/, ""));
      out.push(`<aside class="${m[1]}"><p class="lab">${{ key: "Remember", trap: "Common mistake", example: "Example" }[m[1]]}</p><p>${para(t.join("\n"))}</p></aside>`);
    } else if (l.startsWith(">")) { const t = []; while (i < L.length && L[i].startsWith(">")) t.push(L[i++].replace(/^>\s?/, "")); out.push(`<blockquote>${para(t.join("\n"))}</blockquote>`); }
    else if (l.startsWith("|")) {
      const rows = []; while (i < L.length && L[i].startsWith("|")) rows.push(L[i++].trim().replace(/^\||\|$/g, "").split(/(?<!\\)\|/).map((c) => inline(c.trim().replace(/\\\|/g, "|"))));
      const [h, , ...b] = rows; out.push(`<div class="scroll"><table><thead><tr>${h.map((c) => `<th>${c}</th>`).join("")}</tr></thead><tbody>${b.filter((r) => r.some(Boolean)).map((r) => `<tr>${r.map((c) => `<td>${c}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`);
    } else if (/^\s*(-|\d+\.) /.test(l)) out.push(list(l.match(/^\s*/)[0].length));
    else { const t = []; while (i < L.length && L[i].trim() && !/^(```|#{1,4} |>|\||\s*(-|\d+\.) )/.test(L[i])) t.push(L[i++]); out.push(`<p>${inline(t.join(" "))}</p>`); }
  }
  return out.join("\n");
}

const lessons = fs.readdirSync(p("lessons")).filter((f) => f.endsWith(".md")).sort().map((f) => {
  const m = read("lessons", f).match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/); if (!m) fail(`${f}: needs a header between --- lines`);
  const h = Object.fromEntries(m[1].split("\n").map((l) => [l.slice(0, l.indexOf(":")).trim(), l.slice(l.indexOf(":") + 1).trim()]));
  if (!/^w(0[1-9]|1\d|2[0-6])-[1-7][a-z]?$/.test(h.id || "")) fail(`${f}: id must look like w01-1`);
  if (f !== h.id + ".md" && !f.startsWith(h.id + "-")) fail(`${f}: the file name must start with its id, ${h.id}`);
  if (!h.title || !["ready", "done"].includes(h.status)) fail(`${f}: needs a title, and a status of ready or done`);
  return { ...h, week: +h.id.slice(1, 3), html: md(m[2], f, { id: h.id }) };
});
const dup = lessons.find((l, i) => lessons.findIndex((x) => x.id === l.id) !== i); if (dup) fail(`two lessons use the id ${dup.id}`);

const road = JSON.parse(read("context", "roadmap.json")), SL = [1, 2.5, 2.5, 1, 1, 1, 1], DN = ["Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"];
const weeks = road.weeks.map((w) => {
  let k = 0, u = 0; const t = w.tracks.sd, days = [];
  for (const i of t.items) if (i.hours) { (days[k] ??= { d: DN[k], items: [] }).items.push(i.text); u += i.hours; if (u >= SL[k]) { k++; u = 0; } }
  return { n: w.n, kind: t.title.split(":")[0], title: t.title.replace(/^\w+: /, ""), goal: t.items.find((i) => i.type === "milestone")?.text || "", days };
});
const repo = (() => { try { const m = execFileSync("git", ["remote", "get-url", "origin"], { cwd: ROOT, stdio: ["ignore", "pipe", "ignore"] }).toString().match(/[:/]([\w.-]+\/[\w.-]+?)(?:\.git)?\s*$/); if (!m) return ""; const sub = execFileSync("git", ["rev-parse", "--show-prefix"], { cwd: ROOT, stdio: ["ignore", "pipe", "ignore"] }).toString().trim(); return "https://github.com/" + m[1] + "/blob/main/" + sub; } catch { return ""; } })();
const J = (o) => JSON.stringify(o).replace(/</g, "\\u003c");

// PDFs first, so the page links only to files that exist
if (!process.argv.includes("--no-pdf")) {
  const chrome = [process.env.CHROME_PATH, "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser", "/usr/bin/google-chrome", "/usr/bin/google-chrome-stable", "/usr/bin/chromium", "/usr/bin/chromium-browser",
    ...["/opt/pw-browsers", path.join(os.homedir(), ".cache/ms-playwright")].flatMap((d) => fs.existsSync(d) ? fs.readdirSync(d).filter((x) => /^chromium-\d/.test(x)).flatMap((x) => ["chrome-linux/chrome", "chrome-linux64/chrome"].map((y) => path.join(d, x, y))) : [])].find((x) => x && fs.existsSync(x));
  if (!chrome) console.warn("NO PDF MADE: Chrome or Chromium was not found. Set CHROME_PATH, or run this where Chrome is installed.");
  else {
    const css = read("tools", "print.css"), tmp = fs.mkdtempSync(path.join(os.tmpdir(), "sdclass-"));
    for (const n of [...new Set(lessons.map((l) => l.week))]) {
      const w = weeks[n - 1], ls = lessons.filter((l) => l.week === n), name = `week-${String(n).padStart(2, "0")}`;
      const body = ls.map((l) => `<article><h1>${esc(l.title)}</h1>${l.html}</article>`).join("").replace(/<details/g, "<details open").replace(/ hidden>/g, ">");
      const html = `<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Week ${n}: ${esc(w.title)}</title><style>${css}</style><header>Week ${n}. ${esc(w.kind)}. ${esc(w.title)}</header>${body}</html>`;
      const stamp = `<!-- ${hash(html)} -->`, mark = p("pdf", ".built.json"), built = fs.existsSync(mark) ? JSON.parse(fs.readFileSync(mark)) : {};
      if (built[name] === stamp && fs.existsSync(p("pdf", name + ".pdf"))) continue; // unchanged, so git history stays small
      const h = path.join(tmp, name + ".html"), out = path.join(tmp, name + ".pdf"); fs.writeFileSync(h, html);
      execFileSync(chrome, ["--headless=new", "--disable-gpu", ...(process.platform === "linux" ? ["--no-sandbox"] : []), `--user-data-dir=${tmp}/profile`, "--no-pdf-header-footer", `--print-to-pdf=${out}`, pathToFileURL(h).href], { stdio: "ignore", timeout: 60000 });
      const kb = Math.round(fs.statSync(out).size / 1024); if (kb > 5120) fail(`${name}.pdf is ${kb} KB. Keep PDFs under 5 MB: use drawings, not photos`);
      fs.copyFileSync(out, p("pdf", name + ".pdf")); built[name] = stamp; fs.writeFileSync(mark, JSON.stringify(built, null, 1) + "\n"); console.log(`pdf/${name}.pdf ${kb} KB`);
    }
    fs.rmSync(tmp, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 });
  }
}
const pdfs = fs.readdirSync(p("pdf")).filter((f) => f.endsWith(".pdf")).map((f) => +f.slice(5, 7));
const handbook = md(read("context", "handbook.md"), "context/handbook.md", { id: "handbook" }), mistakes = md(read("journal", "mistakes.md"), "journal/mistakes.md", { id: "mistakes" });
const arts = lessons.map((l) => `<article class="view lesson" id="v-${l.id}" hidden><p class="crumb"><a href="#week-${l.week}">Week ${l.week}</a></p><h1>${esc(l.title)}</h1>${l.html}<section class="notes"><h2>My notes</h2><label for="n-${l.id}">Write anything you want to remember. It saves as you type.</label><textarea id="n-${l.id}" data-note="${l.id}" rows="7"></textarea><p class="row"><button type="button" data-copy="${l.id}">Copy my notes</button>${repo && pdfs.includes(l.week) ? `<a class="btn" href="${repo}pdf/week-${String(l.week).padStart(2, "0")}.pdf">Week ${l.week} PDF</a>` : ""}<span class="saved" role="status"></span></p></section></article>`).join("\n");
const put = (t, k, v) => { if (!t.includes(k)) fail(`template is missing ${k}`); return t.split(k).join(v); };
let page = read("tools", "template.html");
page = put(page, "/*DATA*/", `const WEEKS=${J(weeks)},LESSONS=${J(lessons.map(({ html, ...l }) => l))};`);
page = put(page, "<!--LESSONS-->", arts); page = put(page, "<!--HANDBOOK-->", handbook); page = put(page, "<!--MISTAKES-->", mistakes);
fs.writeFileSync(p("class", "index.html"), page);
console.log(`class/index.html ${Math.round(page.length / 1024)} KB, ${lessons.length} lesson(s)`);
