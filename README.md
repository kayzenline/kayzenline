# Jiawen (Eddie) Lin

I study computer science at UNSW Sydney and build Python backends for AI agents. A question behind much of my work is *how do you check an agent’s answer after it has called a tool?*

[Portfolio](https://eddielindev.com) · [中文博客](https://eddielindev.com/zh/blog) · [Email](mailto:notedision@gmail.com) · [LinkedIn](https://www.linkedin.com/in/jiawen-lin-60327b378)

## AgentOps · investigating service incidents

Given a service alert, [AgentOps](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform) reads metrics, logs and deployment history. Each proposed cause points back to evidence gathered during that run. You can follow the investigation as it happens and inspect the observations behind the final report.

One bug shaped the design. My tests with a fake model passed, but a live model kept inventing fields in the diagnosis report. I traced the failure to a missing schema in the model’s prompt, fixed it and reran the same scenarios. The measurement log includes both runs.

[Live model evaluations](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/evals/measurements/README.md) · [Engineering write-up](https://eddielindev.com/blog/agentops-m1-to-m7) · [中文复盘](https://eddielindev.com/zh/blog/agentops-m1-to-m7)

## More projects

| Project | What you can do with it |
| --- | --- |
| [AI News Agent](https://github.com/kayzenline/ai-news-agent) | Pick topics for a daily briefing. A Python tool-calling loop gathers stories, and the backend checks each item’s source before publishing it. |
| [Slides to Obsidian](https://github.com/kayzenline/slides-to-obsidian) | Turn a lecture deck into notes with Chinese explanations, English terminology and worked examples. The skill reuses course context across lectures. |
| [Rail Network Simulator](https://github.com/kayzenline/rail-network-sim) | Advance a railway one tick at a time. Watch freight spoil, tracks wear out and repair trains bring broken links back into service. Built in Java 21. |
| [AI Copilot Extension](https://github.com/kayzenline/ai-copilot-extension) | Select text on a page and get an explanation in Chrome’s side panel. The TypeScript extension supports hosted models and on-device Gemini Nano. |

## Open source

- [DSPy](https://github.com/stanfordnlp/dspy/pull/10575) — Made Python’s `A | B` and `Union[A, B]` render consistently in adapter prompts.
- [MLflow](https://github.com/mlflow/mlflow/pull/26485) — Fixed name and ID validation so a trailing newline can’t slip through.
- [magents](https://github.com/abnegate/magents/pull/49) — Fixed search snippets that could cut through a multibyte character.
- [cua](https://github.com/trycua/cua/pull/5125) — Co-authored a macOS fix so one window with invalid bounds can’t break the whole window listing.
