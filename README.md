<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Ram Mallela. I build retrieval and language systems, and a personal assistant called Jarvis." src="assets/header-light.svg" width="100%">
</picture>

I'm a master's student in Data Science, Analytics and Engineering at Arizona State University. I work on retrieval-augmented generation, NLP and AI assistants, and before grad school I shipped production C# and SQL as a software engineer.

My profile is a small retrieval system. Ask it something:

<a href="https://rammallela.github.io/RamMallela/"><img src="assets/btn-site.svg" alt="Ask my portfolio a question" height="46"></a>&nbsp;
<a href="https://github.com/RamMallela/RamMallela/issues/new?title=ask%3A%20&body=Put%20your%20question%20in%20the%20title%2C%20after%20%22ask%3A%22.%20A%20bot%20replies%20within%20a%20minute."><img src="assets/btn-issue.svg" alt="Ask by opening an issue" height="46"></a>

The website ranks passages in your browser with BM25. The issue button runs the same retriever in GitHub Actions and replies in about a minute, no language model involved.

## What I'm working on

**Jarvis** is the personal AI assistant I'm building in the open. It began as a terminal program on a local model, moved onto Open WebUI, and now calls hosted models through APIs so it can take on bigger tasks on an ordinary laptop. I add one capability at a time to a baseline that already works.
<!-- When the jarvis repo is public, link it: [Jarvis](https://github.com/RamMallela/jarvis) -->

**Document quality and RAG.** Co-authored research on how noisy, duplicated or incomplete document collections change the answers a retrieval-augmented system gives.
<!-- Update with the paper's status and link once it's out. -->

## Where I've worked

| Role | Where |
|---|---|
| AI and Software Development Intern (summer 2026) | Mail Everything |
| Software Engineer (Aug 2024 to Jul 2025): MEWMS, an ASP.NET MVC warehouse management system | Mail Everything |
| Machine Learning Research Intern | IIT Madras |
| AI Developer Intern | UdyamWell |
| Volunteer Researcher | WildChat project |

<details>
<summary><b>Toolbox</b></summary>
<br>

**Languages:** Python, SQL (T-SQL, PostgreSQL, SparkSQL), C#

**AI and data:** retrieval-augmented generation, NLP with spaCy, local models through Ollama, SQLite

**Shipping:** Git, GitHub Actions, ASP.NET MVC

</details>

<details>
<summary><b>How this profile works</b></summary>
<br>

- `docs/corpus.json` holds every passage the retriever can see. Edit it once and the site and the bot both update.
- `docs/index.html` is the website: plain HTML with a BM25 retriever written in JavaScript.
- `scripts/retriever.py` is the same retriever in Python; `.github/workflows/ask.yml` uses it to answer issues titled `ask: ...`.
- `scripts/build_stats.py` draws the activity card below from the GitHub API every morning, so it never depends on a third-party stats service.

</details>

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img alt="GitHub activity: contributions, public repositories, stars and languages" src="assets/stats-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RamMallela/RamMallela/output/snake-dark.svg">
  <img alt="A snake eating my contribution graph" src="https://raw.githubusercontent.com/RamMallela/RamMallela/output/snake-light.svg" width="100%">
</picture>

---

[LinkedIn](https://www.linkedin.com/in/srirama-mallela-8b5317240) is the best way to reach me. I'm looking for full-time software engineering and ML roles starting in 2027.
