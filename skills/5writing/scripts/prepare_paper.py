"""Create a new project copy of a bundled template without editing the source."""
import argparse
from pathlib import Path
import shutil

TEMPLATES = Path(__file__).resolve().parents[1] / 'templates'

# These exact typos prevent the distributed examples from compiling on XeTeX.
# Fail closed if the relevant lines no longer match the known source.
TOC = (r'\leaders\hbox{$\cdot$}\hfill\ #' + '\n  #3',
       r'\leaders\hbox{$\cdot$}\hfill\ %' + '\n  #3')
FIXES = {
    'en/apmcm-latex': TOC,
    'en/default-latex': TOC,
    'en/mcm-latex': TOC,
    'zh/changsanjiao-latex': (r'\quad参赛赛道', r'\quad{}参赛赛道'),
}


def prepare(key, dest):
    source = TEMPLATES / key
    main = 'main.tex' if key.endswith('-latex') else 'main.typ'
    if key not in {p.relative_to(TEMPLATES).as_posix() for p in TEMPLATES.glob('*/*')
                   if (p / main).is_file()}:
        raise ValueError('模板键不存在，请核对语言、竞赛和引擎。')
    if dest.exists() or dest.is_symlink() or TEMPLATES in dest.resolve().parents:
        raise ValueError('目标目录已存在或指向模板库，请沿用已有工程或指定新的空路径。')
    updated = None
    if key in FIXES:
        old, new = FIXES[key]
        text = (source / main).read_text(encoding='utf-8')
        if text.count(old) == 1:
            updated = text.replace(old, new)
        elif text.count(new) != 1:
            raise ValueError('模板版本有变化，请先检查语法补丁。')
    shutil.copytree(source, dest)
    if updated is not None:
        (dest / main).write_text(updated, encoding='utf-8')
        print(f'{key} 仅在副本修复语法 {old!r} → {new!r}')
    return dest / main


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('key', help='zh/cumcm-latex 或 en/mcm 等')
    parser.add_argument('dest', type=Path, help='尚不存在的项目论文目录')
    args = parser.parse_args()
    try:
        print(prepare(args.key, args.dest))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
