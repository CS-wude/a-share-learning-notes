import { defineConfig } from 'vitepress'
import groups from './groups.json'
export default defineConfig({
  lang: 'zh-CN', title: '股市学习手册', description: '从市场需求到交易纪律，建立可验证的 A 股知识体系。',
  base: '/a-share-learning-notes/', cleanUrls: true, lastUpdated: true,
  head: [['meta', {name:'theme-color', content:'#123b37'}], ['link',{rel:'icon',type:'image/svg+xml',href:'/a-share-learning-notes/favicon.svg'}]],
  themeConfig: {
    logo: '/favicon.svg', siteTitle: '股市学习手册', sidebarMenuLabel:'目录',returnToTopLabel:'回到顶部',darkModeSwitchLabel:'切换外观',lightModeSwitchTitle:'浅色模式',darkModeSwitchTitle:'深色模式',
    nav: [{text:'学习路线',link:'/routes'},{text:'知识目录',link:'/learn/'},{text:'案例与实验',items:[{text:'模拟案例',link:'/cases/'},{text:'统计实验室',link:'/lab'},{text:'复盘模板',link:'/templates'}]},{text:'自测',link:'/quiz'},{text:'学习记录',link:'/progress'}],
    sidebar: [{text:'开始学习',items:[{text:'三条学习路线',link:'/routes'},{text:'知识关系图',link:'/map'},{text:'术语词典',link:'/glossary'}]}, ...groups.map(g=>({text:g.title,collapsed:true,items:g.items})),{text:'练习与资料',items:[{text:'模拟案例',link:'/cases/'},{text:'自测练习',link:'/quiz'},{text:'统计实验室',link:'/lab'},{text:'复盘模板',link:'/templates'},{text:'来源台账',link:'/sources'},{text:'更新记录',link:'/changes'}]}],
    search: {provider:'local',options:{miniSearch:{options:{tokenize:(text:string)=>text.toLowerCase().match(/[a-z0-9]+|[\u3400-\u9fff]/g)||[]},searchOptions:{prefix:true,fuzzy:0}},locales:{root:{translations:{button:{buttonText:'搜索知识',buttonAriaLabel:'搜索知识'},modal:{displayDetails:'显示详情',resetButtonTitle:'清除',backButtonTitle:'返回',noResultsText:'未找到结果',footer:{selectText:'选择',navigateText:'切换',closeText:'关闭'}}}}}}},
    socialLinks:[{icon:'github',link:'https://github.com/CS-wude/a-share-learning-notes'}],
    outline:{label:'本页内容',level:[2,3]}, docFooter:{prev:'上一篇',next:'下一篇'},lastUpdated:{text:'最近更新'},
    footer:{message:'原创教学笔记 · 无荐股与收益承诺 · 案例均标明性质',copyright:'文字 CC BY 4.0 · 代码 MIT · 第三方资料保留原许可'},
  },
  vite:{server:{host:'127.0.0.1'}},
})
