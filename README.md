<a href="https://eddielindev.com">
  <picture>
    <source media="(max-width: 640px)" srcset="./assets/agentops-mobile.svg">
    <img width="100%" src="./assets/agentops.svg" alt="Eddie Lin · Backend systems and AI agents. AgentOps traces a simulated checkout timeout to the payments database pool and verifies the evidence.">
  </picture>
</a>

[中文](https://github.com/kayzenline/kayzenline/blob/main/README.zh-CN.md) · [Portfolio](https://eddielindev.com) · [Blog](https://eddielindev.com/blog) · [Email](mailto:notedision@gmail.com) · [LinkedIn](https://www.linkedin.com/in/jiawen-lin-60327b378)

I’m **Jiawen (Eddie) Lin**, a computer science student at UNSW Sydney. I build Python backends for AI agents and write about the bugs my tests miss.

**Core stack:** `Python` · `FastAPI` · `LangGraph` · `PostgreSQL` · `TypeScript` · `Java 21`

## [AgentOps](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform) · Why did checkout time out?

In [this test case](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/scenarios/frozen/multihop-checkout-payments-pool.yaml), `checkout` times out while 12 requests wait for a database connection in `payments`. I built AgentOps with FastAPI and LangGraph. It investigates alerts with read-only tools and [checks every citation](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/app/agent/verifier.py) against the evidence from that run.

My tests passed with a mock model. With DeepSeek, only **8 of 87 runs finished**. When I reproduced the failure, the model invented report fields. I added the missing schema and tool descriptions to the prompt, enabled JSON mode and reran the same 29 scenarios three times each.

<a href="https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/evals/measurements/README.md">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/agentops-runs.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/agentops-runs-light.svg">
    <img width="100%" src="./assets/agentops-runs-light.svg" alt="Completed runs before and after the fix. Each column is one scenario, each row a repeat. Highlighted squares mark the 8 of 87 runs that finished before the fix and all 87 after.">
  </picture>
</a>

All 87 runs finished (`M4` **73.3% Top-1** vs. single-shot `M3` **85.0%**, with **0% accepted illegal citations** across both). **The agent still got the checkout case wrong three times**—it stopped at the timeout. Adding multi-hop dependency guidance fixed it (`3/3`), and in a 54-run live memory ablation (`m6-v1`), episodic memory raised first-repeat Top-1 from **50% (`3/6`) to 100% (`6/6`)**.

[Evaluation log](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/evals/measurements/README.md) · [Write-up](https://eddielindev.com/blog/agentops-m1-to-m7) · [中文复盘](https://eddielindev.com/zh/blog/agentops-m1-to-m7)

## More projects

<table>
  <tbody>
    <tr>
      <td width="56" align="center" valign="middle">
        <a href="https://github.com/kayzenline/ai-news-agent">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="./assets/icons/news.svg">
            <source media="(prefers-color-scheme: light)" srcset="./assets/icons/news-light.svg">
            <img width="40" src="./assets/icons/news-light.svg" alt="AI News Agent">
          </picture>
        </a>
      </td>
      <td>
        <a href="https://github.com/kayzenline/ai-news-agent"><strong>AI News Agent</strong></a> · <code>FastAPI</code><br>
        Publishes a daily brief only after checking each source against the search results.
      </td>
    </tr>
    <tr>
      <td width="56" align="center" valign="middle">
        <a href="https://github.com/kayzenline/rail-network-sim">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="./assets/icons/rail.svg">
            <source media="(prefers-color-scheme: light)" srcset="./assets/icons/rail-light.svg">
            <img width="40" src="./assets/icons/rail-light.svg" alt="Rail Network Simulator">
          </picture>
        </a>
      </td>
      <td>
        <a href="https://github.com/kayzenline/rail-network-sim"><strong>Rail Network Simulator</strong></a> · <code>Java 21</code><br>
        Trains refuse cargo that would spoil before reaching its destination.
      </td>
    </tr>
    <tr>
      <td width="56" align="center" valign="middle">
        <a href="https://github.com/kayzenline/duxiaoman-portfolio-loop">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="./assets/icons/portfolio.svg">
            <source media="(prefers-color-scheme: light)" srcset="./assets/icons/portfolio-light.svg">
            <img width="40" src="./assets/icons/portfolio-light.svg" alt="Portfolio Rebalancer">
          </picture>
        </a>
      </td>
      <td>
        <a href="https://github.com/kayzenline/duxiaoman-portfolio-loop"><strong>Portfolio Rebalancer</strong></a> · <code>React</code><br>
        Simulates trades at fixed prices and shows changes in portfolio concentration.
      </td>
    </tr>
    <tr>
      <td width="56" align="center" valign="middle">
        <a href="https://github.com/kayzenline/ai-copilot-extension">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="./assets/icons/copilot.svg">
            <source media="(prefers-color-scheme: light)" srcset="./assets/icons/copilot-light.svg">
            <img width="40" src="./assets/icons/copilot-light.svg" alt="AI Copilot">
          </picture>
        </a>
      </td>
      <td>
        <a href="https://github.com/kayzenline/ai-copilot-extension"><strong>AI Copilot</strong></a> · <code>TypeScript</code><br>
        Explains selected text in Chrome using Gemini Nano locally or a hosted model.
      </td>
    </tr>
    <tr>
      <td width="56" align="center" valign="middle">
        <a href="https://github.com/kayzenline/slides-to-obsidian">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="./assets/icons/notes.svg">
            <source media="(prefers-color-scheme: light)" srcset="./assets/icons/notes-light.svg">
            <img width="40" src="./assets/icons/notes-light.svg" alt="Slides to Obsidian">
          </picture>
        </a>
      </td>
      <td>
        <a href="https://github.com/kayzenline/slides-to-obsidian"><strong>Slides to Obsidian</strong></a> · <code>Claude Code</code><br>
        Turns my lecture slides into bilingual notes with equations and diagrams.
      </td>
    </tr>
  </tbody>
</table>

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

## Latest writing

<!-- BLOG-POST-LIST:START -->
- [From M1 to M7: Building AgentOps with Controlled Ablations, Evidence Ledgers, and Live Model Measurements](https://eddielindev.com/blog/agentops-m1-to-m7/) (2026-11-04)
- [AgentOps at M4: A Frozen-Set Comparison, Not a Live Accuracy Claim](https://eddielindev.com/blog/agentops-m4-progress/) (2026-10-25)
- [Reading nano-ai.tech: Good Technical Explanations Turn Black Boxes into Verifiable Parts](https://eddielindev.com/blog/nano-ai-notes/) (2026-10-22)
<!-- BLOG-POST-LIST:END -->
