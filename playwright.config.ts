import {defineConfig} from '@playwright/test'
export default defineConfig({testDir:'./tests',fullyParallel:true,timeout:30000,use:{baseURL:process.env.SITE_URL||'http://127.0.0.1:4173/a-share-learning-notes/',headless:true},webServer:process.env.SITE_URL?undefined:{command:'npm run preview',url:'http://127.0.0.1:4173/a-share-learning-notes/',reuseExistingServer:true},reporter:'list'})
