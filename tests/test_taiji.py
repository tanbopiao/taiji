#!/usr/bin/env python3
"""taiji 回归用例：与 selftest 同源，供 CI/手工复跑。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import taiji  # noqa: E402


def test_all():
    assert taiji.Taiji(b"k").evolve(16) == taiji.Taiji(b"k").evolve(16)
    assert taiji.Taiji.balance_ok(taiji.Taiji(b"b").evolve(256))
    t = taiji.Taiji(b"l")
    t.evolve(8)
    t.evolve(8)
    ok, _ = t.verify()
    assert ok
    t.ledger[0]["seq"][0] ^= 1
    ok, _ = t.verify()
    assert not ok


if __name__ == "__main__":
    test_all()
    print("tests/test_taiji.py: ALL PASS")
