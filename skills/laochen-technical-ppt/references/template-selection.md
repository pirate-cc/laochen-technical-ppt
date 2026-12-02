# 开稿与模板选型

## Personal default template

新建或整体重做时，优先用本次指定模板、要求沿用的原稿风格或已认可的视觉方案。否则从个人《汇报模板》开稿。“简洁、突出数据”等要求可在模板内调整。明确要原创、换风格或比较候选时按本次要求处理。局部修改从现稿开始。

个人原件位于 `$CODEX_HOME/templates/laochen-technical-ppt/汇报模板.pptx`。未设置 `CODEX_HOME` 时使用当前用户主目录下的 `.codex`。在 Skill 根目录运行[开稿工具](../scripts/start_from_template.py)，第一条定位模板，第二条把完整副本写到任务目录。

```sh
python scripts/start_from_template.py
python scripts/start_from_template.py "output/项目汇报.pptx"
```

另给的 PPTX 可用 `--template "指定文件.pptx"`。POTX 通过目标应用新建演示稿。有配套的 `模板页索引.md` 时，可据此定位封面、图表或章节页。点名的原件找不到时先定位文件，尚未设置个人模板时可按下文选型。

从工作副本挑与正文相配的页。保留母版、背景、字体和标题位置，用本次报告人、日期、单位、章名与数据替换样例。母版、版式、页脚、导航高亮和隐藏页也可能带着旧内容。[内容页构图](layout-and-style.md#compose-for-the-first-look)

## Template and component sources

按需要找成套模板或单页组件，条目中有格式、适用题材和各自的许可要求。[模板与组件来源](source-catalog.md#template-and-component-sources)

## Inspect and select

1. 挑一张本稿最难排的内容页，例如有完整中文解释的多图对照页。用这张页看候选模板的正文宽度、图表尺度和公式空间，再看封面、章节页如何衔接。
2. 打开匹配的 PPTX、POTX 或服务原件，确认字体、中文换行、母版、数据与所需组件在目标应用中能编辑。结合条目的使用条件确定首选。已有确定的模板时直接用。
3. 明确要原创或没有合适模板时，从代表页确立字体、间距、颜色和标注方式，复用到整稿。[稿内样式参数](layout-and-style.md#establish-reusable-deck-parameters)

## Adapt and hand off

需要 D 参与时，交给制作方模板文件或原始链接、代表页位置、选它的理由、署名与适配点。成稿沿用选定的设计，版面由本次内容决定。已有动画按实际对象与讲解顺序调整，静态模板用于讲演时补原生动作。[协作与交接](collaboration.md#sequence-and-file-ownership) · [讲演动画](implementation-and-checks.md#progressive-explanation-and-animation)
