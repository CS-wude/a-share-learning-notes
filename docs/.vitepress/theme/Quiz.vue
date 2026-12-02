<script setup lang="ts">
import {ref,computed,onMounted} from 'vue';import {state,load,answer} from './store'
const qs=[
['股价 5 元与 50 元，哪只更便宜？',['5 元的','50 元的','仅凭股价不能判断'],2,'需要结合股本、市值、盈利与风险。低票价不等于低估值。'],
['看到涨停价成交，回测能否默认自己也买到？',['能，价格已经触及','不能，需要队列与成交约束','只要封单大就能'],1,'市场发生过成交不代表自己的订单排到了。成功且买不到的样本会影响结果。'],
['行业需求增长，能否直接推导公司利润增长？',['可以','不可以，还需价格、份额、成本与交付','只要公司属于该概念就可以'],1,'需求要经过订单、收入、成本和回款等环节。'],
['一天高换手，说明什么？',['筹码一定锁定','所有老股东都离场','相对指定股本口径成交活跃'],2,'同一股份可多次交易，换手不能直接还原持有人与成本。'],
['放量冲高回落能否确定主力出货？',['可以','不可以，形态不能直接揭示身份与意图','次日上涨就证明洗盘'],1,'后续走势可以检验价格路径，仍不能证明参与者意图。'],
['昨日 5 只四板，今日其中 2 只五板，晋级率？',['40%，但不是可交易收益率','用今天五板数除以今天四板数','说明接力盈利概率稳定为 40%'],0,'分母必须是同一批候选。样本量、成交与损益还需另行统计。'],
['使用周一 19:00 公告，在周一 14:50 买入回测？',['合理','属于未来信息使用','只要周二涨就合理'],1,'入场信号必须是当时可得的信息。'],
['胜率 80%，平均赚 1%、亏 8%，另计成本 0.2%，算术净期望？',['正 0.6%','负 1%','正 8%'],1,'0.8×1%-0.2×8%-0.2%=-1%。高胜率不保证正期望。'],
['本金下跌 20%，回到原点需涨多少？',['20%','25%','40%'],1,'100 跌至 80，需上涨 20/80=25%。'],
['持有五只同题材股票是否已充分分散？',['是，只数足够','不一定，可能共享同一风险','只要不同代码就行'],1,'分散要看共同风险与压力情景，不能只数股票。'],
['违规加仓恰好盈利，应该怎样评价？',['证明加仓有效','结果与执行分开记录','立即提高仓位'],1,'偶然盈利不能证明规则偏离合理，应保留完整样本并检查系统。'],
['把独立检验结果看完再调参数，原检验集？',['仍完全独立','已经参与模型选择','只要改动小就独立'],1,'反复试验会产生选择偏差，需要新的独立检验和透明的试验记录。']
] as const
const answers=ref<Record<number,number>>({});const onlyWrong=ref(false);onMounted(load);const visible=computed(()=>qs.map((q,i)=>({q,i})).filter(x=>!onlyWrong.value||state.value.wrong.includes(x.i)));function choose(i:number,j:number){answers.value[i]=j;answer(i,j===qs[i][2])}

const ready=ref(false);onMounted(()=>{ready.value=true})
</script>
<template><div><div class="quiz-head"><span>12 道概念题 · 点击选项查看解析</span><label><input :disabled="!ready" v-model="onlyWrong" type="checkbox"> 只看待复习错题（{{state.wrong.length}}）</label></div><section class="quiz-card" v-for="{q,i} in visible" :key="i"><div class="eyebrow">QUESTION {{String(i+1).padStart(2,'0')}}</div><h2>{{q[0]}}</h2><div class="quiz-options"><button :disabled="!ready" v-for="(option,j) in q[1]" :key="option" :aria-pressed="answers[i]===j" :class="{correct:answers[i]!==undefined&&j===q[2],chosen:answers[i]===j}" @click="choose(i,j)">{{String.fromCharCode(65+j)}}. {{option}}</button></div><p v-if="answers[i]!==undefined" class="quiz-answer" role="status"><b>{{answers[i]===q[2]?'回答正确。':'需要再想一想。'}}</b>{{q[3]}}</p></section><p v-if="!visible.length">没有待复习错题。可取消筛选查看全部题目。</p></div></template>
