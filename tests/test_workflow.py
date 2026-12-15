"""Offline checks. RUN_TEMPLATE_BUILDS=1 also compiles the 34 working copies."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
WRITE = SKILLS / "5writing"
TEMPLATES = WRITE / "templates"
GATE = SKILLS / "6verity/scripts/writing_check.sh"
sys.path.insert(0, str(WRITE / "scripts"))
from prepare_paper import prepare, FIXES


def check(entry, *args):
    proc = subprocess.run(["bash", GATE, "--paper-dir", entry.parent, "--main", entry, *args],
                          text=True, capture_output=True, timeout=15)
    if proc.stderr or proc.returncode not in (0, 1):
        raise AssertionError(proc.stderr + proc.stdout)
    return proc.returncode, proc.stdout


class Workflow(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "模拟项目 01"
        self.root.mkdir()
        self.paper = self.root / "paper"

    def test_copy_safety(self):
        entry = prepare("zh/cumcm-latex", self.paper)
        entry.write_text("existing")
        for key in ("zh/cumcm-latex", "zh/missing", "../en/mcm"):
            with self.assertRaises(ValueError):
                prepare(key, self.paper)
        self.assertEqual(entry.read_text(), "existing")

    def test_bundled_templates(self):
        entries = sorted(TEMPLATES.glob("*/*/main.*"))
        self.assertEqual(len(entries), 34)
        for src in entries:
            key = src.parent.relative_to(TEMPLATES).as_posix()
            with self.subTest(template=key):
                dest = self.root / key
                entry = prepare(key, dest)
                for original in src.parent.rglob("*"):
                    if original.is_file():
                        expected = original.read_bytes()
                        if key in FIXES and original == src:
                            old, new = FIXES[key]
                            expected = expected.replace(old.encode(), new.encode())
                        self.assertEqual((dest / original.relative_to(src.parent)).read_bytes(), expected)
                rc, log = check(entry, "--template-main", src)
                errors = [line for line in log.splitlines() if line.startswith("FAIL:")]
                self.assertEqual(rc, 1, "raw examples must never pass submission checks")
                self.assertTrue(any("placeholder" in x for x in errors), errors)
                self.assertFalse([x for x in errors if not any(t in x for t in
                    ("placeholder", "sample identity", "unchanged sample", "empty appendix", "writing text gate failed"))], errors)
                if os.getenv("RUN_TEMPLATE_BUILDS") == "1":
                    latex = src.suffix == ".tex"
                    cmd = (["xelatex", "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error", entry.name]
                           if latex else ["typst", "compile", "--root", str(self.root), entry.name])
                    for _ in range(2 if latex else 1):
                        p = subprocess.run(cmd, cwd=dest, stdout=subprocess.PIPE,
                                           stderr=subprocess.STDOUT, timeout=60)
                        self.assertEqual(p.returncode, 0, p.stdout[-600:])
                    self.assertTrue((dest / "main.pdf").read_bytes().startswith(b"%PDF-"))

    def test_dynamic_problem_count_and_order(self):
        self.paper.mkdir()
        entry = self.paper / "main.tex"
        ref = self.root / "template.tex"
        def structure(n, tail=("sensitivity", "evaluation")):
            names = ["analysis", *[f"problem{i+1}" for i in range(n)], *tail]
            return "\n".join(r"\input{sections/" + f"{i}_{name}" + "}" for i,name in enumerate(names,1))
        ref.write_text(structure(3))
        sections = self.paper / "sections"
        sections.mkdir()
        for n in [2, 4]:
            for f in sections.glob("*.tex"):
                f.unlink()
            entry.write_text(structure(n))
            for i, line in enumerate(entry.read_text().splitlines()):
                (self.paper / (line[7:-1]+".tex")).write_text(r"\section{Chapter "+str(i)+"}")
            args = ["--template-main", ref, "--problem-count", str(n)]
            rc, log = check(entry, *args)
            self.assertEqual(rc, 0, log)
            self.assertIn("problem sequence", check(entry, "--problem-count", str(n+1))[1])
            entry.write_text(structure(n, ("evaluation", "sensitivity")))
            self.assertIn("fixed template", check(entry, *args)[1])
            entry.write_text(structure(n, ("evaluation",)))
            self.assertIn("fixed template", check(entry, *args)[1])

    def test_paths_and_placeholders(self):
        for suffix in ("tex", "typ"):
            paper = self.root / suffix
            (paper / "sections").mkdir(parents=True)
            (self.root / "figures").mkdir(exist_ok=True)
            image = self.root / "figures/plot.pdf"
            image.touch()
            main = paper / ("main." + suffix)
            section = paper / ("sections/1_result." + suffix)
            if suffix == "tex":
                main.write_text("% TODO\n"+r"\input{sections/1_result}")
                section.write_text(r"\section{结果}\includegraphics{../figures/plot.pdf}")
            else:
                main.write_text('// TODO\n#include "sections/1_result.typ"')
                section.write_text('= 结果\n#image("../../figures/plot.pdf")')
            rc, log = check(main)
            self.assertEqual(rc, 0, log)
            image.unlink()
            self.assertIn("referenced image", check(main)[1])
            image.touch()
            section.write_text(section.read_text()+"\n中文摘要内容")
            self.assertIn("placeholder", check(main)[1])
            section.unlink()
            self.assertIn("does not exist", check(main)[1])

    def test_blank_identity_is_allowed(self):
        self.paper.mkdir()
        for ext, body, sample in (
            ("tex", r"\newcommand{\TeamNumber}{}\section{结果}姓名：\underline{\hspace{2cm}}", "{0000}"),
            ("typ", '#let team-number = ""\n= 结果\n姓名：', '"0000"'),
        ):
            entry = self.paper / ("main." + ext)
            entry.write_text(body)
            self.assertEqual(check(entry)[0], 0)
            entry.write_text(body.replace('{}' if ext == 'tex' else '""',sample))
            self.assertIn('sample identity', check(entry)[1])
            entry.write_text(body + "\n待补充")
            self.assertIn('placeholder',check(entry)[1])

    def test_layout(self):
        self.paper.mkdir()
        for ext, code in (("tex", r"\documentclass{article}\usepackage[margin=25mm]{geometry}\section{分析}"),
                          ("typ", '#set page(margin: 25mm)\n= 分析')):
            ref = self.root / ("ref." + ext)
            main = self.paper / ("main." + ext)
            ref.write_text(code)
            main.write_text(code)
            self.assertEqual(check(main, "--template-main", ref)[0], 0)
            main.write_text(code.replace("25mm", "12mm"))
            self.assertIn("template layout", check(main, "--template-main", ref)[1])

    def test_inline_typst(self):
        self.paper.mkdir()
        main = self.paper / "main.typ"
        ref = self.root / "original.typ"
        ref.write_text("= 问题分析\n= 模型假设\n")
        main.write_text(ref.read_text())
        self.assertEqual(check(main, "--template-main", ref)[0], 0)
        main.write_text("= 模型假设\n")
        self.assertIn("inline template heading order",check(main,"--template-main",ref)[1])


if __name__ == "__main__":
    unittest.main()
