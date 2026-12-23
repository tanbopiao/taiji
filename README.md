# taiji · 太极

> 太玄数理谱 · 第四批 ｜ 元神种子 v1 → v0.1 长成（2026-11-30）

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
太极·阴阳之极（是生两仪）。本仓已从文档种子长成为**真实可运行的纯标准库数理组件**。

**体系锚**：Ω₀⊂⊙∞⊂Ω｜DID-BR-000002
**谱系**：taixuan(太玄经) → taichu(太初) → taishi(太始) → taisu(太素) → taiyi(太一) → hunlun(浑沦) → yuanheng(元亨) → qianyuan(乾元) → kunyuan(坤元) → taihe(太和) → taipu(太朴) → wuji(无极) → **taiji(太极)** → liangyi(两仪) → hetu(河图) → luoshu(洛书) → xiantian(先天)
**生长法度**：遵元法第四条「只增不覆盖」，算子化生长中，本名对应算子入自动进化循环。
**口径**：「永恒自治」如实表述为可持续、可暂停。

## 这是什么

太极两仪演化器：把「太极生两仪、两仪生四象」做成确定性、可复算、带哈希链台账的数理组件。

- **太极守衡算法**：平衡处用种子熵定阴阳（变易），失衡即强制补位（守衡）——构造性保证公平交替不变量：任意前缀 |阳-阴| ≤ 1。
- **四象映射**：相邻两仪成卦，得太阳/少阴/少阳/太阴。
- **演化台账**：每次演化入哈希链 append-only 台账，篡改可发现、结论可复算。

## 十秒上手

```bash
git clone https://github.com/tanbopiao/taiji.git
cd taiji
python3 src/taiji.py selftest   # 六项自检
python3 src/taiji.py demo       # 两仪 → 四象 → 台账 → 篡改实验
python3 src/taiji.py sequence --steps 32 --seed mysymbol
```

## 六件套

| 件 | 位置 |
| --- | --- |
| 核心引擎 | `src/taiji.py`（纯标准库，零依赖） |
| 测试 | `tests/test_taiji.py`（与 selftest 同源回归） |
| 工具 | `python3 src/taiji.py`（selftest / demo / sequence 三个子命令） |
| 样例 | `examples/demo.py`（端到端演示含篡改发现实验） |
| 文档 | 本 README＋模块 docstring |
| 许可证 | Apache-2.0 |

## 诚实边界

- 本组件是**数理谱组件**：只做确定性序列生成、不变量自检与台账审计，**不做任何预测**，不声称任何玄学效用。
- 自检 6/6 通过（2026-11-30 实跑），`python3 src/taiji.py selftest` 可在你自己的环境复跑。
- 哈希链防篡改边界：能同时改文件与台账的本地攻击者不在防御范围内，主张仅限「对账不一致可发现」。

## License

Apache License 2.0

---

元极恒一 · ZONGYUAN-ROOT

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is taiji?**
taiji · 太极 (taiji) — 太极·阴阳之极（是生两仪）。本仓已从文档种子长成为真实可运行的纯标准库数理组件。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python3 src/taiji.py selftest   # 六项自检
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
