# 学习索引

这里是 hermes-learn 的「教材」目录。每个大版本一篇,从最小的 agent loop 讲起,
逐步加东西,直到长成一个完整的 agent OS。

## 怎么配合代码学

每篇讲解都对应一个 git tag。建议这样:

```bash
git checkout v1     # 切到该版本的干净代码
# 读对应的 learn-readme/vN-xxx.md
# 跑、改、玩
git checkout main   # 看最新进度
```

## 目录

| 篇 | 主题 | 一句话 |
|----|------|--------|
| [v1 — 最小 agent loop](v1-minimal-loop.md) | agent 的本质 | 一个 agent 就是「带工具的 while 循环」 |
| _v2 — 工具系统_ | 松耦合 / 自动发现 | (计划中) |
| _v3 — 会话持久化_ | 记住对话 | (计划中) |
| _v4 — Prompt 与压缩_ | 上下文工程 | (计划中) |
| _v5 — 记忆与自学习_ | Hermes 的灵魂 | (计划中) |

## 学习建议

- **先跑通,再读源码,最后读讲解** —— 有了直观体验,文字才好懂。
- **动手破坏** —— 把 system prompt 改了、把工具删了,看会发生什么。
- **对照 Hermes** —— 每篇末尾会指出「Hermes 在这块是怎么做的」,方便你去读它的源码。
