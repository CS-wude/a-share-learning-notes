<script setup lang="ts">
import {ref,computed,onMounted} from 'vue';import {useRoute} from 'vitepress';import articles from '../articles.json';import {state,load,toggle,storageError} from './store'
const route=useRoute();onMounted(load);const article=computed(()=>articles.find(a=>route.path.replace(/\.html$/,'').replace(/\/$/,'').endsWith(a.path)))

const ready=ref(false);onMounted(()=>{ready.value=true})
</script>
<template><aside v-if="article" class="study-tools" aria-label="学习操作"><p class="eyebrow">把理解留在记录里</p><p>能否解释这个概念的失效条件？理解后再标记已读。</p><div class="button-row"><button :disabled="!ready" :aria-pressed="state.read.includes(article.id)" @click="toggle('read',article.id)">{{state.read.includes(article.id)?'✓ 已读 · 点击撤销':'标记已读'}}</button><button :disabled="!ready" class="secondary" :aria-pressed="state.saved.includes(article.id)" @click="toggle('saved',article.id)">{{state.saved.includes(article.id)?'★ 已收藏 · 点击取消':'☆ 收藏笔记'}}</button></div><p v-if="storageError" role="status">{{storageError}}</p></aside></template>
