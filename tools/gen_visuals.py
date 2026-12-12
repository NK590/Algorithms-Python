"""단계 데이터로 GitHub용 SVG와 오프라인 실습 페이지의 목록을 생성한다."""

import json
import re
from html import escape
from math import hypot
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "docs" / "visuals"
HEIGHT = 258


def diagram(topic):
    steps = topic["steps"]
    rows = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 {HEIGHT * len(steps)}">',
        f"<title>{escape(topic['title'])}</title>",
        "<style>text{font:600 17px sans-serif;text-anchor:middle;fill:#163d50}</style>",
    ]
    for i, (labels, active, focus, caption, *override) in enumerate(steps):
        points = topic["points"]
        labels = labels.split()
        assert len(points) == len(labels)
        assert all(int(x, 16) < len(labels) for x in active)
        edges = (override or [topic["edges"]])[0].split()
        assert set(focus.split()) <= {e[:2] for e in edges}
        rows += [
            f'<g transform="translate(0 {i * HEIGHT})">',
            '<rect width="600" height="258" fill="#f3f7fa"/>',
            '<rect y="196" width="600" height="62" fill="#14344b"/>',
            f'<text x="32" y="33">0{i + 1}</text>',
            f'<text x="300" y="233" style="fill:white;font-size:15px">{escape(caption)}</text>',
        ]
        for edge in edges:
            a, _, weight = edge.partition(":")
            (x, y), (u, v) = [points[int(c)] for c in a]
            length = hypot(u - x, v - y)
            dx, dy = (u - x) / length, (v - y) / length
            hot = a in focus.split()
            color = "#ea692c" if hot else "#7991a3"
            xx, yy = u - 26 * dx, v - 26 * dy
            rows.append(
                f'<line x1="{x}" y1="{y}" x2="{xx:.2f}" y2="{yy:.2f}" stroke="{color}" stroke-width="{6 if hot else 3}"/>'
            )
            if topic.get("directed"):
                rows.append(
                    f'<path d="M{xx:.2f},{yy:.2f} l{-13 * dx + 7 * dy:.2f},{-13 * dy - 7 * dx:.2f} l{-14 * dy:.2f},{14 * dx:.2f} Z" fill="{color}"/>'
                )
            if weight:
                rows.append(
                    f'<text x="{(x + u) / 2 + 16 * dy}" y="{(y + v) / 2 - 16 * dx + 5}">{weight}</text>'
                )
        for j, ((x, y), label) in enumerate(zip(points, labels)):
            if label == "_":
                continue
            hot = format(j, "x") in active
            shape = (
                f'rect x="{x - 26}" y="{y - 24}" width="52" height="48" rx="8"'
                if topic.get("cells")
                else f'circle cx="{x}" cy="{y}" r="24"'
            )
            rows.append(
                f'<{shape} stroke="#067770" stroke-width="2" fill="{"#067770" if hot else "white"}"/>'
            )
            rows.append(
                f'<text x="{x}" y="{y + 6}" style="fill:{"white" if hot else "#14344b"}">{escape(label)}</text>'
            )
        rows.append("</g>")
    return "\n".join([*rows, "</svg>", ""])


def outputs():
    data = json.loads((BASE / "steps.json").read_text())
    md = [
        "# 알고리즘을 한 단계씩",
        "",
        "저장소를 내려받은 뒤 [index.html](index.html)을 브라우저에서 열면 화살표 키로 한 단계씩 이동할 수 있습니다. 같은 폴더의 SVG 파일을 함께 두세요. 아래 그림에서는 위에서 아래로 읽습니다. 초록색은 관찰할 정점이나 값, 주황색은 이번에 쓴 간선입니다.",
        "",
        "```mermaid",
        "flowchart LR",
        "    A[현재 상태] --> B[다음 상태 예측] --> C[강조한 차이 확인] --> D[불변식 설명]",
        "```",
        "",
    ]
    for item in data:
        slug = item["id"]
        path = next(ROOT.glob(f"lv*/*/{slug}")).relative_to(ROOT)
        yield BASE / (slug + ".svg"), diagram(item)
        md.extend(
            [
                "## " + item["title"],
                "",
                item["question"],
                "",
                f"![{item['title']}]({slug}.svg)",
                "",
                *[f"{i}. {step[3]}" for i, step in enumerate(item["steps"], 1)],
                "",
                f"[개념으로 이동](../../{path}/)",
                "",
            ]
        )
    yield BASE / "README.md", "\n".join(md)
    index = BASE / "index.html"
    items = [
        {**{k: obj[k] for k in ("id", "title", "question")}, "notes": [s[3] for s in obj["steps"]]}
        for obj in data
    ]
    content = json.dumps(items, ensure_ascii=False, indent=2)
    yield (
        index,
        re.sub(
            r"const topics = .*?; // end",
            lambda _: f"const topics = {content}; // end",
            index.read_text(),
            flags=re.DOTALL,
        ),
    )


if __name__ == "__main__":
    for path, content in outputs():
        path.write_text(content, encoding="utf-8")
