import { ref } from 'vue'
import articles from '../articles.json'
export const state=ref<{read:string[],saved:string[],wrong:number[]}>({read:[],saved:[],wrong:[]})
export const storageError=ref('')
const key='ashare-learning-v1'
const ids=new Set(articles.map(a=>a.id))
export function validate(v:any){if(!v||!Array.isArray(v.read)||!Array.isArray(v.saved)||!Array.isArray(v.wrong))throw Error('备份格式不正确');return {read:[...new Set(v.read.filter((x:any)=>typeof x==='string'&&ids.has(x))) ] as string[],saved:[...new Set(v.saved.filter((x:any)=>typeof x==='string'&&ids.has(x)))] as string[],wrong:[...new Set(v.wrong.filter((x:any)=>Number.isInteger(x)&&x>=0&&x<12))] as number[]}}
export function load(){try{const raw=localStorage.getItem(key);if(raw)state.value=validate(JSON.parse(raw))}catch{storageError.value='无法读取本地记录。可继续学习，也可导入有效备份。'}}
export function persist(){try{localStorage.setItem(key,JSON.stringify(state.value));storageError.value=''}catch{storageError.value='浏览器未允许保存记录，请导出备份。'}}
export function toggle(type:'read'|'saved',id:string){const list=state.value[type];state.value={...state.value,[type]:list.includes(id)?list.filter(x=>x!==id):[...list,id]};persist()}
export function answer(id:number,correct:boolean){state.value.wrong=correct?state.value.wrong.filter(x=>x!==id):[...new Set([...state.value.wrong,id])];persist()}
