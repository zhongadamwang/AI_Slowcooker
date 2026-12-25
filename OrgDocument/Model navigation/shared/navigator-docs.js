/* Process Navigator — model documents (pure functions, no DOM).
 *
 * Turns a model's Markdown (its process.md or domain-model.md, carried in the scene data) into HTML for the page:
 * headings, paragraphs, lists, tables, quotes, code, and inline emphasis, code and links. A Mermaid diagram is
 * shown as its source, since the page carries no diagram renderer. A link to another model's file opens that
 * model in the navigator; any other link points to the file itself. Tested with Node.
 */
(function (root) {
  "use strict";

  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

  /* A posix path with "." and ".." resolved. */
  function normalize(path) {
    const out = [];
    for (const part of path.split("/")) {
      if (part === "" || part === ".") continue;
      if (part === "..") { if (out.length && out[out.length - 1] !== "..") out.pop(); else out.push(".."); }
      else out.push(part);
    }
    return out.join("/");
  }

  const TAB_FOR = { "process.md": "flow", "domain-model.md": "domain", "collaboration.md": "scene", "main.md": "scene" };

  /* Where a link in a document goes: {scene, tab} inside the navigator, or {href} to the file. */
  function resolve(href, docPath, ctx) {
    if (/^[a-z][a-z0-9+.-]*:/i.test(href) || href.startsWith("#")) return { href };
    const [file, anchor] = href.split("#");
    const dir = docPath.includes("/") ? docPath.slice(0, docPath.lastIndexOf("/")) : "";
    const target = normalize(dir ? `${dir}/${file}` : file);
    const slash = target.lastIndexOf("/");
    const name = target.slice(slash + 1), folder = target.slice(0, slash);
    if (TAB_FOR[name] && ctx.sceneByFolder && ctx.sceneByFolder[folder]) return { scene: ctx.sceneByFolder[folder], tab: TAB_FOR[name] };
    return { href: (ctx.repoBase ? `${ctx.repoBase}/` : "") + target + (anchor ? `#${anchor}` : "") };
  }

  function inline(text, docPath, ctx) {
    const codes = [];
    let s = esc(text).replace(/`([^`]+)`/g, (m, c) => { codes.push(`<code>${c}</code>`); return `\u0000${codes.length - 1}\u0000`; });
    s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (m, label, raw) => {
      const r = resolve(raw.replace(/&amp;/g, "&"), docPath, ctx);
      return r.scene ? `<a href="#" data-scene="${esc(r.scene)}" data-tab="${r.tab}">${label}</a>`
        : `<a href="${esc(r.href)}" target="_blank" rel="noopener">${label}</a>`;
    });
    s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/(^|[^*\w])\*([^*\s][^*]*)\*(?!\w)/g, "$1<em>$2</em>");
    return s.replace(/\u0000(\d+)\u0000/g, (m, i) => codes[+i]);
  }

  const cells = row => row.trim().replace(/^\||\|$/g, "").split("|").map(c => c.trim());

  /* HTML for a Markdown document at docPath (relative to the repository root). */
  function render(markdown, docPath, ctx) {
    ctx = ctx || {};
    const lines = String(markdown).replace(/<!--[\s\S]*?-->/g, "").split("\n");
    const out = [];
    let i = 0;
    const flush = para => { if (para.length) out.push(`<p>${inline(para.join(" "), docPath, ctx)}</p>`); };
    let para = [];
    while (i < lines.length) {
      const line = lines[i];
      const fence = line.match(/^```\s*(\S*)/);
      if (fence) {
        flush(para); para = [];
        const body = [];
        for (i++; i < lines.length && !/^```/.test(lines[i]); i++) body.push(lines[i]);
        i++;
        const code = `<pre><code>${esc(body.join("\n"))}</code></pre>`;
        out.push(fence[1] === "mermaid"
          ? `<details class="diagram"><summary>Diagram (${esc((body[0] || "").trim().split(/\s/)[0] || "Mermaid")}) — shown as its source; open the file to see it drawn</summary>${code}</details>`
          : code);
        continue;
      }
      const h = line.match(/^(#{1,6})\s+(.*)$/);
      if (h) {
        flush(para); para = [];
        const level = Math.min(6, h[1].length + 1);
        out.push(`<h${level}>${inline(h[2], docPath, ctx)}</h${level}>`);
        i++;
        continue;
      }
      if (/^\s*\|/.test(line) && i + 1 < lines.length && /^\s*\|?\s*:?-{3,}/.test(lines[i + 1])) {
        flush(para); para = [];
        const head = cells(line);
        const rows = [];
        for (i += 2; i < lines.length && /^\s*\|/.test(lines[i]); i++) rows.push(cells(lines[i]));
        out.push(`<div class="tablewrap"><table><thead><tr>${head.map(c => `<th>${inline(c, docPath, ctx)}</th>`).join("")}</tr></thead><tbody>` +
          rows.map(r => `<tr>${head.map((_, k) => `<td>${inline(r[k] || "", docPath, ctx)}</td>`).join("")}</tr>`).join("") + `</tbody></table></div>`);
        continue;
      }
      const li = line.match(/^(\s*)([-*]|\d+\.)\s+(.*)$/);
      if (li) {
        flush(para); para = [];
        const ordered = /\d/.test(li[2]);
        const items = [];
        while (i < lines.length) {
          const m = lines[i].match(/^(\s*)([-*]|\d+\.)\s+(.*)$/);
          if (m) { items.push(m[3]); i++; }
          else if (/^\s{2,}\S/.test(lines[i]) && items.length) { items[items.length - 1] += " " + lines[i].trim(); i++; }
          else break;
        }
        const tag = ordered ? "ol" : "ul";
        out.push(`<${tag}>${items.map(t => `<li>${inline(t, docPath, ctx)}</li>`).join("")}</${tag}>`);
        continue;
      }
      if (/^>\s?/.test(line)) {
        flush(para); para = [];
        const quote = [];
        for (; i < lines.length && /^>\s?/.test(lines[i]); i++) quote.push(lines[i].replace(/^>\s?/, ""));
        out.push(`<blockquote>${inline(quote.join(" "), docPath, ctx)}</blockquote>`);
        continue;
      }
      if (/^\s*(-{3,}|\*{3,})\s*$/.test(line)) { flush(para); para = []; out.push("<hr>"); i++; continue; }
      if (!line.trim()) { flush(para); para = []; i++; continue; }
      para.push(line.trim());
      i++;
    }
    flush(para);
    return out.join("\n");
  }

  const api = { normalize, resolve, render };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.NavigatorDocs = api;
})(typeof window !== "undefined" ? window : globalThis);
