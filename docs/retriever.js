// The retriever, shared by the portfolio and the ask page.
// Kept identical to scripts/retriever.py so the site and the issue bot agree.
const STOPWORDS = new Set(`a an the and or but of to in on at for with by from as is are was were be been
being do does did have has had i me my mine you your yours he she it its we our
they them their what which who whom whose when where why how this that these those
there here can could would should will shall may might must about into over under
again further then once so than too very just also any some all each other such
only own same not no nor up down out off tell please know want like get got use used using`.split(/\s+/));

const EXPANSIONS = {
  work:["experience","engineer","intern"], worked:["experience","engineer","intern"],
  job:["experience","engineer","intern"], jobs:["experience","engineer","intern"],
  school:["university","master","coursework"], study:["university","master","coursework"],
  education:["university","master","bachelor","coursework"], degree:["master","bachelor"], internship:["intern"], internships:["intern"],
  hire:["looking","roles"], hiring:["looking","roles"], reach:["contact","linkedin"],
  email:["contact","linkedin"], tech:["languages","tools"], stack:["languages","tools"],
  project:["building","built"], projects:["building","built"],
  rag:["retrieval","augmented","generation"], llm:["language","model"], llms:["language","model"],
  ai:["machine","learning","neural","model"], ml:["machine","learning","neural","model"],
  rl:["reinforcement","learning","ppo"], deep:["neural","learning"],
  optimize:["optimization","search"],
  robotics:["robot"], logistics:["warehouse","shipping","trailer"]
};

function stem(t){
  if (t.endsWith("'s")) t = t.slice(0,-2);
  if (t.length > 5 && t.endsWith("ing")) return t.slice(0,-3);
  if (t.length > 4 && t.endsWith("ies")) return t.slice(0,-3) + "y";
  if (t.length > 4 && t.endsWith("ed")) return t.slice(0,-2);
  if (t.length > 3 && t.endsWith("s") && !t.endsWith("ss")) return t.slice(0,-1);
  return t;
}
function rawTokens(text){
  return (text.toLowerCase().replace(/’/g,"'").match(/[a-z0-9]+(?:'[a-z]+)?/g) || [])
    .map(t => t.replace(/'s$/,""));
}
const tokenize = text => rawTokens(text).filter(t => !STOPWORDS.has(t)).map(stem);

function queryTerms(q){
  const base = rawTokens(q).filter(t => !STOPWORDS.has(t));
  const terms = [...new Set(base.map(stem))];
  const expanded = [];
  for (const t of base) for (const e of (EXPANSIONS[t] || [])) {
    const s = stem(e);
    if (!terms.includes(s) && !expanded.includes(s)) expanded.push(s);
  }
  return {terms, expanded};
}

class BM25 {
  constructor(passages, k1 = 1.2, b = 0.75){
    this.passages = passages; this.k1 = k1; this.b = b;
    this.docs = passages.map(p => tokenize(`${p.section} ${p.title} ${p.text}`));
    this.avgdl = this.docs.reduce((n,d) => n + d.length, 0) / this.docs.length;
    this.df = {};
    for (const d of this.docs) for (const t of new Set(d)) this.df[t] = (this.df[t] || 0) + 1;
  }
  idf(t){ const n = this.docs.length, df = this.df[t] || 0; return Math.log(1 + (n - df + .5) / (df + .5)); }
  search(q, k = 4){
    const {terms, expanded} = queryTerms(q);
    const weighted = [...terms.map(t => [t,1]), ...expanded.map(t => [t,.8])];
    const out = [];
    this.passages.forEach((p, i) => {
      const doc = this.docs[i]; let score = 0; const hits = [];
      for (const [t, w] of weighted) {
        const tf = doc.filter(x => x === t).length;
        if (!tf) continue;
        score += w * this.idf(t) * tf * (this.k1 + 1) / (tf + this.k1 * (1 - this.b + this.b * doc.length / this.avgdl));
        hits.push(t);
      }
      if (score > 0) out.push({passage: p, score: Math.round(score * 100) / 100, hits});
    });
    out.sort((a,b) => b.score - a.score);
    // Drop weak matches (under 30% of the best) so one stray word doesn't pull in an unrelated passage.
    const kept = out.filter(h => h.score >= 0.3 * (out[0] ? out[0].score : 0));
    return {hits: newestFirst(kept.slice(0,k)), terms, expanded};
  }
}

// BM25 picks which passages to show; this decides their order.
// Undated passages keep score order and come first, then dated ones newest first.
// Array.prototype.sort is stable, so ties keep score order (same as Python).
function newestFirst(hits){
  const undated = hits.filter(h => !h.passage.end);
  const dated = hits.filter(h => h.passage.end).sort((a,b) => b.passage.end.localeCompare(a.passage.end));
  return [...undated, ...dated];
}


const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
function highlight(text, hitTerms){
  const set = new Set(hitTerms);
  return esc(text).replace(/[A-Za-z0-9]+(?:['’][A-Za-z]+)?/g, w => {
    const t = w.toLowerCase().replace(/’/g,"'").replace(/'s$/,"");
    return !STOPWORDS.has(t) && set.has(stem(t)) ? `<mark>${w}</mark>` : w;
  });
}


export { STOPWORDS, EXPANSIONS, stem, tokenize, queryTerms, BM25, newestFirst, highlight, esc };
