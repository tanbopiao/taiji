#!/usr/bin/env python3
"""taiji · 太极 —— 太玄数理谱第四批 · 阴阳两仪数理组件

太极·阴阳之极（是生两仪）。本模块把「太极生两仪、两仪生四象」做成
可运行、可验证、可审计的纯标准库数理组件：

  - 两仪序列器：太极守衡算法——平衡处用种子熵定阴阳（变易），
    失衡即强制补位（守衡），构造性保证任意前缀 |阳-阴| ≤ 1；
  - 四象映射：相邻两仪成卦，得太阳/少阴/少阳/太阴四象；
  - 演化台账：每次演化入哈希链 append-only 台账，篡改可发现。

诚实边界：本组件是数理谱组件，只做确定性序列生成与自检，
不做任何预测；「永恒自治」如实表述为可持续、可暂停。
"""
from __future__ import annotations
import argparse
import hashlib
import json
import sys
from pathlib import Path

YANG, YIN = 1, 0
SYMBOL = {YANG: "阳", YIN: "阴"}
SIXIANG = {(YANG, YANG): "太阳", (YANG, YIN): "少阴",
           (YIN, YANG): "少阳", (YIN, YIN): "太阴"}


class Taiji:
    """太极两仪演化器：确定性、可复算、带哈希链台账。"""

    def __init__(self, seed: bytes = b"taiji"):
        self.seed = bytes(seed)
        self._state = hashlib.sha256(self.seed).digest()
        self.ledger: list[dict] = []
        self._prev = "0" * 64

    def _next_bit(self, diff: int) -> int:
        # 太极守衡：|差|=1 时强制补位；平衡处取种子熵定阴阳（变易）。
        if diff >= 1:
            bit = YIN
        elif diff <= -1:
            bit = YANG
        else:
            bit = self._state[0] & 1
            self._state = hashlib.sha256(self._state + b"\x01").digest()
        return bit

    def evolve(self, steps: int) -> list[int]:
        """演化 steps 步两仪序列，入台账，返回序列。"""
        if steps <= 0:
            raise ValueError("steps 必须为正")
        seq, diff = [], 0
        for _ in range(steps):
            bit = self._next_bit(diff)
            diff += 1 if bit == YANG else -1
            seq.append(bit)
        entry = {"op": "evolve", "steps": steps, "seq": seq,
                 "prev": self._prev}
        entry["hash"] = self._hash_entry(entry)
        self.ledger.append(entry)
        self._prev = entry["hash"]
        return seq

    @staticmethod
    def _hash_entry(entry: dict) -> str:
        payload = {k: v for k, v in entry.items() if k != "hash"}
        return hashlib.sha256(
            json.dumps(payload, sort_keys=True, ensure_ascii=False)
            .encode("utf-8")).hexdigest()

    def four_symbols(self, seq: list[int]) -> list[str]:
        """相邻两仪成卦，映射四象；长度为奇数时末位舍而不判。"""
        return [SIXIANG[(seq[i], seq[i + 1])]
                for i in range(0, len(seq) - 1, 2)]

    @staticmethod
    def balance_ok(seq: list[int]) -> bool:
        """公平交替不变量：任意前缀 |阳-阴| ≤ 1。"""
        diff = 0
        for b in seq:
            diff += 1 if b == YANG else -1
            if abs(diff) > 1:
                return False
        return True

    def verify(self) -> tuple[bool, str]:
        """校验台账哈希链；篡改可发现。"""
        prev = "0" * 64
        for i, entry in enumerate(self.ledger):
            if entry.get("prev") != prev:
                return False, f"第 {i} 笔 prev 断链"
            if self._hash_entry(entry) != entry.get("hash"):
                return False, f"第 {i} 笔哈希不符（篡改可发现）"
            prev = entry["hash"]
        return True, "链完整"


def _selftest() -> int:
    checks: list[tuple[str, bool]] = []

    # 1) 确定性：同种子两遍演化结果一致
    a = Taiji(b"anchor").evolve(16)
    b = Taiji(b"anchor").evolve(16)
    checks.append(("同种子确定性一致", a == b))

    # 2) 公平交替不变量：长序列任意前缀 |阳-阴| ≤ 1
    long_seq = Taiji(b"balance").evolve(256)
    checks.append(("公平交替不变量", Taiji.balance_ok(long_seq)))

    # 3) 四象映射完备：四组合各归其象
    ok = (Taiji().four_symbols([YANG, YANG]) == ["太阳"]
          and Taiji().four_symbols([YANG, YIN]) == ["少阴"]
          and Taiji().four_symbols([YIN, YANG]) == ["少阳"]
          and Taiji().four_symbols([YIN, YIN]) == ["太阴"])
    checks.append(("四象映射", ok))

    # 4) 台账哈希链校验通过
    t = Taiji(b"ledger")
    t.evolve(8)
    t.evolve(8)
    ok, msg = t.verify()
    checks.append((f"台账链校验（{msg}）", ok))

    # 5) 篡改可发现
    t.ledger[0]["seq"] = [1 - x for x in t.ledger[0]["seq"]]
    ok, msg = t.verify()
    checks.append((f"篡改发现（{msg}）", not ok))

    # 6) 非法输入拒绝（fail-closed）
    try:
        Taiji().evolve(0)
        checks.append(("非法输入拒绝", False))
    except ValueError:
        checks.append(("非法输入拒绝", True))

    for name, ok in checks:
        print(f"  PASS  {name}" if ok else f"  FAIL  {name}")
    failed = [n for n, ok in checks if not ok]
    print(f"selftest: {len(checks) - len(failed)}/{len(checks)} passed")
    return 0 if not failed else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="taiji", description="太极两仪数理组件")
    ap.add_argument("command", choices=["selftest", "demo", "sequence"])
    ap.add_argument("--steps", type=int, default=16)
    ap.add_argument("--seed", default="taiji")
    args = ap.parse_args(argv)
    if args.command == "selftest":
        return _selftest()
    if args.command == "demo":
        t = Taiji(args.seed.encode())
        seq = t.evolve(args.steps)
        print("两仪：" + " ".join(SYMBOL[x] for x in seq))
        print("四象：" + " → ".join(t.four_symbols(seq)))
        ok, msg = t.verify()
        print(f"台账：{msg}")
        return 0
    seq = Taiji(args.seed.encode()).evolve(args.steps)
    print("".join("1" if x == YANG else "0" for x in seq))
    return 0


if __name__ == "__main__":
    sys.exit(main())
