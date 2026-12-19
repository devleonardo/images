const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///home/user/work/reel/reel.html');await p.evaluate(()=>document.fonts.ready);
const D=16,F=30;for(let i=0;i<D*F;i++){await p.evaluate(t=>render(t),i/F);await p.screenshot({path:`/home/user/work/reel/frames/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});}
await b.close();})();
