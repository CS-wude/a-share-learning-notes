# 股市学习手册 · A-share Learning Notes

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
