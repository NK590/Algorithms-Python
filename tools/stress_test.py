"""작은 무작위 입력에서 정답 코드와 풀이를 비교하고 최초 반례를 저장한다."""

import argparse
import json
import random
import runpy
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from tempfile import mkdtemp
from time import perf_counter


@dataclass
class Result:
    status: str
    output: str
    error: str
    seconds: float


# 메모리 제한은 풀이 프로세스에만 적용한다. 출력은 원래의 표준 출력으로 전달한다.
LIMITED = """
import resource, runpy, sys
cap = int(sys.argv[1]) * 1024**2
resource.setrlimit(resource.RLIMIT_AS, (cap, cap))
sys.argv = sys.argv[2:]
runpy.run_path(sys.argv[0], run_name="__main__")
"""


def execute(script, data, timeout, interpreter=sys.executable, memory_mb=None):
    args = [interpreter]
    if memory_mb:
        args += ["-c", LIMITED, str(memory_mb)]
    args.append(str(script))
    start = perf_counter()
    try:
        proc = subprocess.run(
            args,
            input=data,
            capture_output=True,
            timeout=timeout,
            check=False,
            encoding="utf-8",
            errors="replace",
        )
    except subprocess.TimeoutExpired:
        return Result("TLE", "", "timeout", perf_counter() - start)
    status = "OK"
    if proc.returncode:
        status = "MLE?" if "MemoryError" in proc.stderr else "RE"
    return Result(status, proc.stdout, proc.stderr, perf_counter() - start)


def compare(args, data):
    ref = execute(args.oracle, data, args.oracle_timeout)
    if ref.status != "OK":
        raise ValueError(f"정답 코드 실패 {ref.status}\n{ref.error}\n입력\n{data}")
    got = execute(args.candidate, data, args.timeout, args.python, args.memory_mb)
    if got.status == "OK" and ref.output.split() != got.output.split():
        got.status = "WA"
    return ref, got


def minimize(args, shrink, data, ref, got):
    """유효한 후보 중 더 짧거나 사전순으로 앞서며 같은 실패를 보이는 것만 채택."""
    tried = 0
    while tried < args.shrink:
        for shorter in shrink(data):
            tried += 1
            if (len(shorter), shorter) < (len(data), data):
                try:
                    expected, actual = compare(args, shorter)
                except ValueError:  # 잘못 줄인 입력을 반례로 저장하지 않는다.
                    pass
                else:
                    if actual.status == got.status:
                        data, ref, got = shorter, expected, actual
                        break
            if tried >= args.shrink:
                return data, ref, got
        else:
            break
    return data, ref, got


def stress(args):
    module = runpy.run_path(str(args.generator))
    generate = module.get("generate")
    if not callable(generate):
        raise TypeError("생성기에 generate(rng)가 필요합니다")
    rng = random.Random(args.seed)
    peak = 0.0
    for iteration in range(1, args.cases + 1):
        data = generate(rng)
        if not isinstance(data, str):
            raise TypeError("generate(rng)는 표준 입력 문자열을 반환해야 합니다")
        ref, got = compare(args, data)
        peak = max(peak, got.seconds)
        if got.status == "OK":
            continue
        original = data
        if callable(module.get("shrink")):
            data, ref, got = minimize(args, module["shrink"], data, ref, got)
        args.out.mkdir(parents=True, exist_ok=True)
        dest = Path(mkdtemp(prefix=f"{args.seed}-{iteration}-", dir=args.out))
        metadata = {**vars(args), "case": iteration, "status": got.status, "seconds": got.seconds}
        files = {
            "original.in": original,
            "case.in": data,
            "expected.txt": ref.output,
            "actual.txt": got.output,
            "stderr.txt": got.error,
            "run.json": json.dumps(metadata, default=str, ensure_ascii=False, indent=2),
        }
        for name, content in files.items():
            (dest / name).write_text(content, encoding="utf-8")
        print(f"{got.status} seed={args.seed} case={iteration} → {dest}")
        return 1
    print(f"OK {args.cases} cases, seed={args.seed}, 최대 실행 시간 {peak:.4f}s")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("generator", "oracle", "candidate"):
        p.add_argument(key, type=Path)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--cases", type=int, default=100)
    p.add_argument("--timeout", type=float, default=2)
    p.add_argument("--oracle-timeout", type=float, default=5)
    p.add_argument("--memory-mb", type=int, help="Linux 가상 주소 공간 상한(MiB)")
    p.add_argument("--python", default=sys.executable, help="풀이용 Python 실행 파일")
    p.add_argument("--shrink", type=int, default=60, help="생성기의 shrink 후보 검사 상한")
    p.add_argument("--out", type=Path, default=Path("stress-failures"))
    args = p.parse_args(argv)
    if min(args.cases, args.timeout, args.oracle_timeout) <= 0 or args.shrink < 0:
        p.error("반복 수와 제한 시간은 양수, 축소 횟수는 0 이상이어야 합니다")
    if args.memory_mb is not None and (args.memory_mb <= 0 or not sys.platform.startswith("linux")):
        p.error("메모리 제한에는 Linux와 양수 MiB가 필요합니다")
    for script in (args.generator, args.oracle, args.candidate):
        if not script.is_file():
            p.error(f"파일이 없습니다 {script}")
    try:
        return stress(args)
    except (OSError, ValueError, TypeError) as error:
        p.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
