# UI 设计资料来源与使用范围

以下八项是本技能的设计依据。说明和案例已按中文网页项目重新组织。网页和应用仍使用自己的前端框架、品牌规范与交互库。源项目的安装命令、自动执行脚本、项目初始化和发布流程均未引入。

| 来源 | 采用的内容 | 授权与署名 |
| --- | --- | --- |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/.claude/skills/ui-ux-pro-max/SKILL.md) | [本地目录](catalog.json)中的产品、配色、排版、风格、图表和体验资料 | Next Level Builder · [MIT](licenses/ui-ux-pro-max.txt) |
| [Impeccable](https://github.com/pbakaus/impeccable/blob/98b3a9d307d5e2477bac5fba66b557c8728bf3ad/.agents/skills/impeccable/SKILL.md) | 区分用户来完成操作、做选择、阅读内容三类目的，按影响顺序检查与精修 | Paul Bakaus · [Apache 2.0](licenses/impeccable.txt) · [原项目声明](licenses/impeccable-NOTICE.md) |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill/blob/033b4aa63209158a6a8dd90c8a20bc2e782efbca/skills/taste-skill/SKILL.md) | 主视觉、内容与素材关系、参考提炼、宽窄屏构图检查 | Leonxlnx · [MIT](licenses/taste-skill.txt) |
| [Interface Design](https://github.com/Dammyjay93/interface-design/blob/2f9be3206855bcb2d1d0af262c8bae25cba6658d/.claude/skills/interface-design/SKILL.md) | 业务界面的视觉重心、信息密度、间距层级、组件复用和项目一致性 | Damola Akinleye · [MIT](licenses/interface-design.txt) |
| [Frontend Design](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design/SKILL.md) | 从产品主题出发选择版式、字体和文案，减少模板化装饰 | Anthropic · [Apache 2.0](licenses/apache-2.0.txt) |
| [Frontend App Builder](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-apps/skills/frontend-app-builder/SKILL.md) | 全页构图、按需制作概念图、从视觉稿提取组件、浏览器对照 | OpenAI · [插件清单标注 MIT](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-apps/.codex-plugin/plugin.json) |
| [Ant Design Skill](https://github.com/AntGroupDesign/Ant-Design-Skill/blob/a79207836fa1e29b442cd3e88320b94e2a094da9/ant-design-skill/SKILL.md) | 将[表格](https://github.com/AntGroupDesign/Ant-Design-Skill/blob/a79207836fa1e29b442cd3e88320b94e2a094da9/ant-design-skill/references/components_Table.md)和[表单](https://github.com/AntGroupDesign/Ant-Design-Skill/blob/a79207836fa1e29b442cd3e88320b94e2a094da9/ant-design-skill/references/components_Form.md)指南改写为跨框架的筛选、批量操作、详情及分步填写建议，未采用组件源码 | AntGroupDesign / Ant Design Skill · [文档 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [原项目许可](licenses/ant-design.txt) |
| [Web Design Guidelines](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/SKILL.md) | 将[检查范围](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/references/command.md)融入页面验收，涵盖焦点、输入、键盘、触摸、布局和导航 | Vercel · [项目说明标注 MIT](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/README.md#license) |

## 本地资料

[原始设计数据](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/src/ui-ux-pro-max/data)由 Next Level Builder 提供。按相同产品编号和名称合并 products、colors、ui-reasoning 的相关字段。styles 仅保留 active 和 supplemental 状态。另选取 typography、charts、ux-guidelines 和 landing 中用于设计判断的字段。增加中文检索词，转换为 JSON。检索脚本为本技能独立实现。字体仅列名称，不含字体文件。原资料中的建议应结合当前产品和真实界面验证。

对比度参考万维网联盟的《Web 内容无障碍指南》[文字对比度](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)与[非文字对比度](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)说明。
