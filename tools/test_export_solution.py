"""모듈 함수와 별개로, 내보낸 파일을 빈 디렉터리에서 실행한다."""

import subprocess
import sys

import pytest

from tools.export_solution import ROOT, export_solution

CASES = {
    "bitset-dp": ("2\n1 4\n3\n2 3 5", "N Y Y"),
    "offline-sorting-queries": ("4\n5 2 5 1\n3\n2 4 1\n1 3 5\n1 4 2", "2\n0\n2"),
    "vertex-biconnected-components": ("4 4\n0 1\n1 2\n2 0\n1 3", "2\n3\n2 1 0"),
    "block-cut-tree": ("4 4 2\n0 1\n1 2\n2 0\n1 3\n0 3 2\n0 3 1", "1\n0"),
    "discrete-logarithm": ("13 2 6\n7 2 3\n17 1 1", "5\nno solution\n0"),
    "primitive-root": ("7", "3"),
    "minimum-rotation": ("baba", "1"),
    "segment-tree-2d": ("2 3\n1 2\n3 4\n1 1 1 2 2\n0 2 2 -1\n1 1 2 2 2", "10\n1"),
    "kd-tree": ("1\n3\n0 0\n2 2\n7 1", "8\n8\n26"),
    "euler-tour-tree": ("3 5\nlink 0 1\nlink 1 2\nask 0 2\ncut 1 0\nask 0 2", "1\n0"),
    "weighted-blossom": ("4 3\n0 1 3\n1 2 8\n2 3 3", "8"),
    "delaunay-triangulation": ("3\n0 0\n3 0\n0 3", "1\n0 1 2"),
    "bounded-circulation": ("2 1\n2 -2\n1 2 1 3", "1\n2"),
}


def test_all_chapters_export():
    for path in ROOT.glob("lv*/*/*/solution.py"):
        compile(export_solution(path.parent.name), str(path), "exec")
    with pytest.raises(ValueError):
        export_solution("../tools")


@pytest.mark.parametrize("slug", CASES)
def test_standalone_cli(slug, tmp_path):
    stdin, expected = CASES[slug]
    script = tmp_path / "main.py"
    script.write_text(export_solution(slug), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-I", str(script)],
        cwd=tmp_path,
        input=stdin + "\n",
        text=True,
        capture_output=True,
        timeout=10,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == expected
