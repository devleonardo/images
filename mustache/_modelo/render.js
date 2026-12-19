const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync('/home/user/work/html/jobs.json'));const b=await chromium.launch();
for(const [n,w,h] of jobs){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});await p.goto('file:///home/user/work/html/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
await p.screenshot({path:'/home/user/work/out/'+n+'.jpg',type:'jpeg',quality:92});await p.close();}
await b.close();})();
