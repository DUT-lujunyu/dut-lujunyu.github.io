/* Only the four explicitly marked publications are rendered. */
(() => {
  "use strict";
  const script = document.currentScript;
  const repo = script?.dataset.repository || "DUT-lujunyu/dut-lujunyu.github.io";
  const root = "https://raw.githubusercontent.com/" + repo + "/";
  const targets = {
    "acl2023": [
      "Facilitating Fine-grained Detection of Chinese Toxic Language: Hierarchical Taxonomy, Resources, and Benchmarks",
      "Facilitating Fine-grained Detection of Chinese Toxic Language: Hierarchical Taxonomy, Resources, and Benchmark"
    ],
    "neurips2024": ["Towards Comprehensive Detection of Chinese Harmful Memes"],
    "taslp2023": ["Hate Speech Detection via Dual Contrastive Learning"],
    "acl2025-findings": ["Is LLM an Overconfident Judge? Unveiling the Capabilities of LLMs in Detecting Offensive Language with Annotation Disagreement"]
  };
  const normalize = s => String(s || "").normalize("NFKC").toLowerCase().replace(/[^a-z0-9]/g, "");
  const author = "mMaIn0QAAAAJ";
  const validCount = n => typeof n === "number" && Number.isInteger(n) && n >= 0;
  function scholarUrl(candidate) {
    try {
      const u = new URL(candidate);
      if (u.protocol === "https:" && u.hostname === "scholar.google.com") return u.href;
    } catch (_) {}
    return "https://scholar.google.com/citations?user=" + author;
  }
  function countValue(raw) {
    if (typeof raw === "string" && /^\d[\d,]*$/.test(raw)) raw = Number(raw.replace(/,/g, ""));
    return validCount(raw) ? raw : null;
  }
  function apply(paper, item) {
    const n = countValue(item?.count);
    if (n === null) return false;
    const el = document.querySelector('.selected-scholar-citation[data-paper="' + paper + '"]');
    if (!el) return false;
    el.textContent = "Citations: " + n.toLocaleString("en-US");
    el.href = scholarUrl(item.url);
    el.title = "Google Scholar citations" + (item.updated_at ? " (updated " + String(item.updated_at).slice(0, 10) + ")" : "");
    el.hidden = false;
    return true;
  }
  async function read(url) {
    const response = await fetch(url, {cache: "no-cache", credentials: "omit"});
    if (!response.ok) throw new Error("HTTP " + response.status);
    return response.json();
  }
  // Existing AcadHomepage-generated data is a fallback, not a requirement.
  function lookupLegacy(data, key) {
    const publications = data.publications || data.articles;
    if (!publications || typeof publications !== "object") return null;
    const names = targets[key].map(normalize);
    const matches = Object.entries(publications).filter(([, p]) => names.includes(normalize(p?.bib?.title || p?.title)));
    if (matches.length !== 1) return null; // never sum duplicated records
    const [id, p] = matches[0];
    const count = countValue(p.num_citations ?? p.cited_by?.value ?? p.citations);
    if (count === null) return null;
    let url = p.cited_by?.link || p.links?.citedBy;
    const cid = p.citation_id || p.author_pub_id || id;
    if (!url && typeof cid === "string" && cid.startsWith(author + ":")) {
      url = "https://scholar.google.com/citations?view_op=view_citation&user=" + author + "&citation_for_view=" + encodeURIComponent(cid);
    }
    return {count, url, updated_at: data.updated_at || data.update_time};
  }
  async function run() {
    const pending = new Set(Object.keys(targets));
    try {
      const data = await read(root + "selected-scholar-stats/selected-citations.json");
      for (const key of pending) if (apply(key, data.papers?.[key])) pending.delete(key);
    } catch (_) { /* If there is no new snapshot yet, try the existing one. */ }
    if (!pending.size) return;
    try {
      const data = await read(root + "google-scholar-stats/gs_data.json");
      for (const key of pending) apply(key, lookupLegacy(data, key));
    } catch (_) { /* Hide unavailable counters instead of displaying false zeros. */ }
  }
  run();
})();
