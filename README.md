# 老陈技术汇报 PPT

面向中文学术报告、教学、产品介绍、操作培训和文化叙事。可以只写知识树或上屏文案，也可以从个人默认模板制作可编辑 PowerPoint。结果页让人一眼找到差异，原理页用能跟着算的例子讲清关系，设备页把操作对应到实际部件。新建或整体重做的讲演稿逐页编排原生动画。

**当前版本 0.1.33 · 作者 老陈 · [MIT License](LICENSE)**

Chinese presentations for Codex, with a personal default template, audience-specific writing, editable figures and native slide animation.

## 能做什么

整套制作从材料、听众和用途开始，交付可编辑演示文稿。也可以只换一张图、改一段话、诊断一页或交付知识树。讲演稿按点击顺序展开，阅读稿直接展示完整图文。[使用入口](skills/laochen-technical-ppt/SKILL.md) · [制作实例](skills/laochen-technical-ppt/references/worked-examples.md)

## 0.1.33 精简制作说明

主文件把重复的工作流程合为一条，从写正文一直到看成稿。配图讲清如何按实际版位试裁、去哪里补找合适原件、何时调用生图。字体、图表、原生动画和具体改稿案例按需查阅。[配图指南](skills/laochen-technical-ppt/references/asset-sources.md) · [制作手法](skills/laochen-technical-ppt/references/implementation-and-checks.md)

<details>
<summary>查看 0.1.18 至 0.1.32 的更新记录</summary>

## 0.1.32 先找好图，再按版面生图

配图先看现有材料、旧稿和素材库。现有素材没有合适的，再从用户推荐的网站和其他相关来源联网找原件。前两步都找不到合适素材时，调用 ImageGen 按当页构图制作插画或示意图。[配图方法](skills/laochen-technical-ppt/references/asset-sources.md#choose-reuse-search-drawing-or-generation)

选图时把候选放进 PPT 的实际版位，看主体是否显眼、裁切后关键部件是否清楚、背景和色调是否融入整稿。以风机霍尔信号为例，说明怎样选整机图、放大传感器部位并添加原生标注。[选图与裁切](skills/laochen-technical-ppt/references/asset-sources.md#visual-quality-and-image-replacement)

## 0.1.31 默认模板与上屏表达

新建汇报会优先采用本次指定的模板或视觉方案，其次采用本机设置的《汇报模板》。局部修订沿用待改原稿。个人模板放在插件版本目录之外，更新 Skill 后同样可用。[默认模板位置与开稿方法](skills/laochen-technical-ppt/references/template-selection.md#personal-default-template)

[版式规则](skills/laochen-technical-ppt/references/layout-and-style.md#compose-for-the-first-look)根据结果、原理和设备选视觉重心，把标注放到证据旁，按中文意群安排换行。[文案规则](skills/laochen-technical-ppt/references/worked-examples.md#write-for-the-listener)区分课堂和同行汇报的开头，把方法、读数和判断写具体，只保留影响解释或决策的限定。

## 0.1.30 七字标题与图文讲解

- 决策汇报开场交代各对象的处置和范围。多章节报告沿前一章得到的认识往下讲，最后回到开场要解决的问题。[整场组织](skills/laochen-technical-ppt/references/research-explanation.md#choose-the-explanation-from-the-scene)
- 自拟页题和章名不超过七个非空白字符，完整判断写进可见正文。图文顺着“图中看见什么、据此明白什么、对当前问题有什么用”展开，机制页说明具体哪一步因此改变。删去报完数便结束、例行强调“仍需验证”的句子。[七字标题示例](skills/laochen-technical-ppt/references/worked-examples.md#titles-from-page-content) · [图文前后对照](skills/laochen-technical-ppt/references/worked-examples.md#explain-what-a-figure-changes)
- 排查方案写明要取哪些记录、凭什么区分可能原因。[开场与末页示例](skills/laochen-technical-ppt/references/worked-examples.md#decision-briefing-and-diagnostic-handoff)
- [长篇比较](skills/laochen-technical-ppt/references/paired-evaluation.md#skill-revision-checks)在匿名成稿上检查开场、章间承接和末页的可执行性。

## 0.1.29 从图中证据到判断，让讲解逐页推进

- 写正文时把关键差异放回听众正在考虑的问题，分别核对图、记录或公式各能说明什么。[风机结果页](skills/laochen-technical-ppt/references/visual-cases.md#window-result-and-tradeoff)用相同教学数据示范怎样讲出偏差与更新时间的取舍。
- 把相邻几页连起来讲，再展开完整正文。用[平场校正的连续三页](skills/laochen-technical-ppt/references/method-talks.md#connect-an-overview-to-its-detail-slides)示范怎样从读数差异引出参考光，又回到新帧上的两个位置。
- [中文改写](skills/laochen-technical-ppt/references/worked-examples.md#natural-chinese)增加段落示例，[制作核对](skills/laochen-technical-ppt/references/implementation-and-checks.md#minimum-production-confirmation)检查关键证据和真实转折，[修订比较](skills/laochen-technical-ppt/references/paired-evaluation.md#skill-revision-checks)要求从匿名成稿指出改善与仍拗口的原句。

## 0.1.28 学术方法专题与跨页讲解

- [学术方法专题](skills/laochen-technical-ppt/references/method-talks.md)从听众要解释的问题出发，安排前置知识、传统参照、核心方法和贯穿案例，给出三级知识树和可直接上屏的讲解示范。
- 方法导读与详页使用一致的父子关系。读者能区分训练、离线标定与单次运行，也能跟随中间产物抵达最终输出。
- 原理页解释操作及作用，数据页说明观察支持的判断。复杂机制、科研数据和硬件原图按投影或阅读尺寸选择图证与局部标记。详细出处归入备注，必要条件和署名在相应位置可见。
- 复用原有 A/C 交接，按请求区分样段、知识树和完整制作。修改章节后连读导读与详页，检查图证、页码和引用。[可编辑平场校正案例](skills/laochen-technical-ppt/references/visual-cases.md#academic-method-chapter)含原始材料、旧稿、新稿及知识树。

## 0.1.27 正文为主体，图辅佐文字

- 核心规则和制作顺序明确先定演示内容、形成完整上屏正文，再按正文需要配图；图片识别、图例和部件标签不能替代正文。
- 区分正文与图注：实验页讲实际做法及条件，结果页讲观察、比较依据与判断；材料支持的计算和解释可充分展开，保留事实与推断的边界。
- 版式支持连贯段落、完整步骤、结果分析配证据图表及纯文字页；模板选型检查必要正文是否有可读空间，不用图文面积配额决定质量。
- 完整制作默认由专门 A 内容子代理决定整稿主线、每页要演示什么并写出完整正文，C 制作子代理据此制作；B 提供支持材料、D 选模板，按实际需要加入。A 回看成稿，主代理统一整合；局部修改不自动扩成全流程，不新增用户审批。
- 正文优先讲实际做法、原理、观察与判断；计划写具体行动，结果直接说明指标和差距，减少反复“尚未”“不代表”等防御性清单，必要条件仍就近说明。
- 制作检查先读保存后的正文，再核对配图如何支持；同步修订 [连续研究示例](skills/laochen-technical-ppt/references/research-and-revision-examples.md#research-argument-across-four-slides) 及 [修订验证](skills/laochen-technical-ppt/references/paired-evaluation.md)。
- 增加 [正文先行的四页完整案例](skills/laochen-technical-ppt/references/visual-cases.md#body-copy-and-production-handoff)，保留原始材料、A 的内容稿、C 制作的可编辑 PPTX 和检查记录，供核对正文如何进入最终页面。
- 原生可编辑、讲演版逐页原生动画、自然标题、局部修改边界和按影响范围复验的要求继续保留。

## 0.1.26 规则精简与案例修正

- 主文件集中任务范围、有效底线和按需入口；合并内容深度、素材选择、检查例外与协作重复，保留原生编辑和讲演版逐页原生动态。
- 介绍与方法比较默认具体主题标题；必要身份、输入、单位和条件就近表达，避免例行灰色副标题，同时保留有依据的发现标题。
- 将网站条目集中到 [来源目录](skills/laochen-technical-ppt/references/source-catalog.md)，仅在素材缺口需要时读取；保留所有原有入口与特有许可说明。
- 保留历史对比稿，新增 [修正版可编辑案例](skills/laochen-technical-ppt/references/visual-cases.md#current-corrected-examples)，修正文案与小字并检查实际渲染和 PowerPoint 动画视频；准确记录检查范围。
- 修订验证按行为与实际成果判断，不要求旧段落逐字不变；区分首次完成稿问题和修复后质量，避免只追加规则。

## 0.1.25 内容驱动版式与同输入出片比较

- 增加 [版式选择与稿内参数](skills/laochen-technical-ppt/references/layout-and-style.md)：从比较、路径、整体局部、公式和数据关系选构图，按实际拥挤原因调整，复用本稿字体层级、间距、颜色含义和标注样式。
- 增加 [可视改稿案例](skills/laochen-technical-ppt/references/visual-cases.md)，保留合成教学材料、可编辑 PPTX 和真实渲染；案例说明取舍，不能当作普遍改善证明或固定模板。
- 增加 [同输入出片验证](skills/laochen-technical-ppt/references/paired-evaluation.md)：冻结旧版和输入，独立制作、实际渲染与相关播放检查，记录改善、退步及适用范围；公开案例后续作为教学/回归材料。
- 原有内容深度、中文表达、模板保留、可编辑性、局部修改边界和逐页原生动态要求保持不变；不新增默认审批或普通制作任务的跨场景测试。

## 0.1.24 自然具体的页面标题

- 按页面实际内容选择主题短语、操作、问题或有据发现，技术介绍可直接命名具体对象与方面；避免将讲者提醒、口号和整段解释压成标题。
- 增加 [标题判断](skills/laochen-technical-ppt/references/research-explanation.md#titles-and-cover-copy) 与 [改写案例](skills/laochen-technical-ppt/references/worked-examples.md#titles-from-page-content)，区分真实操作顺序与空泛句框，不机械禁词或统一全部句式。
- 整理章节标签、页标题和图题的作用；在授权范围内减少重复，用户指定标题和局部修改范围继续保留。
- 同步修订较长的内置示例标题，将具体步骤、数据解释和条件保留在正文；内容深度、模板选型、可编辑性与逐页原生动态要求不变。

## 0.1.23 比较论证、具体改稿与模板选型

- 比较模型时辨明输出对象、输入与适用条件，区分可比较的结构与有数据支持的性能；贡献表达区分新增能力与实际收益。
- 将结果型结论追到对应对象、工况、指标和证据，区分方法表现与研究问题的回答，保留部分达成和不确定性的实际含义。
- 改稿先判断知识缺口、关系混杂或显示问题；用具体例子说明如何删重复、补必要条件，以及整理平台、流程、配置和日志。
- 新增 [研究论证与改稿案例](skills/laochen-technical-ppt/references/research-and-revision-examples.md)：不同输出模型的一页比较、四页连续教学研究、复杂结果页分镜及按用途改写技术页。案例设定完整，原生对象与动态按讲解安排。
- 新增 [模板选型参考](skills/laochen-technical-ppt/references/template-selection.md)，纳入 Slidesgo、SlidesCarnival、iSlide、优品 PPT、SlideModel 和 PresentationGO，区分成套模板与组件，检查代表内容页、可用格式和实际使用条件。新稿按场景选择，已有模板和局部修改沿用确认方向。
- 增加可选 D 模板选型专项，主代理统一选型与交接；D 可与 A 并行，完成后释放名额再推进 B/C，四种角色不要求同时运行。C 或主代理保持唯一权威 PPTX 写入权。
- 沿用可编辑性、逐页原生动态、局部修改及必要效果核验；问答准备按场景需要执行，不新增默认审批、页数或固定检查表。

## 0.1.22 内容充分性与深入讲解

- 将单页任务明确为一个需要完成的解释或论述，允许相关模型、公式、图表和证据同页组织；按实际做法、差异或判断依据检查内容，不以少字、卡片数或留白比例判断质量。
- 修正介绍任务中过度限制已有结果与验证的表述，补入研究问题、方法、证据和结论的对应，以及研究现状归纳、实验/理论/仿真细节选择。
- 明确多面板也可以构成一个主要结构，保留有用的技术解释、变量和文献归属；增加独立教学设定的多模型比较与实验平台页改写案例。
- 将内容充分性并入原有制作核对和协作交接，检查必要知识在最终页面中仍然可见；补充数学符号语义、仿真结果图和问答材料的条件处理。
- 保留可编辑性、讲演版逐页原生动态、模板与局部修改边界，以及必要渲染和播放检查；不新增固定字数、公式数量或审批步骤。

本版的行为验证可分别检查文案、图文安排和分镜；这些检查不替代实际 PPT 的渲染、原生对象编辑和播放验证。

## 0.1.21 按设计问题选择参考

- 在 [参考选择表](skills/laochen-technical-ppt/references/asset-sources.md#content-methods-and-complete-talk-examples) 中补入 Deck.gallery、Data Viz Project、Information is Beautiful Awards 和 Motionimo，分别用于整套版式、图形选型、信息叙事与动态分镜；Curated.design 和 Page Flows 作为视觉与软件培训的按需补充。
- 扩充现有参考转化方法：查看相关页及相邻页面、区分讲演与阅读用途、按本次信息关系选图、把长网页或交互作品转成页面，并明确运动对象的起止状态和固定参照。
- 保留主规则和已有来源，复用现有可编辑性、原生动态与效果检查要求；材料足够即停止检索，访问受限时使用合适的可访问来源，不新增默认审批、付费或安装要求。

## 0.1.20 设计参考与转化

- 加入 [Recent](https://recent.design/) 作为构图、配色、图片处理与动态的参考入口，按当前视觉问题选读作品。
- 补充 [参考转化方法](skills/laochen-technical-ppt/references/asset-sources.md#adapt-design-references)：提取视觉规律，适配中文与演示场景，制作所需原生对象，并入现有渲染和动态效果检查。
- 保留模板、局部修改、内容证据、可编辑性与动态规则；不新增默认选型或审批环节，不打包第三方作品。

## 0.1.19 按修改范围核验效果

- 新增或修改版式后查看受影响页面的实际渲染；新增或修改动画、交互或播放顺序后核对实际效果。
- 局部修改不扩大为全稿回归，完整排练与无障碍专项按任务需要执行，不增加默认审批节点。
- 必要效果检查受阻时报告具体限制与实际检查层级，保留可用成果，不以对象写入代替效果验证。

## 0.1.18 素材网站索引

- 新增 SVG Repo、Storyset、PresentationGO、LottieFiles、NASA SVS、Smithsonian Open Access、Our World in Data 和 Poly Haven 八个入口，按适用场景、素材格式与使用条件整理。
- 从矢量对象、场景插画、PPT 组件、动态参考、科学可视化、馆藏实物、公共数据和三维素材中按需选择；保留已有来源和复用途径，网站名单不限制继续发现合适原件。
- 明确署名、条目许可、公开再分发和账户条件，区分矢量/三维源文件、媒体动画与 PPT 原生对象，不把下载格式视为可编辑性或动画实现的保证。

具体入口见 [素材网站索引](skills/laochen-technical-ppt/references/asset-sources.md#additional-asset-libraries)。本版沿用按场景选材、图文共同修订和无模板时建立一致视觉方向的流程，保留自然中文成稿、讲演版逐页原生动态、原生可编辑要求，以及按本次用途和修改范围完成必要制作核对后直接交付的方式。Skill 只提供链接和使用方法，不打包第三方素材。

</details>

## 安装到 Codex

### 方式一：让 Skill Installer 安装

在支持 `$skill-installer` 的 Codex 中发送下面这段话：

```text
使用 $skill-installer 安装这个 GitHub Skill：
https://github.com/pirate-cc/laochen-technical-ppt/tree/main/skills/laochen-technical-ppt
请保留整个 Skill 目录，包括 agents、references、scripts 和 assets。
```

安装后，在下一轮对话选择或调用 `$laochen-technical-ppt`；如果列表没有更新，重启 Codex 再试。

### 方式二：手动安装

下载本仓库 ZIP，或克隆仓库：

```bash
git clone https://github.com/pirate-cc/laochen-technical-ppt.git
```

将 `skills/laochen-technical-ppt` **整个文件夹**复制到以下任一位置：

| 使用范围 | 目标目录 |
| --- | --- |
| 当前用户 | `~/.agents/skills/laochen-technical-ppt/` |
| 当前项目 | `<项目根目录>/.agents/skills/laochen-technical-ppt/` |

Windows 上 `~` 指你的用户目录。复制后，目标目录直接包含 `SKILL.md`、`agents/`、`references/`、`scripts/` 和 `assets/`。如果已有同名版本，先比较并保留自己的修改。

安装位置和 Skill Installer 的官方说明：[OpenAI：Build skills](https://learn.chatgpt.com/docs/build-skills)。

## 使用示例

提供本次材料、听众和输出位置即可使用已设置的个人默认模板。也可指定其他模板、沿用原稿或要求原创。

**科研组会讲演稿**

```text
使用 $laochen-technical-ppt，依据项目中的论文、实验记录和现有模板，
制作面向课题组的 15 分钟汇报。讲清问题、实际做法和结果，
保留原生文字、图表和逐页动态，输出到项目的 output/组会汇报.pptx。
完成制作核对后直接交给我自行检查。
```

**先看逐页知识树**

```text
使用 $laochen-technical-ppt，把旧稿作为资料，给首次接触该方法的学生梳理逐页知识树。
传统参照简讲，重点讲核心方法的原理和作用。按一级主题、二级知识点和每页任务画出分支，这轮交树即可。
```

**保留已有动画的局部修订**

```text
使用 $laochen-technical-ppt，把现有 PPT 第 5 页替换为提供的新截图，
只调整必要的图旁说明，保留其他页面、格式与动画，保存到原文件。
```

**无模板的操作培训**

```text
使用 $laochen-technical-ppt，根据所附操作记录和界面截图，
制作面向新同事的 6 页培训讲演 PPT。没有模板，视觉由你设计，
讲清操作和对应状态，保留原生文字、标注与逐页动态，
输出到 output/操作培训.pptx，完成后直接交给我。
```

**只审阅，不改文件**

```text
使用 $laochen-technical-ppt，检查这份 PPT 的讲解顺序、文案和图文对应关系。
只报告问题、位置和修改建议，不保存或修改 PPT 文件。
```

## 运行条件与能力边界

制作 PPTX 需要环境中的演示文稿工具。要沿用模板，提供模板文件或设置个人默认模板。讲演稿使用能写入并播放 PowerPoint 原生对象动画的工具，例如 Windows PowerPoint 自动化。联网取图和生图使用所在环境提供的相应服务。

## 仓库结构

```text
laochen-technical-ppt/
├── .codex-plugin/plugin.json          # 保留的 Codex 本地插件兼容清单
├── skills/laochen-technical-ppt/
│   ├── SKILL.md                      # Skill 主规则
│   ├── agents/openai.yaml            # 界面元数据
│   ├── scripts/start_from_template.py # 从个人或指定模板开稿
│   ├── assets/                       # 自制教学材料、可编辑讲义与案例
│   └── references/
│       ├── asset-sources.md          # 素材获取与复用规则
│       ├── source-catalog.md         # 按需读取的来源目录
│       ├── template-selection.md     # 已有模板与新稿选型
│       ├── layout-and-style.md       # 内容关系与稿内视觉参数
│       ├── method-talks.md           # 学术方法专题与逐页知识树
│       ├── visual-cases.md           # 内容交接、历史对比与修正版案例
│       ├── paired-evaluation.md      # Skill 修订验证
│       ├── collaboration.md          # 按需协作与单稿写入
│       ├── implementation-and-checks.md
│       ├── research-explanation.md   # 讲解逻辑与中文成稿
│       ├── research-and-revision-examples.md
│       └── worked-examples.md        # 任务边界与制作示例
├── LICENSE
└── README.md
```

这是通过 GitHub 分发的 Skill 源码；安装请使用上面的 Skill Installer 或手动方式。仓库中的插件兼容清单保留原包信息，不表示已经上架官方插件目录。

## 修改与分享

欢迎 Fork、修改、商用和再分发本仓库原创内容，请按 [MIT 许可证](LICENSE) 保留版权与许可声明。参考资料中链接的第三方网页、图片、字体、工具及代码仍适用各自许可证；本仓库许可证不替代其授权。

反馈问题请使用 [GitHub Issues](https://github.com/pirate-cc/laochen-technical-ppt/issues)，说明期望行为、实际行为和相关工具环境。分享示例前请去除个人信息及未获授权的项目数据。
