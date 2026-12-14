<a href="https://eddielindev.com/zh">
  <picture>
    <source media="(max-width: 640px)" srcset="./assets/agentops-mobile.svg">
    <img width="100%" src="./assets/agentops.svg" alt="林佳文 Eddie Lin · 后端工程与 AI 智能体。AgentOps 排查模拟结账超时，追踪到支付服务的数据库连接池，核验诊断证据。">
  </picture>
</a>

[English](https://github.com/kayzenline) · [个人网站](https://eddielindev.com/zh) · [技术博客](https://eddielindev.com/zh/blog) · [邮箱](mailto:notedision@gmail.com) · [LinkedIn](https://www.linkedin.com/in/jiawen-lin-60327b378)

我是**林佳文（Eddie Lin）**，在新南威尔士大学（UNSW Sydney）读计算机科学。我用 Python 给 AI 智能体写后端，也把测试没能发现的问题写进博客。

## [AgentOps](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform) · 结账为什么超时？

在[这个测试场景](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/scenarios/frozen/multihop-checkout-payments-pool.yaml)里，结账服务 `checkout` 报了超时，下游支付服务 `payments` 有 12 个请求在等数据库连接。我用 FastAPI 和 LangGraph 开发了 AgentOps。它用只读工具排查故障，再由[校验器](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/app/agent/verifier.py)逐条确认报告引用的证据来自本次调查。

用模拟模型测试时一切正常，换成 DeepSeek 后，**87 次运行只完成了 8 次**。复现问题时，我发现模型会编造报告字段。于是我在提示词里补上报告结构和工具说明，开启 JSON 模式，用同样的 29 个场景各跑了 3 次。

[![修复前后完成的运行次数。每列代表一个场景，每行代表一轮测试，青色方格表示运行完成。左侧为修复前的 8/87，右侧为修复后的 87/87。](./assets/agentops-runs.svg)](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/evals/measurements/README.md)

修复后，87 次运行全部完成，**结账超时这个案例却连续 3 次误诊**。智能体查到下游超时就停了。我在提示词里加了一条要求，让它继续追查下游服务。再次单独测试这个场景时，3 次都定位到了支付服务的数据库连接池耗尽问题。

[评测记录](https://github.com/kayzenline/AI-Autonomous-Incident-Diagnosis-Platform/blob/main/evals/measurements/README.md) · [中文复盘](https://eddielindev.com/zh/blog/agentops-m1-to-m7) · [English write-up](https://eddielindev.com/blog/agentops-m1-to-m7)

## 其他项目

[<img align="right" width="44" src="./assets/icons/news.svg" alt="">**AI News Agent**](https://github.com/kayzenline/ai-news-agent) · `FastAPI`<br>
按订阅主题生成每日简报，发布前逐条核对来源链接是否来自本次检索。

[<img align="right" width="44" src="./assets/icons/rail.svg" alt="">**Rail Network Simulator**](https://github.com/kayzenline/rail-network-sim) · `Java 21`<br>
按时间步模拟铁路运行。如果货物在抵达前就会变质，列车会拒绝装载。

[<img align="right" width="44" src="./assets/icons/portfolio.svg" alt="">**Portfolio Rebalancer**](https://github.com/kayzenline/duxiaoman-portfolio-loop) · `React`<br>
用固定行情逐笔模拟调仓，比较交易前后的持仓比例和集中度。

[<img align="right" width="44" src="./assets/icons/copilot.svg" alt="">**AI Copilot**](https://github.com/kayzenline/ai-copilot-extension) · `TypeScript`<br>
在 Chrome 中选中文字，即可在侧边栏查看本地或云端模型给出的解释。

[<img align="right" width="44" src="./assets/icons/notes.svg" alt="">**Slides to Obsidian**](https://github.com/kayzenline/slides-to-obsidian) · `Claude Code`<br>
把课堂幻灯片整理成中英双语笔记，保留定义、公式和示意图。

<details>
<summary>更多工具与课程项目</summary>

- [X Report Reminder](https://github.com/kayzenline/x-report-reminder) 跟踪 X 上分享的文章，把摘要保存到 Obsidian。
- [Sharpie](https://github.com/kayzenline/sharpie-portfolio) 记录了我如何把部分 Shell 语法翻译成 Python，包括引号处理和变量展开。
- [Project Bounty](https://github.com/kayzenline/Project-Bounty) 是团队课程项目。我用 TypeScript 实现了任务管理接口和资源归属校验，并编写了 HTTP 测试。

</details>

## 已合并的开源贡献

- [DSPy #10575](https://github.com/stanfordnlp/dspy/pull/10575) · 统一了 `A | B` 和 `Union[A, B]` 在适配器提示词里的显示格式。
- [MLflow #26485](https://github.com/mlflow/mlflow/pull/26485) · 修复了指标名和运行 ID 末尾带换行符也能通过校验的问题。
- [magents #49](https://github.com/abnegate/magents/pull/49) · 让搜索摘要沿 UTF-8 字符边界截取，避免截断字符导致程序崩溃。
- [cua #5125](https://github.com/trycua/cua/pull/5125) · 与其他开发者一起修复了 macOS 单个窗口坐标异常导致整个窗口列表读取失败的问题。
