# 师景文 · Javen Shi

**增长 × 数据 × AI 编排。** 把混乱的运营信号变成能被复核的数字，再把「这个数字为什么算数」做成系统。

中国矿业大学市场营销本科（2028 届）。目前在 SP1 / N1 做人才数据与增长分析平台：指标口径、身份合并、评估工具，以及决定一张看板能不能上线的发布门禁。

<a href="https://ste1venn.github.io/">
  <img src="assets/hero-blender.png" alt="师景文 · 增长 × 数据 × AI 编排 — 打开 3D 交互主页" width="100%">
</a>

> 上图来自可交互的 3D 主页 —— [打开试试（拖动旋转 / 滚轮缩放）](https://ste1venn.github.io/)

---

## 我在做什么

- **指标体系要站得住。** 定义分母、归属边界和口径变更历史，让同一个数字在分析、执行和签字的人眼里是同一件事；最后写成规格说明，而不是代码里的一句注释。
- **要管线，不要表格。** 多源同步进 Postgres、定时全量重算、加密只读快照，发布前必须通过多份独立审计与回归测试——审计不过，看板不上线。
- **带分母的评估。** 在留出样本上做离线盲测，逐例对照，并明确写出证据支持什么、不支持什么；宁可报「尚未验证」，也不报一个复现不了的数。
- **Agent 编排是日常工作方式。** 多个专业 Agent 加编码 worker 并行推进，我负责目标、口径和验收线。一个人，一支小舰队，交付真东西。

---

## 公开作品

<table>
<tr>
<td width="50%">
<a href="https://ste1venn.github.io/"><img src="assets/javen-web.png" alt="Javen 的个人站：3D 交互首页"></a>
<b><a href="https://ste1venn.github.io/">个人站 · ste1venn.github.io</a></b> — 3D 交互首页 + 实习管线、作品、思考、关于我。内容通过 CMS 编辑，发布前由 CI 校验；字段不合规构建直接失败，坏页面发不出去。<br>
<sub>GitHub Pages · GitHub Actions · Pages CMS</sub>
</td>
<td width="50%">
<a href="https://ste1venn.github.io/statpick/"><img src="assets/statpick.png" alt="StatPick 统计选型训练场"></a>
<b><a href="https://github.com/Ste1venn/statpick">StatPick</a></b> — 把统计练成方法选型：108 道四段式题（选方法 / 查前提 / 算数值 / 说结论）、58 张方法卡、3 棵决策树、间隔复习与校准计分。<br>
<sub>HTML · JavaScript</sub>
</td>
</tr>
</table>

| 项目 | 是什么 | 技术栈 |
|---|---|---|
| **[Personal_Web](https://github.com/Ste1venn/Personal_Web)** | 带本地 RAG 助手的作品集：在个人知识库上检索，不依赖外部向量服务 | React · FastAPI · LlamaIndex · DeepSeek |
| **[WX_HTML](https://github.com/Ste1venn/WX_HTML)** | 在微信里原样渲染 HTML 报告：云函数写入静态托管，`web-view` 加载，并把备案约束写成真正的上线阻塞点 | 微信云开发 |
| **[iBeauty](https://github.com/Ste1venn/iBeauty)** | 文档排版规范化原型：字号、行距、段距规则批量套用，导出 DOCX | TypeScript |
| **[christmas](https://github.com/Ste1venn/christmas)** | 可交互 3D 场景：粒子针叶、实例化装饰、混沌→成型的状机、后期辉光 | React 19 · R3F · Three.js |

私有系统（人才数据平台、增长看板、寻访查重、AI 初筛评估）保持私有；上面是能公开的部分。

---

## 工作方式

- **先写定义，再写查询。** 大多数「数字不对」其实是「数字没被定义」。
- **让每个数可审计。** 公开发布的每个数字都能追到明细行；每次口径变更都有日期。
- **敢杀掉自己的指标。** 停掉一个无法验证的目标，比凑出它的完成率更有价值。
- **发布必须过门禁。** 决定上线的是测试与独立审计，不是信心。

---

## 工具栈

`SQL` · `Python` · `飞书多维表格` · `PostgreSQL` · `Excel` · `Git / GitHub Actions` · `Astro` · `React` · `FastAPI` · Agent 编排（Orca / Codex / OMP）

**语言：** 中文（母语） · 英语（CET-6）

---

<sub>正在找增长运营、达人 / 作者运营、增长分析方向的实习——希望工作里能碰到真实的人，而不只是看板。</sub>
