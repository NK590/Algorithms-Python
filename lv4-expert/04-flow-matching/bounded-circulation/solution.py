"""간선 하한·상한과 정점별 순공급을 만족하는 정수 유량을 복원한다. CLI는 백준 20135 형식이다."""
import sys

# bundle: dinic
from pathlib import Path
from runpy import run_path

# 교재에서는 Lv3의 잔여 그래프와 간선별 유량 복원 구현을 함께 사용한다.
_dinic_path = Path(__file__).resolve().parents[3] / "lv3-advanced/03-graph-advanced/dinic/solution.py"
Dinic = run_path(str(_dinic_path))["Dinic"]
# end bundle


def feasible_flow(supply: list[int], edges: list[tuple[int, int, int, int]]) -> list[int] | None:
    """outflow - inflow = supply[v]. 입력 순서로 한 가지 해를 반환하며, 불가능하면 None."""
    n = len(supply)
    source, sink = n, n + 1
    graph = Dinic(n + 2)
    remaining = supply.copy()
    edge_ids = []
    for u, v, lower, upper in edges:
        if not (0 <= u < n and 0 <= v < n and 0 <= lower <= upper):
            raise ValueError("간선의 정점과 정수 유량 한도를 확인하세요.")
        remaining[u] -= lower
        remaining[v] += lower
        edge_ids.append(graph.add_edge(u, v, upper - lower))

    if sum(remaining) != 0:
        return None
    required = 0
    for v, need_to_send in enumerate(remaining):
        if need_to_send > 0:
            graph.add_edge(source, v, need_to_send)
            required += need_to_send
        elif need_to_send < 0:
            graph.add_edge(v, sink, -need_to_send)
    if graph.max_flow(source, sink) != required:
        return None
    return [edge[2] + graph.flow_on(edge_id) for edge, edge_id in zip(edges, edge_ids)]


def main() -> None:
    read = sys.stdin.readline
    _, m = map(int, read().split())
    supply = list(map(int, read().split()))
    edges = []
    for _ in range(m):
        u, v, lower, upper = map(int, read().split())
        edges.append((u - 1, v - 1, lower, upper))
    result = feasible_flow(supply, edges)
    if result is None:
        print(-1)
    else:
        print(1)
        for value in result:
            print(value)


if __name__ == "__main__":
    main()
