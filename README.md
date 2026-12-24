<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Ram Mallela. Software engineer. I build web software in C#, .NET and SQL, and AI and optimization systems in Python and PyTorch." src="assets/header-light.svg" width="100%">
</picture>

Software engineer and master's student in Data Science, Analytics and Engineering at Arizona State University (May 2027). I build web applications in C#, .NET and SQL Server, and machine learning, reinforcement learning and optimization systems in Python and PyTorch. **Looking for full-time software engineering roles from 2027.**

**[Portfolio](https://rammallela.github.io/RamMallela/)** &nbsp;|&nbsp; **[Resume (PDF)](https://rammallela.github.io/RamMallela/resume.pdf)** &nbsp;|&nbsp; **[LinkedIn](https://www.linkedin.com/in/srirama-mallela-8b5317240)** &nbsp;|&nbsp; **[Email](mailto:venkatarama1942@gmail.com)**

## [Box Fit](https://github.com/RamMallela/box-fit)

Warehouse packing and shipping, from a single carton to a loaded trailer, running free in the browser. Every number below comes from its tests and training reports.

<a href="https://rammallela.github.io/box-fit/robot.html"><img src="https://raw.githubusercontent.com/RamMallela/box-fit/main/assets/demo-robot.gif" alt="A gantry robot trained with reinforcement learning packs items from a conveyor, next to a carton packed by the best-fit heuristic" width="560"></a>

| | What it does | Result |
|---|---|---|
| **[Pack an order](https://rammallela.github.io/box-fit/)** | 3D bin packing (extreme points, simulated annealing), protective packaging by fragility, a physics drop test, and a PyTorch damage-risk model trained on 46,000 item outcomes from 20,000 simulated shipments | AUC 0.987; 6.7% lower cost per order than always protecting |
| **[Robot packing](https://rammallela.github.io/box-fit/robot.html)** | Online 3D bin packing with a policy trained by PPO (deep reinforcement learning) on 19,000 simulated conveyors | 58.8% fill on unseen conveyors vs. 56.1% for the best heuristic |
| **[Carton lab](https://rammallela.github.io/box-fit/lab.html)** | p-median optimization over 10,000 orders and 30 carton sizes, in a Web Worker | 8 sizes match the usual 14; 12 save 4.2% |
| **[Trailer loading](https://rammallela.github.io/box-fit/trailer.html)** | Multi-stop pallet plans checked on every axle and every leg, with the federal Bridge Formula; your choice of trailer, tractor and rules | overweight sample loads become legal on every leg |

Python, PyTorch, JavaScript, three.js, cannon-es, GitHub Actions. 100 automated tests run on every push, including checks that the Python and JavaScript versions of each model agree.

## [Fulfillment API](https://github.com/RamMallela/fulfillment-api)

An order-fulfillment service in C#, ASP.NET Core (.NET 10) and PostgreSQL that a 3PL can run for many brands at once, built to stay correct when things go wrong. **[Open the control room](https://rammallela.github.io/fulfillment-api/)** to run the engine in your browser (compiled to WebAssembly) and try to break it, or follow the **[getting-started guide](https://github.com/RamMallela/fulfillment-api/blob/main/docs/getting-started.md)** to run it with Docker.

<a href="https://rammallela.github.io/fulfillment-api/"><img src="docs/fulfillment-control-room.jpg" alt="The control room: 50 simultaneous orders for 10 lamps, exactly 10 allocated and 40 backordered" width="560"></a>

| Guarantee | How |
|---|---|
| No overselling: 50 orders at once for 10 units, exactly 10 allocated | Optimistic concurrency with versioned, atomic commits |
| Retries can't create duplicates | Idempotency keys stored in the same commit as the order |
| No lost webhooks, even across a crash | Transactional outbox, exponential backoff with jitter, HMAC-SHA256 signatures |
| No acting on stale data, clear refusals | ETag / If-Match (412), RFC 9457 problem details |
| Each brand's data kept apart, with its own keys | One PostgreSQL schema per tenant, API keys stored as SHA-256 hashes, revocable individually |
| Every unit accounted for | Shipments with carrier and tracking, and an append-only stock history written in the same transaction as each change |
| Holds up on PostgreSQL under load: ~500 orders/s, 200 buyers for 50 lamps get exactly 50 | Version-checked transactions in plain SQL, a CHECK constraint, `FOR UPDATE SKIP LOCKED` for the outbox, jittered retry backoff |

C#, ASP.NET Core minimal APIs, PostgreSQL (Npgsql), xUnit, Docker, GitHub Actions. 87 tests run on every push, the database ones against a real PostgreSQL, plus a load test, and the image is published to GitHub's container registry.

## Experience

| Role | Where | When |
|---|---|---|
| AI and Software Development Intern | Mail Everything | May to Aug 2026 |
| Software Engineer | Mail Everything | Aug 2024 to Jul 2025 |
| Software Development Intern | Areteans | Jun to Aug 2023 |
| Machine Learning Intern | Covalense Global | Jun to Aug 2023 |

At Mail Everything, a warehouse fulfillment company, I rebuilt the warehouse management system's dashboard into a real-time fulfillment KPI dashboard and built order cancellation end to end, from SQL Server stored procedures to the ASP.NET MVC controller.

## Skills

**Languages:** C#, Python, SQL (T-SQL), JavaScript, Java, HTML, CSS<br>
**Backend and web:** ASP.NET Core, ASP.NET MVC, .NET 10, .NET Framework, Entity Framework, REST APIs, WebAssembly, three.js<br>
**Data:** SQL Server, PostgreSQL, Spark SQL<br>
**Machine learning:** PyTorch, scikit-learn, TensorFlow; neural networks, CNNs, gradient boosting, reinforcement learning (PPO)<br>
**Optimization:** integer programming (JuMP, CPLEX), simulated annealing, p-median, 3D bin packing<br>
**Tools:** Git, GitHub Actions, Docker, xUnit, Azure, Visual Studio, SSMS, Postman

## Ask my profile a question

<a href="https://rammallela.github.io/RamMallela/ask.html"><img src="assets/btn-site.svg" alt="Ask my portfolio a question" height="46"></a>&nbsp;
<a href="https://github.com/RamMallela/RamMallela/issues/new?title=ask%3A%20&body=Put%20your%20question%20in%20the%20title%2C%20after%20%22ask%3A%22.%20A%20bot%20replies%20within%20a%20minute."><img src="assets/btn-issue.svg" alt="Ask by opening an issue" height="46"></a>

A small search engine over passages I've written about my work: BM25 in your browser, or the same retriever in GitHub Actions replying to an issue in about a minute. No AI model, so it can't make anything up.

<details>
<summary><b>How this profile works</b></summary>
<br>

- `docs/index.html` is my portfolio site. Its hero runs Box Fit's trained packing robot live, loaded from the Box Fit site.
- `docs/corpus.json` holds every passage the search can see; `docs/retriever.js` and `scripts/retriever.py` are the same BM25 retriever in JavaScript and Python, and `.github/workflows/ask.yml` uses the Python one to answer issues titled `ask: ...`.
- `scripts/build_stats.py` draws the activity card below from the GitHub API every morning, without a third-party stats service.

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

