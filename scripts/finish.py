from build_content import put
from pathlib import Path
import json
TEMPLATES={
'premarket.md':'''# 盘前研究计划（模拟/真实请标明）

- 日期、记录时间、规则版本：
- 账户与交易信息不建议上传公开仓库。
- 市场环境（数据、口径、时点）：
- 题材与催化（原始来源、发布时间）：
- 公司业务关联与反方证据：
- 候选范围（事前冻结，包含后续失败者）：
- 观察条件、入场条件、失效条件：
- 信息是否当时可得：
- 风险预算、组合共同暴露、流动性最坏情景：
- 不参与/暂停条件：
- 未成交处理、退出与超时规则：

计划中的退出价不是成交保证，不用后续结果覆盖原计划。
''',
'review.md':'''# 盘后复盘

- 日期、记录时间、计划版本：
- 盘前假设与原始证据：
- 实际事实（保留来源、可得时间）：
- 候选是否触发、实际能否成交：
- 信号价、委托价、成交价、数量、费用：
- 未成交与未交易候选（不要删除）：
- 结果：毛损益、净损益、最大不利变化：
- 归类：规则内结果 / 执行偏离 / 数据问题 / 系统缺陷：
- 与市场、行业基准的差异及暴露：
- 哪个事实推翻原判断：
- 一条可检验的改进（版本化，不凭单次盈亏改规则）：

周/月汇总：完整样本、成本、极端损失、回撤、集中风险、失败原因，不只保留盈利截图。
''',
'system.md':'''# 模拟交易系统 v0.1

- 市场、证券范围、规则日期：
- 研究问题与优势假设（未验证请明确）：
- 数据来源、许可、字段、复权与可得时点：
- 环境适用/不适用条件：
- 候选池定义、冻结时点：
- 信号和入场规则（别人能否复现）：
- 未成交、停牌、涨跌停处理：
- 仓位、相关暴露、费用和滑点：
- 失效、退出、超时和暂停条件：
- 训练、验证、独立检验区间：
- 试验次数、评价指标、极端风险：
- 版本记录、修改原因、重新验证办法：

本页为研究模板，不是可直接执行的盈利策略。
''',
'journal.csv':'date,recorded_at,system_version,candidate_id,information_available_at,signal_price,order_price,fill_price,quantity,cost,filled,exit_price,net_return,invalidated,execution_error,notes\n'}
for name,text in TEMPLATES.items():
 put('templates/'+name,text);put('docs/public/templates/'+name,text)
put('docs/templates.md','''# 研究与复盘模板

下载到个人设备填写；含个人持仓与流水的内容不要提交到公开仓库。所有模板均为空白，不含个人交易数据。

- <a href="/a-share-learning-notes/templates/premarket.md" download>下载盘前研究计划</a>
- <a href="/a-share-learning-notes/templates/review.md" download>下载盘后复盘与周月汇总</a>
- <a href="/a-share-learning-notes/templates/system.md" download>下载一页交易系统</a>
- [下载交易日志 CSV](./templates/journal.csv)

## 使用顺序

先保存盘前计划和时间，盘后另建记录，不覆盖原文。记录没有成交、没有交易以及判断失败的候选，它们是检验系统所需的分母。系统变更保留版本号。

CSV 不保存账号、姓名或券商凭据；如增加自由文本字段，应注意表格软件将以等号开头的内容识别为公式的行为。模板本身不含公式。

[学习复盘方法](/learn/practice/review) · [一页系统说明](/learn/system/system)
''')
put('docs/lab.md','''# 统计实验室

## 先做一笔透明的计算

下面是固定名义仓位的算术净期望练习。所有数值都是可修改的教学假设，没有真实行情，也不是胜率预测。

<Calculator />

## 连板晋级与可交易收益

仓库中的 `experiments/promotion.py` 仅使用标准库，读取同目录的 `synthetic_candidates.csv`。数据由本站构造，明确不是历史股票。

```bash
python3 experiments/promotion.py
```

| 模拟候选 | 是否晋级 | 是否可成交 | 若成交后的毛收益 |
| --- | --- | --- | --- |
| A | 是 | 否 | 不计入交易收益 |
| B | 是 | 否 | 不计入交易收益 |
| C | 否 | 是 | -4% |
| D | 否 | 是 | -7% |
| E | 否 | 是 | +1% |

结果：候选晋级率 **40%**，可成交比例 **60%**；三笔等名义仓位成交的平均毛收益约 **-3.33%**。每笔总成本假设为 0.4%，平均净收益约 **-3.73%**；成本提高到 0.8% 时约 **-4.13%**。

这是每笔等权平均，不是账户资金曲线。把未成交盈利者删去、失败成交者保留，会改变可交易结果，不能用晋级率代替收益率。

## 进入真实回测前

需要额外补齐：当时股票池、规则版本、复权与公司行动、退市样本、信息时点、可卖数量、停牌、涨跌停成交队列、滑点、费用与容量。只有日线不能验证所有盘中先后与排队情况。

[backtesting.py](https://github.com/kernc/backtesting.py) 与 [Qlib](https://github.com/microsoft/qlib) 是进一步学习候选，本版没有接入这些框架或运行真实行情策略。[AKShare](https://github.com/akfamily/akshare) 是数据接口候选；软件许可不等于上游数据的再分发许可。

[偏差与过拟合](/learn/system/bias) · [成交与成本](/learn/system/execution) · [来源台账](/sources)
''')
put('experiments/synthetic_candidates.csv','candidate,promoted,filled,gross_return\nA,1,0,\nB,1,0,\nC,0,1,-0.04\nD,0,1,-0.07\nE,0,1,0.01\n')
put('experiments/promotion.py','''"""Synthetic teaching experiment. No market data and no investment signals."""
import csv
from pathlib import Path
from statistics import mean

def summarize(rows, cost):
    if not rows or cost < 0:
        raise ValueError("Nonempty sample and nonnegative cost required")
    filled = [float(r["gross_return"]) for r in rows if r["filled"] == "1"]
    return {"candidates": len(rows), "promotion_rate": mean(int(r["promoted"]) for r in rows), "fill_rate": len(filled)/len(rows), "mean_net_per_fill": mean(filled)-cost if filled else None}

if __name__ == "__main__":
    with Path(__file__).with_name("synthetic_candidates.csv").open() as f:
        rows = list(csv.DictReader(f))
    base = summarize(rows, .004)
    stress = summarize(rows, .008)
    assert base["promotion_rate"] == .4
    assert abs(base["mean_net_per_fill"] - (-.1/3-.004)) < 1e-12
    assert stress["mean_net_per_fill"] < base["mean_net_per_fill"]
    assert summarize([dict(candidate="X", promoted="1", filled="0", gross_return="")], .004)["mean_net_per_fill"] is None
    print("SYNTHETIC DATA ONLY; equal notional per fill, not portfolio return")
    print(base)
    print("Higher-cost scenario:", stress)
''')
put('experiments/README.md','# 教学实验\n\n`synthetic_candidates.csv` 为原创模拟候选，A、B 不可成交，不推定收益。运行 `python3 experiments/promotion.py` 比较晋级率与等权成交收益，并检查更高成本情景。没有真实行情、自动下单、实盘策略或历史盈利证据。\n')
put('README.md','''# 股市学习手册 · A-share Learning Notes

**学习网站：[CS-wude.github.io/a-share-learning-notes](https://CS-wude.github.io/a-share-learning-notes/)**

中文 A 股知识库：从市场需求、行业与公司，到题材、情绪、筹码、量价、连板、交易纪律与验证。48 篇核心笔记、十二个模块、10 组明确标记的教学模拟案例。

## 开始学习

- [三条路线](docs/routes.md) · [知识目录](docs/learn/index.md)
- [模拟案例](docs/cases/index.md) · [来源与编辑准则](docs/sources.md)
- 网站包含中文全文搜索、68 个术语入口、12 道自测、知识关系图、本地学习进度与收藏、备份导入导出、复盘模板和模拟统计实验。

## 内容边界

市场俗语没有统一定义。原创观察框架与教学模拟不构成策略实证，不提供具体证券买卖指令、实时行情或收益承诺。尚未导入真实历史案例或进行真实行情回测。官方规则注明版本，其他交易所与特殊证券需另查当期规则。

学习记录仅保存在浏览器；公开仓库不保存个人持仓、流水、账号或凭据。请勿通过 issue 或提交公开个人交易资料。

## 本地运行

Node.js 22+、npm、Python 3（仅用于内容检查与教学实验）。

```bash
npm ci
npm run check
npm run build
npm run dev
```

默认项目路径为 `/a-share-learning-notes/`。生产预览：`npm run preview`，访问 `http://127.0.0.1:4173/a-share-learning-notes/`。

```bash
npx playwright install chromium
npm test
```

## 内容维护与部署

编辑 `scripts/content.py` 后运行 `python3 scripts/build_content.py` 生成核心笔记与目录；案例源为 `scripts/build_cases.py`。其他页面可直接编辑。生成后的 Markdown 已提交，GitHub 阅读不依赖构建。

GitHub Actions 执行内容检查、模拟实验、站点构建与浏览器测试后部署 Pages。部署目标是 GitHub Pages 项目站点；不能把静态托管当成后端数据库。

依赖说明：VitePress 1.6.4 的默认 Vite 5 依赖使用经构建与浏览器测试的 Vite 6.4.6 override，以处理旧依赖安全公告。具体版本由 lockfile 固定，更新时重跑测试。

## 贡献与授权

请附原始来源、适用日期、支持的具体结论和反例。新增真实案例需说明数据许可与信息时点。不要提交整篇第三方文章、付费研报或未经授权的数据集。

原创文字与模拟数据采用 [CC BY 4.0](LICENSE-CONTENT.md)，代码采用 [MIT](LICENSE)。第三方资料保留原有权利。检索登记见 `sources/registry.json`。
''')
put('LICENSE-CONTENT.md','# 原创内容许可\n\nCopyright (c) 2026 CS-wude\n\n原创笔记、模拟案例、题目与模拟数据采用 Creative Commons Attribution 4.0 International（CC BY 4.0）。\n\n许可全文：https://creativecommons.org/licenses/by/4.0/legalcode\n\n引用时请注明“股市学习手册 / CS-wude”、原始链接与修改情况。第三方文字、项目、图表和数据不在本授权范围内。\n')
put('LICENSE','''MIT License

Copyright (c) 2026 CS-wude

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
''')
put('.github/workflows/pages.yml','''name: Check and deploy learning site
on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:
permissions:
  contents: read
concurrency:
  group: pages-${{ github.ref }}
  cancel-in-progress: false
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: actions/setup-node@v4
        with:
          node-version: 24
          cache: npm
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: npm ci
      - run: npm run check
      - run: npm run build
      - run: npx playwright install --with-deps chromium
      - run: npm test
      - uses: actions/upload-pages-artifact@v3
        if: github.event_name != 'pull_request'
        with:
          path: docs/.vitepress/dist
  deploy:
    if: github.event_name != 'pull_request'
    needs: build
    runs-on: ubuntu-latest
    permissions:
      pages: write
      id-token: write
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - name: Deploy
        id: deployment
        uses: actions/deploy-pages@v4
''')
