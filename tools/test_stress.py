import json
import sys
from pathlib import Path

import pytest

from tools.stress_test import main

EX = Path(__file__).parent / "stress_example"
ARGS = [str(EX / "generator.py"), str(EX / "oracle.py")]


def test_stress_ok(tmp_path):
    candidate = next(EX.parents[1].glob("lv*/*/lis/solution.py"))
    assert main([*ARGS, str(candidate), "--cases", "4", "--out", str(tmp_path)]) == 0
    assert not list(tmp_path.iterdir())


def test_save_shrink_and_reproduce(tmp_path):
    for _ in range(2):
        assert main([*ARGS, str(EX / "wrong.py"), "--out", str(tmp_path)]) == 1
    a, b = tmp_path.iterdir()
    assert (a / "original.in").read_text() == (b / "original.in").read_text()
    assert len((a / "case.in").read_text()) < len((a / "original.in").read_text())
    assert (a / "expected.txt").read_text() != (a / "actual.txt").read_text()
    assert json.loads((a / "run.json").read_text())["status"] == "WA"


@pytest.mark.parametrize(
    "code, verdict",
    [
        ("raise RuntimeError('example')", "RE"),
        ("import time\ntime.sleep(10)", "TLE"),
        ("raise MemoryError()", "MLE?"),
    ],
)
def test_failures(tmp_path, code, verdict):
    script = tmp_path / "solution.py"
    script.write_text(code)
    assert (
        main([*ARGS, str(script), "--out", str(tmp_path), "--shrink", "0", "--timeout", "0.4"]) == 1
    )
    meta = next(tmp_path.glob("*/run.json"))
    assert json.loads(meta.read_text())["status"] == verdict


def test_oracle_error_is_not_wa(tmp_path):
    script = tmp_path / "broken.py"
    script.write_text("raise ValueError()")
    with pytest.raises(SystemExit) as error:
        main([ARGS[0], str(script), str(EX / "wrong.py"), "--out", str(tmp_path)])
    assert error.value.code == 2
    assert not list(tmp_path.glob("*/run.json"))


@pytest.mark.skipif(sys.platform != "linux", reason="Linux 가상 주소 공간 제한")
def test_memory_cap(tmp_path):
    script = tmp_path / "large.py"
    script.write_text("a = bytearray(200_000_000)")
    assert (
        main([*ARGS, str(script), "--memory-mb", "96", "--out", str(tmp_path), "--shrink", "0"])
        == 1
    )
    assert json.loads(next(tmp_path.glob("*/run.json")).read_text())["status"] == "MLE?"
