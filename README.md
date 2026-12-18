<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Ram Mallela. I build web software in C# and SQL, train AI models for real-world logistics problems, and I'm building an AI assistant called Jarvis." src="assets/header-light.svg" width="100%">
</picture>

I'm a software engineer and a master's student in Data Science, Analytics and Engineering at Arizona State University, with a bachelor's degree in AI. At work I've built features for a warehouse management web application in C#, ASP.NET MVC and SQL Server. In my own projects I build machine learning, reinforcement learning and optimization systems in Python, PyTorch and JavaScript.

My profile is a small search engine. Ask it something:

<a href="https://rammallela.github.io/RamMallela/"><img src="assets/btn-site.svg" alt="Ask my portfolio a question" height="46"></a>&nbsp;
<a href="https://github.com/RamMallela/RamMallela/issues/new?title=ask%3A%20&body=Put%20your%20question%20in%20the%20title%2C%20after%20%22ask%3A%22.%20A%20bot%20replies%20within%20a%20minute."><img src="assets/btn-issue.svg" alt="Ask by opening an issue" height="46"></a>

The website ranks passages in your browser with BM25. The issue button runs the same retriever in GitHub Actions and replies in about a minute, no AI model involved.

## Projects

### [Box Fit](https://github.com/RamMallela/box-fit)

Warehouse packing in the browser, built in stages. Every number below comes from its tests and training reports.

<a href="https://rammallela.github.io/box-fit/robot.html"><img src="https://raw.githubusercontent.com/RamMallela/box-fit/main/assets/demo-robot.gif" alt="A gantry robot trained with reinforcement learning packs items from a conveyor, next to a carton packed by the best-fit heuristic" width="560"></a>

- **[Pack an order](https://rammallela.github.io/box-fit/):** 3D packing with an extreme-point heuristic and simulated annealing, under fragile, this-side-up and crush rules. The carton is provably the smallest possible in 81% of generated orders. Items are cushioned for their fragility following UPS and FedEx guidance, and a cannon-es physics simulation drop-tests the carton.
- **Damage-risk model:** a neural network trained in PyTorch on about 20,000 simulated drop tests predicts the spread of shock each packed item will take. It prices four packaging options in milliseconds and picks the cheapest in shipping, materials and expected damage: 6.7% less per order than always using full protection. Compared against the physics formula, linear regression and gradient boosting; exported to JSON and run in plain JavaScript.
- **[Robot packing](https://rammallela.github.io/box-fit/robot.html):** online 3D bin packing. A policy trained with PPO (deep reinforcement learning) on 19,000 simulated conveyors fills cartons to 58.8% on unseen conveyors, against 56.1% for the best heuristic. You can play against it.
- **[Trailer loading](https://rammallela.github.io/box-fit/trailer.html):** pallets in a 53 ft trailer for a multi-stop route, with steer, drive and trailer axle weights within federal limits on every leg, not just leaving the warehouse.
- **[Carton lab](https://rammallela.github.io/box-fit/lab.html):** a p-median optimization over 10,000 orders and 30 carton sizes. Eight well-chosen sizes cost the same as the usual fourteen; twelve save 4.2%. Takes your own order history as CSV.

**How I built it:** I start from the real rules (carrier guidance, federal axle limits, the EU packaging regulation) and research papers on the same problem, and cite them. Where there's no public data, I generate it by simulation, train in PyTorch, and export the models so everything runs free in the browser. The Python and JavaScript versions of each model and environment are tested to give the same answers (92 tests). I use Claude and ChatGPT as coding assistants and review and test what they write.

### In progress

**Jarvis** is the personal AI assistant I'm building in the open. It began as a terminal program on a local model, moved onto Open WebUI, and now calls hosted models through APIs so it can take on bigger tasks on an ordinary laptop. I add one capability at a time to a baseline that already works.
<!-- When the jarvis repo is public, link it: [Jarvis](https://github.com/RamMallela/jarvis) -->

## Where I've worked

| Role | Where | When |
|---|---|---|
| AI and Software Development Intern | Mail Everything | May to Aug 2026 |
| Software Engineer | Mail Everything | Aug 2024 to Jul 2025 |
| Software Development Intern | Areteans | Jun to Aug 2023 |
| Machine Learning Intern | Covalense Global | Jun to Aug 2023 |

At Mail Everything I rebuilt the warehouse management system's dashboard into a real-time fulfillment KPI dashboard, and built order cancellation end to end, from SQL stored procedures to the controller.

## Earlier projects

- **Corrosion detection:** VGG16 and ResNet models behind a Java app that takes an image and flags corrosion.
- **Data reduction in wireless sensor networks:** adaptive sampling and event-driven heuristics on the Beijing WSN dataset to cut redundant readings and save energy.

<details>
<summary><b>Toolbox</b></summary>
<br>

**Languages:** C#, Java, Python, SQL, JavaScript, HTML, CSS

**Frameworks:** ASP.NET MVC, .NET Framework, Entity Framework, REST APIs

**Data and tools:** SQL Server, SSMS, Git, Visual Studio, Postman, Azure, PEGA 8.7

**Machine learning:** PyTorch, scikit-learn, TensorFlow; neural networks, gradient boosting, reinforcement learning (PPO)

**Optimization and simulation:** simulated annealing, p-median facility location, 3D bin packing, rigid-body physics (cannon-es)

**Web and 3D:** JavaScript, three.js, Web Workers, GitHub Pages and Actions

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

[LinkedIn](https://www.linkedin.com/in/srirama-mallela-8b5317240) is the best way to reach me. I'm looking for full-time software engineering roles starting in 2027.
