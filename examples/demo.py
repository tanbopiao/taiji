#!/usr/bin/env python3
"""端到端演示：两仪生成 → 四象映射 → 台账校验 → 篡改发现。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from taiji import Taiji, SYMBOL  # noqa: E402

t = Taiji(b"demo")
seq = t.evolve(16)
print("两仪序列：" + " ".join(SYMBOL[x] for x in seq))
print("四象映射：" + " → ".join(t.four_symbols(seq)))
print("公平交替不变量：", "满足" if Taiji.balance_ok(seq) else "不满足")
ok, msg = t.verify()
print("台账校验：", msg)
t.ledger[0]["seq"][0] ^= 1
ok, msg = t.verify()
print("篡改实验：", msg)
