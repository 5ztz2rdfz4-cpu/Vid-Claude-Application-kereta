const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1088,height:1446}});
for(const n of process.argv.slice(2)){await p.goto('file:///tmp/claude-0/c34/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const w=await p.evaluate(()=>[...document.querySelectorAll('.t')].map(e=>Math.round(e.getBoundingClientRect().width)));console.log(n,w,await p.evaluate(()=>document.fonts.check('900 italic 40px Montserrat')));
await p.screenshot({path:'/tmp/claude-0/c34/'+n+'_raw.png'});}
await b.close();})();
