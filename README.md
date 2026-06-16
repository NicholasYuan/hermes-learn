# hermes-learn ☤ —— 从零重建一个 Agent OS(渐进式教学)

> 通过亲手重建,理解 [Nous Research 的 Hermes Agent](https://github.com/NousResearch/hermes-agent) 这类「AI Agent 操作系统」是怎么一步步长出来的。

这不是又一个 agent 框架,而是一套**教学项目**:每个大版本是一个**能跑的里程碑**,配一篇讲解。你可以 `git checkout v1` 看最干净的起点,然后顺着版本号一路看它如何演化成一个完整的 agent OS。

## 这个项目适合谁

- 想搞懂「AI agent 到底是什么」而不只是调框架的人
- 想读懂 Hermes / Claude Code / OpenClaw 这类 agent 内部原理的人
- 喜欢「自己造一遍轮子」式学习的人

## 怎么用这个仓库学

1. 从 **v1** 开始:`git checkout v1`,读 [`learn-readme/v1-minimal-loop.md`](learn-readme/v1-minimal-loop.md)
2. 跑起来,改一改,玩坏它
3. `git checkout v2` 看下一步加了什么、为什么
4. 学习索引见 [`learn-readme/README.md`](learn-readme/README.md)

> 💡 每个大版本都有一个 git tag(`v1`、`v2`…)。tag 上的代码是「那一步的干净快照」,不会被后续版本干扰。

## 版本路线图

| 版本 | 代码做到什么 | 学到的核心概念 | 状态 |
|------|------------|--------------|------|
| **v1** | 最小 agent loop + 读写文件 + 跑命令 | agent 的本质 = 带工具的 while 循环 | ✅ |
| v2 | 工具自动发现、可中断、更好的 CLI | 松耦合 / 可观测 / 可中断 | 计划中 |
| v3 | SQLite 会话持久化 + 斜杠命令 | 怎么让 agent 记住对话 | 计划中 |
| v4 | Prompt 分层 + 上下文压缩 | prompt 工程 / 缓存友好 | 计划中 |
| v5 | 记忆 + 自学习闭环 | Hermes 的灵魂,也是创新点 | 计划中 |
| v6+ | 消息网关 / 子 agent / 定时任务 | 从「工具」长成「OS」 | 计划中 |

## 快速开始(v1)

```bash
# 1. 装依赖(推荐用 uv,也可以用 pip)
pip install -e .

# 2. 配置模型(支持任何 OpenAI 兼容接口:OpenAI / OpenRouter / FRIDAY / 本地 vLLM)
cp .env.example .env
# 编辑 .env,填入 OPENAI_API_KEY,按需改 OPENAI_BASE_URL 和 MODEL

# 3. 启动
myos
```

然后就能对话了,比如:「帮我在当前目录创建一个 hello.py,打印 hello world,然后运行它」。

## 设计原则(继承自 Hermes)

整个项目围绕这几条原则演进,从 v1 就开始体现:

- **平台无关的核心** —— 一个 `Agent` 类服务所有入口,平台差异只在入口层
- **松耦合** —— 工具/插件用注册表自注册,核心不维护硬依赖列表
- **可观测执行** —— 每个工具调用都对用户可见
- **可中断** —— 能随时打断当前操作
- **Prompt 稳定性** —— 系统 prompt 对话中途不乱改(缓存友好)

## License

MIT —— 自由学习、修改、分享。

灵感与设计原则来自 [Nous Research 的 Hermes Agent](https://github.com/NousResearch/hermes-agent)(同为 MIT)。本项目是独立的教学重建,不含 Hermes 源码。
