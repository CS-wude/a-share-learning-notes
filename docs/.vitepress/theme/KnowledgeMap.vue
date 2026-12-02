<script setup lang="ts">
import {ref,computed,onMounted} from 'vue';import {withBase} from 'vitepress';import groups from '../groups.json';const selected=ref('industry');const active=computed(()=>groups.find(g=>g.slug===selected.value)!)
const questions:Record<string,string>={industry:'需求在哪里？通过哪些环节转成收入和利润？',fundamentals:'公司怎样赚钱？价格反映了多少预期？',themes:'催化是否真实？板块参与是否广泛且持续？',sentiment:'市场和昨日强势股的反馈是否一致？',leaders:'领先发生在哪个维度？地位会怎样变化？',chips:'哪些是公开股本事实，哪些是持仓估算？',price:'成交和价格说明什么，还有哪些替代解释？',patterns:'模式如何定义？成功者是否真的能成交？',risk:'判断错误、无法退出时会损失多少？',system:'规则能否复现，结果是否包含成本与失败样本？',practice:'哪些判断兑现，哪些是执行偏差或事后解释？',basics:'适用什么规则，信息与交易何时发生？'}

const ready=ref(false);onMounted(()=>{ready.value=true})
</script>
<template><div class="map-layout"><div class="map-nodes"><button :disabled="!ready" v-for="(g,i) in groups" :key="g.slug" :aria-pressed="selected===g.slug" @click="selected=g.slug"><small>{{String(i+1).padStart(2,'0')}}</small>{{g.title}}<span>→</span></button></div><section class="map-detail" aria-live="polite"><div class="eyebrow">要回答的问题</div><h2>{{active.title}}</h2><p>{{questions[selected]}}</p><ul><li v-for="a in active.items" :key="a.link"><a :href="withBase(a.link)">{{a.text}}</a></li></ul><p class="map-note">相邻模块是检查顺序。题材上涨、企业受益和你的可交易收益，需要分别验证。</p></section></div></template>
