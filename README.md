# One-click Website Generator

把一句公司、产品、服务、活动或个人品牌介绍，变成可在本地运行和验收的完整官网：它会整理最小需求、写真实文案、确定视觉方向、实现响应式页面，并运行适用的构建与预览检查。

它不是外部建站 SaaS，也不要求把 Skill 上传给 OpenAI。你的后端或 Agent 只要能读取 `SKILL.md`，并提供文件、命令行和可选的浏览器工具，就能执行这套流程。

## 安装

本机已经直接安装在 Codex 全局 Skill 目录。兼容 agent-skills 的环境可使用：

```bash
npx skills add leetimevoyage-web/one-click-website-generator --skill one-click-website-generator
```

发布仓库：`leetimevoyage-web/one-click-website-generator`。

设计研究来源（仅作机制借鉴，未复制其实现）：https://github.com/kostja94/marketing-skills; https://github.com/leonxlnx/taste-skill; https://github.com/joeseesun/qiaomu-website-develop; https://github.com/anygenio/anygen-skills

## 前置条件

- [ ] 宿主 Agent 能读取本地 `SKILL.md`
- [ ] 需要真正创建网站时，宿主提供项目目录写入和命令执行能力
- [ ] 需要视觉验收时，宿主提供浏览器或截图工具
- [ ] 部署、域名、付费服务和外部账号操作均另行明确授权

## 你可以直接这样说

- “一句话帮我生成一个产品官网：给餐饮门店用的 AI 电话客服，先本地预览。”
- “在这个现有项目里重做公司官网首页，保留原来的技术栈。”
- “给我的个人品牌做一个响应式官网和作品集页面。”
- “Build and preview a complete landing page for my consulting service.”

默认行为是生成、构建、预览和验收本地网站。部署、购买服务、创建外部账号、绑定域名和正式发布都需要你另行明确同意。

## 自建网站如何调用

1. 后端读取本 Skill 的 `SKILL.md`。
2. 把它作为 Agent 的系统/开发者指令，与用户的一句话需求一起发送给你选择的模型。
3. 模型返回文件、命令行、浏览器等工具调用；你的后端执行允许的调用，再把结果回传给模型。
4. 循环到模型输出最终的项目路径、预览方式和验收报告。

因此，Skill 不等于一个需要上传的模型文件；它是“指令 + 工具权限 + 执行循环”。只调用一次普通聊天接口而不实现工具循环，模型通常只能给出代码文本，不能真正创建并验收网站。

## 验证

```bash
python3 /Users/nouyuchen/.codex/skills/qiaomu-meta-skill/scripts/validate_skill.py /Users/nouyuchen/.codex/skills/one-click-website-generator
python3 /Users/nouyuchen/.codex/skills/qiaomu-meta-skill/scripts/trigger_eval.py /Users/nouyuchen/.codex/skills/one-click-website-generator --cases evals/trigger_cases.json
```

## Troubleshooting

- **只返回代码，没有生成文件：** 宿主网站没有实现文件工具或工具调用循环。
- **不能本地预览：** 给执行容器开放项目目录，并允许运行项目自己的构建/预览命令。
- **页面能打开但未做视觉验收：** 增加浏览器或截图工具；没有该工具时 Skill 会把检查标为 `not run`。
- **没有自动上线：** 这是安全边界。请另行明确部署平台、域名和发布授权。
- **文案缺少客户案例或数据：** Skill 不会编造证明材料，请提供真实数据或保留为待补内容。

## 边界

适合营销型公开网站，不适合后台管理系统、复杂业务应用、纯后端 API、知识学习站或单纯的部署任务。相关任务应交给更专门的 Skill。

## License

MIT License，Copyright (c) 2026 leetimevoyage-web。
