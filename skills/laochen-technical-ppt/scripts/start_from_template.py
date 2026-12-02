"""Locate a personal PowerPoint template, or copy it to a fresh .pptx file."""

import argparse
import os
from pathlib import Path
import shutil
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, help="New working .pptx")
    parser.add_argument("--template", type=Path, help="A .pptx selected for this task")
    args = parser.parse_args()

    codex_dir = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    default = codex_dir / "templates" / "laochen-technical-ppt" / "汇报模板.pptx"
    source = (args.template or default).expanduser().resolve()
    if not source.is_file():
        print(f"未找到模板文件 {source}", file=sys.stderr)
        return 1
    if source.suffix.lower() != ".pptx":
        parser.error("此工具复制 .pptx 文件。其他格式请在目标应用中创建演示文稿。")
    if args.output is None:
        print(source)
        return 0

    output = args.output.expanduser().absolute()
    if output.suffix.lower() != ".pptx":
        parser.error("工作副本使用 .pptx 扩展名")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        with source.open("rb") as reader:
            writer = output.open("xb")
            try:
                with writer:
                    shutil.copyfileobj(reader, writer)
            except BaseException:
                output.unlink(missing_ok=True)
                raise
    except FileExistsError:
        print(f"已存在文件 {output}，请选择新的工作副本路径。", file=sys.stderr)
        return 1
    except OSError as error:
        print(str(error), file=sys.stderr)
        return 1
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
