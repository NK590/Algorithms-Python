"""교재의 참고 구현을 표준 라이브러리만 사용하는 단일 파일로 출력한다."""

import argparse
import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMPORT_BLOCK = re.compile(r"^# bundle: ([a-z0-9-]+)\n.*?^# end bundle$", re.MULTILINE | re.DOTALL)


def export_solution(slug: str) -> str:
    files = {p.parent.name: p for p in ROOT.glob("lv*/*/*/solution.py")}
    if slug not in files:
        raise ValueError(f"단원을 찾을 수 없습니다: {slug}")

    def include(match):
        name = match[1]
        source = files[name].read_text(encoding="utf-8")
        # 공유 모듈의 실행부는 제외하고 함수, 타입, 상수와 설명은 유지한다.
        main = next(
            n for n in ast.parse(source).body if isinstance(n, ast.FunctionDef) and n.name == "main"
        )
        lines = source.splitlines()[: main.lineno - 1]
        return f"# {name}\n" + "\n".join(lines).rstrip()

    code = IMPORT_BLOCK.sub(include, files[slug].read_text(encoding="utf-8"))
    if "run_path(" in code or "__file__" in code:
        raise ValueError("단일 파일로 만들지 못한 의존성이 있습니다")
    return code


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug", help="예: primitive-root")
    args = parser.parse_args()
    try:
        print(export_solution(args.slug), end="")
    except ValueError as exc:
        parser.error(str(exc))
