"""문서의 Python 예제와 종합 평가에 쓰는 백준 문제를 검증한다."""
import ast
from pathlib import Path
import re
import subprocess
import sys

import pytest

from tools.gen_index import BOJ_PROBLEM_RE, LINK_RE

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE_RE = re.compile(r"<!-- RUNNABLE -->\s*```python\n(.*?)\n```", flags=re.S)
PYTHON_BLOCK_RE = re.compile(r"^```python[^\n]*\n(.*?)^```", flags=re.M | re.S)


def documentation_paths():
    return [ROOT / "README.md", *sorted(p for p in (ROOT / "docs").rglob("*.md") if "TEMPLATE" not in p.parts),
            *sorted(ROOT.glob("lv*/*/*/README.md"))]


def test_blind_review_problems_are_separate_from_practice():
    def problem_ids(text):
        links = LINK_RE.findall(text)
        return {match[1] for link in links if (match := BOJ_PROBLEM_RE.fullmatch(link))}

    final = problem_ids((ROOT / "docs" / "contest-review.md").read_text(encoding="utf-8"))
    assert final, "기출 종합 평가에 백준 문제 링크가 필요합니다"
    review = (ROOT / "docs" / "reference-guide.md").read_text(encoding="utf-8")
    assert not final & problem_ids(review), "기출 종합 평가와 레벨 복습에 같은 문제가 있습니다"

    held_out = final.copy()
    for section in re.split(r"^### Lv\d+[^\n]*$", review, flags=re.M)[1:]:
        second = re.search(r"^\*\*2번\*\* (.+)$", section, flags=re.M)
        assert second and problem_ids(second[1]), "각 레벨의 두 번째 복습 문제를 확인하세요"
        held_out.update(problem_ids(second[1]))
    for path in [*ROOT.glob("lv*/*/*/problems.md"), *ROOT.glob("docs/worked/*.md"), *ROOT.glob("docs/paths/*.md")]:
        overlap = held_out & problem_ids(path.read_text(encoding="utf-8"))
        assert not overlap, f"{path.relative_to(ROOT)}: 종합 평가에서 처음 풀어야 할 문제 {sorted(overlap)}"


def examples():
    for path in documentation_paths():
        text = path.read_text(encoding="utf-8")
        matches = EXAMPLE_RE.findall(text)
        assert len(matches) == text.count("<!-- RUNNABLE -->"), f"잘못된 실행 예제 마커: {path}"
        for index, code in enumerate(matches, 1):
            yield pytest.param(code, id=f"{path.relative_to(ROOT)}:{index}")


def python_blocks():
    for path in documentation_paths():
        for index, code in enumerate(PYTHON_BLOCK_RE.findall(path.read_text(encoding="utf-8")), 1):
            yield pytest.param(code, id=f"{path.relative_to(ROOT)}:{index}")


@pytest.mark.parametrize("code", list(python_blocks()))
def test_python_documentation_blocks_have_valid_syntax(code):
    ast.parse(code)


@pytest.mark.parametrize("code", list(examples()))
def test_documented_example_runs_with_its_assertions(code):
    assert re.search(r"^\s*assert\s", code, flags=re.M), "실행 예제에는 기대 결과 검사가 필요합니다"
    completed = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True,
                               text=True, timeout=30)
    assert completed.returncode == 0, completed.stdout + completed.stderr


def test_every_completed_chapter_has_a_runnable_example():
    missing = []
    for path in ROOT.glob("lv*/*/*/README.md"):
        text = path.read_text(encoding="utf-8")
        if re.search(r"^status: done$", text, re.M) and not EXAMPLE_RE.search(text):
            missing.append(str(path.relative_to(ROOT)))
    assert not missing, f"실행 예제가 없는 단원 {sorted(missing)}"


def test_mock_contests_have_separate_problems_and_hidden_solutions():
    text = (ROOT / "docs/mock-contests.md").read_text(encoding="utf-8")
    tasks, review = text.split("## 종료 후 힌트와 해설")
    sections = re.split(r"^## 제\d+회$", tasks, flags=re.M)[1:]
    assert len(sections) == 5
    seen = set()
    for i, section in enumerate(sections, 1):
        rows = re.findall(r"^\| ([A-E]) \| \[(\d+) [^\]]+\]\(([^)]+)\) \|$", section, re.M)
        assert [letter for letter, _, _ in rows] == list("ABCDE")
        for letter, number, link in rows:
            assert link == f"https://acmicpc.net/problem/{number}"
            assert number not in seen, f"모의 대회 중복 번호 {number}"
            seen.add(number)
            for kind in ("힌트", "해설"):
                marker = f"<details>\n<summary>{i}{letter} · {number} · {kind}</summary>"
                assert review.count(marker) == 1, marker
                body, closing, _ = review.split(marker)[1].partition("</details>")
                assert closing and "<details>" not in body and body.strip()

    earlier = [ROOT / "docs/reference-guide.md", ROOT / "docs/contest-review.md",
               *ROOT.glob("docs/worked/*.md"), *ROOT.glob("docs/paths/*.md"), *ROOT.glob("lv*/*/*/problems.md")]
    for path in earlier:
        ids = set(re.findall(r"acmicpc\.net/problem/(\d+)", path.read_text(encoding="utf-8")))
        assert not seen & ids, f"{path.relative_to(ROOT)}: 모의 대회 문제 {sorted(seen & ids)}"


def test_problem_guide_links_to_all_chapters():
    guide = ROOT / "docs/problem-to-algorithm.md"
    links = { (guide.parent / link).resolve() for link in LINK_RE.findall(guide.read_text(encoding="utf-8"))
              if link.startswith("../lv") }
    missing = [p.parent.name for p in ROOT.glob("lv*/*/*/README.md") if p.parent not in links]
    assert not missing, f"문제 신호 가이드에서 빠진 단원 {missing}"


def test_worked_problems_are_runnable_and_listed():
    folder = ROOT / "docs" / "worked"
    index = (folder / "README.md").read_text()
    pages = set(folder.glob("[0-9]*.md"))
    assert len(pages) >= 50
    assert pages == {folder / link for link in LINK_RE.findall(index)}
    for page in pages:
        body = page.read_text()
        assert f"https://acmicpc.net/problem/{page.stem})" in body
        assert EXAMPLE_RE.search(body)
        assert re.findall(r"^## (\d+)\.", body, re.M) == list(map(str, range(1, 11)))


@pytest.mark.parametrize("name,weeks", [
    ("intro", 4), ("coding", 8), ("gold", 12), ("platinum", 20),
    ("koi", 24), ("icpc", 32), ("diamond", 40),
])
def test_weekly_paths(name, weeks):
    path = ROOT / "docs" / "paths" / f"{name}.md"
    body = path.read_text()
    sequence = re.findall(r"\*\*(\d+)주차\*\*", body)
    assert list(map(int, sequence)) == list(range(1, weeks+1))
    assert body.count("**통과 기준**") == weeks // 4
    assert body.count("복습 ·") == weeks
    ids = set()
    for line in body.splitlines():
        if "https://acmicpc.net/problem/" in line:
            chapter, target = LINK_RE.findall(line)
            assert target in (path.parent / chapter / "problems.md").read_text()
            assert target not in ids
            ids.add(target)
    assert len(ids) == 2*weeks


def test_math_appendix_numbering():
    folder = ROOT / "docs" / "mathematics"
    text = (folder / "README.md").read_text()
    numbers = re.findall(r"^\| \[(\d+)\.", text, re.M)
    assert list(map(int, numbers)) == list(range(1, 11))
    assert {folder / link for link in LINK_RE.findall(text)} == set(folder.glob("*.md")) - {folder / "README.md"}


def test_boj_practice_labels_are_consistent():
    names = {}
    count = 0
    for page in ROOT.glob("lv*/*/*/problems.md"):
        for no, title in re.findall(r"\[(?:백준|BOJ) (\d+) (.*?)\]\(", page.read_text()):
            assert names.setdefault(no, title) == title, (page, no, names[no], title)
            count += 1
    assert len(names) >= 800 and count >= 1000
