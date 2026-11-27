"""프로필 DP로 H×W 직사각형의 도미노 타일링 수를 센다. CLI는 백준 1648 형식이다."""
import sys


def count_tilings(height: int, width: int, modulus: int = 9901) -> int:
    """2×1 도미노로 빈틈없이 채우는 방법의 수를 modulus로 나눈다."""
    if min(height, width) < 0 or modulus <= 0:
        raise ValueError("격자 크기는 음이 아니고 나머지 기준은 양수여야 합니다.")
    if (height * width) % 2:
        return 0
    if height < width:
        height, width = width, height
    if width == 0:
        return 1 % modulus

    ways = {0: 1}
    below_after_shift = 1 << (width - 1)
    for row in range(height):
        for col in range(width):
            following = {}
            for mask, count in ways.items():
                shifted = mask >> 1
                if mask & 1:
                    following[shifted] = (following.get(shifted, 0) + count) % modulus
                    continue
                if col + 1 < width and not mask & 2:
                    horizontal = shifted | 1
                    following[horizontal] = (following.get(horizontal, 0) + count) % modulus
                if row + 1 < height:
                    vertical = shifted | below_after_shift
                    following[vertical] = (following.get(vertical, 0) + count) % modulus
            ways = following
    return ways.get(0, 0)


def main() -> None:
    height, width = map(int, sys.stdin.readline().split())
    print(count_tilings(height, width))


if __name__ == "__main__":
    main()
