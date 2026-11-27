"""회문 트리(Eertree). 백준 10066 형식으로 회문 길이 × 등장 횟수의 최댓값을 출력한다."""
from array import array
import sys


class PalindromicTree:
    def __init__(self, text: str = ""):
        # 0번은 홀수 길이의 출발점(-1), 1번은 빈 회문(0)이다.
        self.length = array("i", [-1, 0])
        self.suffix_link = array("i", [0, 0])
        self._first_end = array("i", [-1, -1])
        self._longest_hits = array("i", [0, 0])
        self._next: dict[tuple[int, str], int] = {}
        self._text: list[str] = []
        self.last = 1
        for char in text:
            self.append(char)

    def _extendable(self, node: int, pos: int, char: str) -> int:
        while True:
            left = pos - self.length[node] - 1
            if left >= 0 and self._text[left] == char:
                return node
            node = self.suffix_link[node]

    def append(self, char: str) -> int:
        """문자 하나를 붙인 뒤 가장 긴 회문 접미사의 노드 번호를 반환한다."""
        if len(char) != 1:
            raise ValueError("한 번에 문자 하나를 넣으세요")
        pos = len(self._text)
        self._text.append(char)
        parent = self._extendable(self.last, pos, char)
        edge = (parent, char)
        node = self._next.get(edge)
        if node is None:
            node = len(self.length)
            size = self.length[parent] + 2
            link = 1
            if size > 1:
                shorter = self._extendable(self.suffix_link[parent], pos, char)
                link = self._next[shorter, char]
            self._next[edge] = node
            self.length.append(size)
            self.suffix_link.append(link)
            self._first_end.append(pos)
            self._longest_hits.append(0)
        self.last = node
        self._longest_hits[node] += 1
        return node

    def nodes(self) -> range:
        """실제 회문 노드들. 생성 역순으로 돌면 모든 접미 링크가 나중에 방문된다."""
        return range(2, len(self.length))

    def first_span(self, node: int) -> tuple[int, int]:
        """실제 회문 노드가 처음 등장한 반열린 구간을 반환한다."""
        if not 2 <= node < len(self.length):
            raise ValueError("실제 회문 노드 번호가 필요합니다")
        end = self._first_end[node] + 1
        return end - self.length[node], end

    def occurrence_counts(self) -> array:
        """노드별 전체 등장 횟수의 새 배열을 만든다. 두 가상 루트의 값은 0이다."""
        counts = self._longest_hits[:]
        for node in reversed(self.nodes()):
            counts[self.suffix_link[node]] += counts[node]
        counts[0] = counts[1] = 0
        return counts

    def max_length_times_occurrences(self) -> int:
        counts = self.occurrence_counts()
        return max((self.length[node] * counts[node] for node in self.nodes()), default=0)


def main() -> None:
    text = sys.stdin.readline().rstrip("\r\n")
    print(PalindromicTree(text).max_length_times_occurrences())


if __name__ == "__main__":
    main()
