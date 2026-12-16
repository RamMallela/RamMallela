"""Answers an issue titled 'ask: <question>' with the best-matching passages.

Runs inside GitHub Actions. The question arrives through environment
variables (never pasted into the workflow's shell), so visitors can't
inject commands. Uses only the Python standard library.
"""
import json
import os
import re
import urllib.request

from retriever import load

SITE = "https://rammallela.github.io/RamMallela/"
API = "https://api.github.com"


def github(method, path, body=None):
    req = urllib.request.Request(
        API + path,
        method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={
            "Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read() or b"null")


def build_reply(question):
    hits, terms, expanded = load().search(question, k=4)
    if not hits:
        return (
            f"I couldn't find a passage that mentions **{', '.join(terms) or 'those words'}**.\n\n"
            "Try asking about my experience, projects, education or skills, "
            f"or [browse everything on the site]({SITE})."
        )
    shown = question.replace("@", "@​")[:200]  # don't ping anyone mentioned
    lines = [f"Here's what my retriever found for **{shown}**:\n"]
    for i, h in enumerate(hits, 1):
        p = h["passage"]
        when = f", {p['when']}" if p.get("when") else ""
        lines.append(f"{i}. **{p['title']}** ({p['section']}{when}, BM25 score {h['score']})")
        lines.append(f"   > {p['text']}\n")
    note = f" Also searched: {', '.join(expanded)}." if expanded else ""
    lines.append(
        "<sub>Answered by a small BM25 retriever running in GitHub Actions, no AI model involved. "
        "BM25 picks the passages; jobs and degrees are listed newest first. "
        f"Matched terms: {', '.join(terms)}.{note} Try the live version at {SITE}</sub>"
    )
    return "\n".join(lines)


def main():
    repo = os.environ["REPO"]
    number = os.environ["ISSUE_NUMBER"]
    title = os.environ.get("ISSUE_TITLE", "")
    body = os.environ.get("ISSUE_BODY", "") or ""
    question = re.sub(r"^\s*ask\s*:\s*", "", title, flags=re.I).strip() or body.strip()[:300]

    github("POST", f"/repos/{repo}/issues/{number}/comments", {"body": build_reply(question)})
    github("PATCH", f"/repos/{repo}/issues/{number}", {"state": "closed", "state_reason": "completed"})


if __name__ == "__main__":
    main()
