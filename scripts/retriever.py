"""A tiny BM25 retriever over docs/corpus.json.

Kept deliberately identical to the JavaScript version in docs/retriever.js,
so the website and the issue bot always give the same answer.
"""
import json
import math
import re
from pathlib import Path

CORPUS_PATH = Path(__file__).resolve().parent.parent / "docs" / "corpus.json"

STOPWORDS = set("""
a an the and or but of to in on at for with by from as is are was were be been
being do does did have has had i me my mine you your yours he she it its we our
they them their what which who whom whose when where why how this that these those
there here can could would should will shall may might must about into over under
again further then once so than too very just also any some all each other such
only own same not no nor up down out off tell please know want like get got use used using
""".split())

# Small, visible query expansion: a question about "jobs" should find "experience".
EXPANSIONS = {
    "work": ["experience", "engineer", "intern"],
    "worked": ["experience", "engineer", "intern"],
    "job": ["experience", "engineer", "intern"],
    "jobs": ["experience", "engineer", "intern"],
    "school": ["university", "master", "coursework"],
    "study": ["university", "master", "coursework"],
    "education": ["university", "master", "bachelor", "coursework"],
    "degree": ["master", "bachelor"],
    "internship": ["intern"],
    "internships": ["intern"],
    "hire": ["looking", "roles"],
    "hiring": ["looking", "roles"],
    "reach": ["contact", "linkedin"],
    "email": ["contact", "linkedin"],
    "tech": ["languages", "tools"],
    "stack": ["languages", "tools"],
    "project": ["building", "built"],
    "projects": ["building", "built"],
    "rag": ["retrieval", "augmented", "generation"],
    "llm": ["language", "model"],
    "llms": ["language", "model"],
    "ai": ["machine", "learning", "neural", "model"],
    "ml": ["machine", "learning", "neural", "model"],
    "rl": ["reinforcement", "learning", "ppo"],
    "deep": ["neural", "learning"],
    "optimize": ["optimization", "search"],
    "robotics": ["robot"],
    "logistics": ["warehouse", "shipping", "trailer"],
}


def stem(token: str) -> str:
    if token.endswith("'s"):
        token = token[:-2]
    if len(token) > 5 and token.endswith("ing"):
        return token[:-3]
    if len(token) > 4 and token.endswith("ies"):
        return token[:-3] + "y"
    if len(token) > 4 and token.endswith("ed"):
        return token[:-2]
    if len(token) > 3 and token.endswith("s") and not token.endswith("ss"):
        return token[:-1]
    return token


def raw_tokens(text: str):
    text = text.lower().replace("’", "'")
    return [re.sub(r"'s$", "", t) for t in re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text)]


def tokenize(text: str):
    return [stem(t) for t in raw_tokens(text) if t not in STOPWORDS]


def query_terms(query: str):
    """Returns (terms, expanded) where expanded lists terms added by EXPANSIONS."""
    base = [t for t in raw_tokens(query) if t not in STOPWORDS]
    terms = [stem(t) for t in base]
    expanded = []
    for t in base:
        for extra in EXPANSIONS.get(t, []):
            s = stem(extra)
            if s not in terms and s not in expanded:
                expanded.append(s)
    return list(dict.fromkeys(terms)), expanded


class BM25:
    def __init__(self, passages, k1=1.2, b=0.75):
        self.passages = passages
        self.k1, self.b = k1, b
        self.docs = [tokenize(p["section"] + " " + p["title"] + " " + p["text"]) for p in passages]
        self.avgdl = sum(len(d) for d in self.docs) / len(self.docs)
        self.df = {}
        for d in self.docs:
            for t in set(d):
                self.df[t] = self.df.get(t, 0) + 1

    def idf(self, term):
        n, df = len(self.docs), self.df.get(term, 0)
        return math.log(1 + (n - df + 0.5) / (df + 0.5))

    def search(self, query, k=4):
        terms, expanded = query_terms(query)
        # Expanded terms count a little less than the user's own words.
        weighted = [(t, 1.0) for t in terms] + [(t, 0.8) for t in expanded]
        results = []
        for p, doc in zip(self.passages, self.docs):
            score, hits = 0.0, []
            for term, w in weighted:
                tf = doc.count(term)
                if not tf:
                    continue
                norm = tf * (self.k1 + 1) / (tf + self.k1 * (1 - self.b + self.b * len(doc) / self.avgdl))
                score += w * self.idf(term) * norm
                hits.append(term)
            if score > 0:
                results.append({"passage": p, "score": round(score, 2), "hits": hits})
        results.sort(key=lambda r: r["score"], reverse=True)
        # Drop weak matches (under 30% of the best) so one stray word doesn't pull in an unrelated passage.
        results = [r for r in results if r["score"] >= 0.3 * results[0]["score"]] if results else []
        return newest_first(results[:k]), terms, expanded


def newest_first(hits):
    """BM25 picks which passages to show; this decides their order.
    Undated passages keep their score order and come first, then dated ones
    (jobs, degrees) newest first. Python's sort is stable, so ties keep score order."""
    undated = [h for h in hits if "end" not in h["passage"]]
    dated = sorted((h for h in hits if "end" in h["passage"]), key=lambda h: h["passage"]["end"], reverse=True)
    return undated + dated


def load():
    with open(CORPUS_PATH, encoding="utf-8") as f:
        return BM25(json.load(f)["passages"])


if __name__ == "__main__":
    import sys
    hits, terms, expanded = load().search(" ".join(sys.argv[1:]) or "what are you building")
    print("terms:", terms, "expanded:", expanded)
    for h in hits:
        print(f'{h["score"]:6.2f}  {h["passage"]["title"]}  {h["hits"]}')
