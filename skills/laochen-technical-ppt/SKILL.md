---
name: laochen-technical-ppt
description: "为中文学术、教学、产品、培训和文化演示组织知识树、写作上屏文案、制作或审阅 PowerPoint。从个人模板开稿，配图先找现有素材，再联网搜寻，仍无合适素材时调用生图。七字内拟题，用自然中文讲清技术内容，保留原生编辑与逐页讲演动画。"
---

# 老陈技术汇报 PPT

让听众看得出重点，也听得懂依据。新建或整体重做时，先用本次指定的模板或已确认的视觉方案。通常直接从本机的**个人默认《汇报模板》**开稿，按[默认模板入口](references/template-selection.md#personal-default-template)取得原件的工作副本。局部修改从正在改的稿子进入，明确要求原创或另选风格时按本次要求处理。

## Task scope

| 请求 | 范围 |
| --- | --- |
| 新建或整体重做 | 完整制作；讲演稿每页原生动画，包括封面、过渡和结束页 |
| 局部修改 | 只改指定对象与必要依赖，保留无关内容、格式和动画；新增页按用途制作，不补做全稿动画或重选风格 |
| 审阅、解释、诊断 | 报告位置、依据和建议；完整上下文已授权修复时执行修改 |
| 仅知识树、文案或素材 | 知识树用分支或嵌套列表展示主题、知识点与逐页任务。文案和素材按所求形式交付。用户只要提纲、样段或样页时止于该成果。静态、打印、纯阅读按其用途处理 |

混合请求分别处理，沿用已确认的安排与保留项。需要辨别边界时看[示例](references/worked-examples.md#task-boundary-cases)。

## Core requirements

1. **先把整场讲顺，再逐页写。** 决策或验收汇报有了证据，就在第一张能讲实质内容的页面交代各选项怎么处理、适用于什么范围。存在未决项时点明待定之处。原理课或探索性报告可从真正的问题起讲。长稿先把各章连成一段话，听众应能从上一章得到的结果，听出下一章为何值得讲。详页再接住具体疑问或继续用前页的结果，结尾回到开场的任务。
2. **把篇幅给做法、证据和解释。** 结果页选一个听众在图上找得到的差异，说明比较条件、判断及其用途。原理页点出哪一步改变哪个量，用一个算例把关系讲透。课堂可先摆出让人疑惑的现象，给同行汇报可先说判断。正文用完整的句子解释关系，图旁标注负责定位，数字和单位就近可读。将影响选择的条件写在所限的结论旁，其他篇幅留给本次究竟做了什么、发生了什么。[同一材料的两种讲法](references/worked-examples.md#write-for-the-listener)
3. **页标题不超过七个字。** 自拟页题和章名用简短、自然的词概括要点，如“四月差额最大”。结果或决策页在可见正文首句交代完整判断。教学页可用短问句开题，在本页用图、算例和正文给出答案。用户要求原样保留的正式题名沿用原文。[标题写法与计数](references/research-explanation.md#titles-and-cover-copy) · [讲者提醒与来源的位置](references/research-explanation.md#audience-facing-qualifications-and-small-text)
4. **把最醒目的位置留给关键关系。** 沿用模板的母版、字体和边界。数据页把强调色和标注落在关键差额，原理页让可比状态共用尺度，设备页从整机位置引向相关部件。用留白把同组内容聚在一起。按中文词组、数值与单位安排换行，让读者顺着一句话就能找到图中证据。[视觉重心与中文断行](references/layout-and-style.md#compose-for-the-first-look)
5. **按顺序找适合上屏的图。** 先在项目文件、旧稿和已有素材库里找。没有合适素材，就在互联网上按对象和用途找原图或可编辑素材，从用户推荐的相关网站扩展到原作者、厂商、论文附图和专业图库。两步都找不到合适素材时，调用 ImageGen 制作所需插画或示意图。把候选图放进本页构图看主体、裁切和风格。真实设备、操作和实测结果用对应原件或数据来说明，密集图按需直接标名或局部放大。[配图方法](references/asset-sources.md#choose-reuse-search-drawing-or-generation)
6. **保留原生编辑与逐页动画。** 文字、表格、图表数据、技术图组件及连接按约定粒度编辑，照片和背景可为图像。新建或整体重做的讲演稿每页都有原生对象入场、强调或动作，简单页可一次协调入场。复杂图直接演示路径、转动、放大或真实状态切换，标识与说明同步，基准和已讲过的对象留在画面上。
7. **看保存后的实际结果。** 缩看代表页，指出第一眼看到的图中关系。按观看尺寸查看中文断行和标注，顺口念一遍正文，修正绕口或同义复述的句子。连读开场、换章与末页。交接排查时照着末页推演各结果该查哪里。[制作核对](references/implementation-and-checks.md#minimum-production-confirmation)覆盖实际渲染、对象和原生播放，[排查示例](references/research-explanation.md#diagnostic-follow-up)给出具体写法。

## Working with other skills

按[目的地与工具能力](references/implementation-and-checks.md#choose-the-working-surface)选路线。本次要求、用户默认和更高层约定优先，已有稿沿用其目标应用，未约定目的地时默认本地 PPTX。所选工具需能保留本次要求的模板、编辑粒度与动画。

## Choose task complexity

完整 PPT 制作（新建或整体重做）默认启用专门的 **A 内容子代理**：先确定整稿主线、每页要演示什么，再交完整上屏正文。主代理统筹，**C 制作子代理**依据 A 的内容稿完成 PPT；B 素材与 D 模板按实际需要加入，见 [协作与交接](references/collaboration.md)。局部修改、仅审阅或仅文案按本次范围处理，不自动补齐全套角色；子代理不可用时由主代理依次承担并说明。正式 PPTX 和脚本只有一个写入者，不新建用户聊天代替子代理。

## Complete the requested deck

局部修改从已有成果进入，其他制作按依赖推进：

1. **准备底稿。** 区分指定模板、待改原稿与仅供取材的旧稿。依开头的模板顺序取得副本，从中选择合适的内容页。用本次章节、报告人和实际材料替换样例，再按确认的范围、页数或时长制作。
2. **组织章节和逐页正文。** 完整制作由 A 读原材料和图表，在现有页计划里先串起各页的意思，再把关键观察、推理及用途写成上屏正文；图表明细按需取用。已认可的样段用来校准讲解深度和语气。学术原理讲解或跨页导读见[方法专题](references/method-talks.md)，读数、判断与中文段落见[讲解与文案](references/research-explanation.md#figure-and-adjacent-explanation)。改稿先诊断[知识、关系或显示问题](references/research-explanation.md#diagnose-the-explanation-gap)，再选[版式](references/layout-and-style.md#choose-a-layout-from-the-relationship)。
3. **配图并制作。** 需要配图时按第 5 条依次取材。把最该看的对象放到主位，按版面裁切，将解释它的句子放在邻近位置。素材提供了新的事实时修订正文。复用模板页和原生对象，按真实字体排版，再安排分层和讲述中的动作。
4. **保存、检查、交付。** 执行第 7 条，提供一个权威最新版、直接可用入口、实际验证和影响使用的限制。某页受阻时继续其他独立工作，不静默改变交付要求。

## Read references as needed

| 当前需要 | 入口 |
| --- | --- |
| 逐页知识树、学术原理专题、导读与详页 | [按场景安排知识树](references/research-explanation.md#choose-the-explanation-from-the-scene)／[方法专题与示例](references/method-talks.md) |
| 内容深度、研究论证、标题与标签位置 | [讲解与文案](references/research-explanation.md) |
| 个人默认模板、指定模板与构图 | [开稿入口](references/template-selection.md#personal-default-template)／[视觉重心与中文断行](references/layout-and-style.md#compose-for-the-first-look) |
| 找现有素材、联网找图或生图 | [配图方法](references/asset-sources.md#choose-reuse-search-drawing-or-generation)／[联网来源举例](references/source-catalog.md) |
| 对象、字体、图表、动画与验证 | [制作与核对](references/implementation-and-checks.md)，复杂效果查 [效果选择](references/implementation-and-checks.md#choose-the-effect-from-the-explanation) |
| 需要具体示范 | [制作案例](references/worked-examples.md)／[研究改稿](references/research-and-revision-examples.md)／[可视案例](references/visual-cases.md)；事实用本次来源，不照搬数字与布局 |
| 修改 Skill 或明确要求前后比较 | [修订验证](references/paired-evaluation.md)，不加入普通 PPT 制作流程 |
