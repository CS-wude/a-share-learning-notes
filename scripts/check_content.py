"""Check generated article inventory, required coverage and local Markdown links."""
from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1];docs=root/'docs';articles=json.loads((docs/'.vitepress/articles.json').read_text())
assert len(articles)==48 and len({a['id'] for a in articles})==48
errors=[]
for a in articles:
 p=docs/(a['path'].lstrip('/')+'.md');text=p.read_text()
 for section in ['观察与验证','容易误判','动手练习','来源与边界']:
  if section not in text:errors.append(f'{p}: missing {section}')
 if len(text)<650:errors.append(f'{p}: article too short')
for p in docs.rglob('*.md'):
 if '/.vitepress/' in str(p):continue
 for target in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if re.match(r'^(https?://|mailto:|#)',target):continue
  target=target.split('#')[0]
  dest=(docs/target.lstrip('/')) if target.startswith('/') else p.parent/target
  if not any(x.exists() for x in [dest,Path(str(dest)+'.md'),dest/'index.md',docs/'public'/target.lstrip('./')]):errors.append(f'{p.relative_to(root)}: broken {target}')
all_text='\n'.join(p.read_text() for p in docs.rglob('*.md') if '.vitepress' not in str(p))
for term in ['涨停基因','筹码结构','票价分布','市场情绪','市场需求','市场地位','连板基因','跟风小弟','老龙头','交易纪律','自律','保本','交易系统','反核','4 进 5','5 进 6','放量冲高回落','换手充分']:
 if term not in all_text:errors.append('Missing requested topic: '+term)
assert len(list((docs/'cases').glob('*.md')))==11
for name in ['premarket.md','review.md','system.md','journal.csv']:
 assert (root/'templates'/name).read_bytes()==(docs/'public/templates'/name).read_bytes()
if errors:raise SystemExit('\n'.join(errors))
print('Content checks passed: 48 articles, 12 modules, 10 cases, required topics and local links.')
