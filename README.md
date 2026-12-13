[![Eddie Lin · Backend systems and AI agents. An animated signal landscape inspired by AgentOps.](./assets/signal.svg)](https://eddielindev.com)

I’m Jiawen (Eddie) Lin, a computer science student at UNSW Sydney. I build Python backends for AI agents, with a particular interest in how you can trace an answer back to a source or a tool call.

[Portfolio](https://eddielindev.com) · [中文博客](https://eddielindev.com/zh/blog) · [Email](mailto:notedision@gmail.com) · [LinkedIn](https://www.linkedin.com/in/jiawen-lin-60327b378)

## AgentOps · investigating service incidents

Given a service alert, [AgentOps](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform) reads metrics, logs and deployment history. Each proposed cause points back to evidence gathered during that run. You can follow the investigation as it happens and inspect the observations behind the final report.

One bug shaped the design. My tests with a fake model passed, but a live model kept inventing fields in the diagnosis report. I traced the failure to a missing schema in the model’s prompt, fixed it and reran the same scenarios. The measurement log includes both runs.

[Live model evaluations](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/evals/measurements/README.md) · [Engineering write-up](https://eddielindev.com/blog/agentops-m1-to-m7) · [中文复盘](https://eddielindev.com/zh/blog/agentops-m1-to-m7)

## More projects

<p>
  <a href="https://github.com/kayzenline/ai-news-agent"><img width="392" src="./assets/news.svg" alt="AI News Agent — A daily briefing with a source behind each story, checked before publication. Python · FastAPI." /></a>
  <a href="https://github.com/kayzenline/slides-to-obsidian"><img width="392" src="./assets/notes.svg" alt="Slides to Obsidian — Turn lecture slides into bilingual notes with definitions and worked examples. Claude Code · Markdown." /></a>
  <a href="https://github.com/kayzenline/rail-network-sim"><img width="392" src="./assets/rail.svg" alt="Rail Network Simulator — Run a railway tick by tick as freight ages, tracks wear out and repair trains arrive. Java 21 · Gradle." /></a>
  <a href="https://github.com/kayzenline/ai-copilot-extension"><img width="392" src="./assets/copilot.svg" alt="AI Copilot Extension — Select text on a page for an explanation from a hosted model or Gemini Nano. TypeScript · Chrome." /></a>
</p>

## Open source

- [DSPy](https://github.com/stanfordnlp/dspy/pull/10575) — Made Python’s `A | B` and `Union[A, B]` render consistently in adapter prompts.
- [MLflow](https://github.com/mlflow/mlflow/pull/26485) — Fixed name and ID validation so a trailing newline can’t slip through.
- [magents](https://github.com/abnegate/magents/pull/49) — Fixed search snippets that could cut through a multibyte character.
- [cua](https://github.com/trycua/cua/pull/5125) — Co-authored a macOS fix so one window with invalid bounds can’t break the whole window listing.
