from pathlib import Path
import json,csv,io
from content import MODULES
ROOT=Path(__file__).resolve().parents[1]
def put(path,text):
 p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
SOURCES={
'S1':('股票基础：Investor.gov','https://www.investor.gov/introduction-investing/investing-basics/investment-products/stocks','官方投教；用于所有权和产品基础，不用于 A 股制度。'),
'S2':('上交所交易规则（2026 年修订）','https://www.sse.com.cn/lawandrules/sselawsrules2025/stocks/exchange/c/c_20260424_10816482.shtml','规则原文入口；2026-07-06 生效，部分条款继续暂缓实施。仅适用其规定范围。'),
'S3':('巨潮资讯：公司披露检索入口','https://www.cninfo.com.cn/','公告检索入口；本版没有据此声称核验任何具体公司。'),
'S4':('SEC：财务报表入门','https://www.sec.gov/about/reports-publications/investorpubsbegfinstmtguide','财报基本概念；具体会计准则、估值与行业判断需另行核查。'),
'S5':('中国投资者网：投教与风险资料入口','https://www.investor.org.cn/','通用投教检索入口，不是短线模式收益的实证证据。'),
'S6':('Investor.gov：分散投资','https://www.investor.gov/introduction-investing/investing-basics/glossary/diversification','分散概念；无法消除市场风险。'),
'S7':('Investor.gov：资产配置与分散','https://www.investor.gov/introduction-investing/getting-started/asset-allocation','风险和投资目标基础；不提供本人的仓位建议。'),
'S8':('Bailey 等：The Probability of Backtest Overfitting','https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf','2015 年论文版本；用于多重试验与过拟合讨论，不证明任何短线模式有效。'),
'S9':('backtesting.py 官方仓库','https://github.com/kernc/backtesting.py','回测工具参考；未运行该框架，A 股成交制度需要另行建模。'),
'S10':('AKShare 官方仓库','https://github.com/akfamily/akshare','数据工具候选；研究用途、接口稳定性与上游数据条款需核对。'),
'S11':('Qlib 官方仓库','https://github.com/microsoft/qlib','进阶研究参考；本项目未集成或运行。'),
'S12':('中文量化资源索引','https://github.com/thuquant/awesome-quant','发现资料的导航，不作收益或安全性背书。'),
'S13':('全球量化资源索引','https://github.com/wilsonfreitas/awesome-quant','拓展导航；逐项核查内容及许可。'),
'S14':('vibe-astock 复盘工作台','https://github.com/simonlin1212/vibe-astock','参考复盘组织；未运行项目，也未验证收益或数据准确性。'),
'S15':('VitePress 本地搜索','https://vitepress.dev/reference/default-theme-search','学习站技术依据。'),
'S16':('VitePress 部署','https://vitepress.dev/guide/deploy','学习站技术依据。'),
'S17':('GitHub Pages 说明','https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages','静态托管说明。'),
'S18':('深交所投资者教育','https://investor.szse.cn/','深市规则与投教入口；本轮访问受限，未据此摘录具体条款。具体数值须另行打开当期规则核对。'),
'S19':('北京证券交易所','https://www.bse.cn/','北交所规则入口；本轮页面未返回可读正文，未核实具体条款。不套用沪深板块限制。'),
}
articles=[]; groups=[]
for mi,(slug,title,refs,block) in enumerate(MODULES):
 items=[]
 for line in block.strip().splitlines():
  key,name,meaning,evidence,failure,exercise=line.split('|'); path=f'/learn/{slug}/{key}'; items.append({'text':name,'link':path});articles.append({'id':f'{slug}/{key}','title':name,'module':title,'group':slug,'path':path,'summary':meaning.split('。')[0]+'。'})
  refs2=refs.split(); source='\n'.join(f'- [{k} · {SOURCES[k][0]}]({SOURCES[k][1]}) — {SOURCES[k][2]}' for k in refs2)
  text=f'''---
title: {name}
description: {meaning.split('。')[0]}
---

# {name}

<div class="article-meta">{title} · 原创学习框架 · 2026-12-02</div>

::: info 内容性质与适用范围
概念释义与研究方法。涉及市场俗语的部分没有统一标准；文中的观察、条件与练习不是已验证的盈利规律，也不是具体买卖指令。
:::

## 先理解什么

{meaning}

## 观察与验证

{evidence}

## 容易误判的地方

{failure}

## 动手练习

{exercise}

<details><summary>完成练习前的自检</summary>

先写事实，再写解释；标出信息当时是否已经可得。列出至少一个反例或替代解释，注明数据、时间与规则口径。缺少信息时，保留“无法判断”。数值练习可在[案例库](/cases/)与[实验室](/lab)对照。

</details>

## 相关知识

'''
  peers=[l.split('|') for l in block.strip().splitlines() if l.split('|')[0]!=key]
  text+='\n'.join(f'- [{p[1]}](/learn/{slug}/{p[0]})' for p in peers)
  text+=f'''\n- [查看本模块路线](/learn/{slug}/) · [术语词典](/glossary) · [练习题](/quiz)

## 来源与边界

{source}

以上资料用于概念核查或继续检索，不意味着来源认可本文的交易假设。模块中的检查表和练习为本站原创；本篇未报告真实行情回测或模式胜率。
'''
  put(f'docs/learn/{slug}/{key}.md',text)
 groups.append({'slug':slug,'title':title,'items':items})
 index=f'# {mi+1:02d} · {title}\n\n按下面顺序学习。每篇先理解定义，再完成练习，最后写出哪些事实会改变你的判断。\n\n'
 for i in items:index+=f"- [{i['text']}]({i['link']})\n"
 index+='\n<ModuleCheck />\n';put(f'docs/learn/{slug}/index.md',index)
put('docs/.vitepress/articles.json',json.dumps(articles,ensure_ascii=False,indent=2))
put('docs/.vitepress/groups.json',json.dumps(groups,ensure_ascii=False,indent=2))
put('sources/registry.json',json.dumps([{'id':k,'title':v[0],'url':v[1],'scope':v[2],'reviewed':'2026-12-02','verification':('本轮未取得可读正文，仅登记官方入口' if k in ['S18','S19'] else '网页/项目说明核查；不代表运行或策略验证')} for k,v in SOURCES.items()],ensure_ascii=False,indent=2))
text='''# 来源台账与编辑准则

本版检索日期：**2026-12-02**。只整理原创教学说明与公开链接，没有复制整篇第三方文章、付费研报或行情数据库。

## 怎样理解来源

- **官方规则**：核对适用范围、生效日期、暂缓实施条款与后续修订。沪市规则不能代替深市或北交所规则。
- **官方投教**：核查基础概念；海外资料只用于一般概念，不用于 A 股交易制度。
- **公告入口**：方便读者自行检索，不代表本站已核查某家公司。
- **论文**：支持方法讨论，不能外推成某个模式的盈利证据。
- **开源项目**：本版审阅公开项目说明；未安装运行这些量化项目，未做收益验证或完整代码安全审计。
- **原创框架**：俗语解释、观察清单和模拟案例，均不声称有统一学术定义或统计优势。

## 来源清单

'''
for k,(name,url,scope) in SOURCES.items():text+=f'### {k} · {name}\n\n[打开原始来源]({url})\n\n{scope}\n\n'
text+='''## 维护办法

规则类内容在发现修订时优先复核；新增真实案例必须附交易日期、原公告时间、数据口径及许可说明。失效链接保留标题并标明状态，不用搜索摘要代替正文。新增策略结论必须说明样本、成本、成交约束和检验区间。

本轮曾访问失败的旧深交所风险文章与 SSRN 页面不作为正文的唯一依据；回测论文改用作者公开版本。外链可达性会变化，核验日期不表示未来持续可用。

如发现错误，可在 GitHub 提交 issue，附具体页面、原文证据和适用日期。原创文字采用 CC BY 4.0，第三方资料与数据不在授权范围内。
'''
put('docs/sources.md',text)
put('sources/README.md','# 来源登记\n\n详见 [来源台账](../docs/sources.md) 与 `registry.json`。登记是检索记录，不是数据许可或策略背书。\n')
put('docs/learn/index.md','# 知识目录\n\n48 篇核心笔记，分为十二个模块。建议先完成基础与风险，再进入短线模式。\n\n'+ '\n'.join(f"## [{i+1:02d} · {g['title']}](/learn/{g['slug']}/)\n\n"+'\n'.join(f"- [{a['text']}]({a['link']})" for a in g['items'])+'\n' for i,g in enumerate(groups)))
put('docs/glossary.md','# 术语词典\n\n输入名称、别名或关键词，找到释义和学习笔记。“龙头”“反核”“连板基因”等属于市场习惯用语，含义以具体研究定义为准。\n\n<Glossary />\n')
put('docs/map.md','# 知识关系图\n\n点选节点查看它解决的问题与学习入口。箭头表示分析问题的顺序，不代表必然因果关系。\n\n<KnowledgeMap />\n')
put('docs/quiz.md','# 自测与错题练习\n\n先作答，再查看解析。题目用于检查概念与风险边界；成绩不代表真实交易能力。错题只保存在本浏览器。\n\n<Quiz />\n')
put('docs/progress.md','# 我的学习记录\n\n已读、收藏与错题保存在本设备浏览器，不会上传 GitHub。建议定期导出备份；清除浏览器数据可能导致丢失。\n\n<LearningDesk />\n')
put('docs/routes.md','''# 三条学习路线

## 路线一 · 建立基础

适合刚开始学习。按次序完成：[股票、指数与 ETF](/learn/basics/ownership) → [交易规则](/learn/basics/rules) → [三张报表](/learn/fundamentals/statements) → [风险预算](/learn/risk/budget) → [回撤与本金保护](/learn/risk/drawdown) → [纪律与偏差](/learn/risk/discipline)。

练习：解释股票权益，计算一次市值和回撤恢复比例，完成一份虚构资金风险清单。完成后去[自测](/quiz)。

## 路线二 · 理解短线体系

先读基础与风险，再学：[题材证据链](/learn/themes/catalyst) → [板块强度](/learn/themes/strength) → [情绪周期](/learn/sentiment/cycle) → [连板梯队](/learn/sentiment/ladder) → [个股地位](/learn/leaders/leader) → [筹码分布](/learn/chips/distribution) → [换手充分](/learn/price/turnover) → [高位接力](/learn/patterns/fourfive) → [反核](/learn/patterns/counterpanic)。

练习：为每个市场术语写一个可观察定义，再从[案例库](/cases/)选一个成功与失败对照。不要把理解模式当成模式有效。

## 路线三 · 形成可验证系统

[系统规则](/learn/system/system) → [期望值](/learn/system/expectancy) → [偏差与过拟合](/learn/system/bias) → [成交与成本](/learn/system/execution) → [实验室](/lab) → [复盘](/learn/practice/review) → [收益归因](/learn/practice/attribution)。

练习：保存系统 v0.1，冻结候选池、信息时点与规则；以完整样本模拟，记录未成交和失败案例。没有完成数据与成交核查，就不把结果称为实盘可实现收益。

## 四周学习安排

| 周次 | 主题 | 产出 |
| --- | --- | --- |
| 第 1 周 | 基础、制度、风险 | 概念卡、规则查阅表、风险清单 |
| 第 2 周 | 行业、公司、题材 | 一条需求到利润的证据链与反证 |
| 第 3 周 | 情绪、筹码、量价 | 两组模拟案例、明确的术语定义 |
| 第 4 周 | 系统、统计、复盘 | 一页系统、完整候选记录、模拟周报 |

每周检查能否说清失效条件；遇到不确定信息时，可以把结论保留为待核实。
''')
put('docs/changes.md','''# 更新记录

## 2026-12-02 · 首版

- 建立十二模块、48 篇核心笔记与术语检索。
- 收录 10 组原创教学模拟案例，全部明确区分事前信息与后续情景。
- 增加学习路线、自测、知识关系图、本地学习记录、模板与统计实验。
- 建立来源台账与内容边界；没有编造真实股票案例或策略胜率。

后续扩展优先增加有原始数据与公告支持的历史案例，逐一说明数据授权、信息时点与成交约束。本版模拟案例不可作为历史实证。
''')
print(f'Generated {len(articles)} articles / {len(groups)} modules')
