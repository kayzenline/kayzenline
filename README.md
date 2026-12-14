<a href="https://eddielindev.com">
  <picture>
    <source media="(max-width: 640px)" srcset="./assets/agentops-mobile.svg">
    <img width="100%" src="./assets/agentops.svg" alt="Eddie Lin · Backend systems and AI agents. AgentOps traces a simulated checkout timeout to the payments database pool and verifies the evidence.">
  </picture>
</a>

[中文](https://github.com/kayzenline/kayzenline/blob/main/README.zh-CN.md) · [Portfolio](https://eddielindev.com) · [Blog](https://eddielindev.com/blog) · [Email](mailto:notedision@gmail.com) · [LinkedIn](https://www.linkedin.com/in/jiawen-lin-60327b378)

I’m **Jiawen (Eddie) Lin**, a computer science student at UNSW Sydney. I build Python backends for AI agents and write about the bugs my tests miss.

## [AgentOps](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform) · Why did checkout time out?

In [this test case](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/scenarios/frozen/multihop-checkout-payments-pool.yaml), `checkout` times out while 12 requests wait for a database connection in `payments`. I built AgentOps with FastAPI and LangGraph. It investigates alerts with read-only tools and [checks every citation](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/app/agent/verifier.py) against the evidence from that run.

My tests passed with a mock model. With DeepSeek, only **8 of 87 runs finished**. When I reproduced the failure, the model invented report fields. I added the missing schema and tool descriptions to the prompt, enabled JSON mode and reran the same 29 scenarios three times each.

[![Completed runs before and after the fix. Each column is one scenario, each row a repeat. Cyan squares mark the 8 of 87 runs that finished before the fix and all 87 after.](./assets/agentops-runs.svg)](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/evals/measurements/README.md)

All 87 runs finished. **The agent still got the checkout case wrong three times.** It stopped at the timeout. Once I asked it to trace failing dependencies, it identified the exhausted connection pool in all three follow-up runs.

[Evaluation log](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/evals/measurements/README.md) · [Write-up](https://eddielindev.com/blog/agentops-m1-to-m7) · [中文复盘](https://eddielindev.com/zh/blog/agentops-m1-to-m7)

## More projects

[<img align="right" width="44" src="./assets/icons/news.svg" alt="">**AI News Agent**](https://github.com/kayzenline/ai-news-agent) · `FastAPI`<br>
Publishes a daily brief only after checking each source against the search results.

[<img align="right" width="44" src="./assets/icons/rail.svg" alt="">**Rail Network Simulator**](https://github.com/kayzenline/rail-network-sim) · `Java 21`<br>
Trains refuse cargo that would spoil before reaching its destination.

[<img align="right" width="44" src="./assets/icons/portfolio.svg" alt="">**Portfolio Rebalancer**](https://github.com/kayzenline/duxiaoman-portfolio-loop) · `React`<br>
Simulates trades at fixed prices and shows changes in portfolio concentration.

[<img align="right" width="44" src="./assets/icons/copilot.svg" alt="">**AI Copilot**](https://github.com/kayzenline/ai-copilot-extension) · `TypeScript`<br>
Explains selected text in Chrome using Gemini Nano locally or a hosted model.

[<img align="right" width="44" src="./assets/icons/notes.svg" alt="">**Slides to Obsidian**](https://github.com/kayzenline/slides-to-obsidian) · `Claude Code`<br>
Turns my lecture slides into bilingual notes with equations and diagrams.

<details>
<summary>More tools and coursework</summary>

- [X Report Reminder](https://github.com/kayzenline/x-report-reminder) saves summaries of articles shared on X to Obsidian.
- [Sharpie](https://github.com/kayzenline/sharpie-portfolio) documents how I translated a subset of shell into Python, including quoting and variable expansion.
- [Project Bounty](https://github.com/kayzenline/Project-Bounty) was a team project. I built mission endpoints, added ownership checks and wrote HTTP tests in TypeScript.

</details>

## Merged contributions

- [DSPy #10575](https://github.com/stanfordnlp/dspy/pull/10575) · Made `A | B` and `Union[A, B]` render identically in adapter prompts.
- [MLflow #26485](https://github.com/mlflow/mlflow/pull/26485) · Fixed validation so metric names and run IDs can’t end in a newline.
- [magents #49](https://github.com/abnegate/magents/pull/49) · Fixed a search crash when a snippet cut through a UTF-8 character.
- [cua #5125](https://github.com/trycua/cua/pull/5125) · Co-authored a fix so one window’s invalid bounds can’t break the entire macOS window list.
