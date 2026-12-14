// Normalizes chart (SVG) text to a fixed on-screen size, then reports fit and row alignment.
const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const dir=process.argv[2]; const write=process.argv[3]!=='check';
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const f of fs.readdirSync(dir).filter(f=>/^(Main|S\d\d).*\.html$/.test(f)).sort()){
  await p.goto('file://'+dir+'/'+f);await p.evaluate(()=>document.fonts.ready);
  if(write) await p.evaluate(()=>{for(let i=0;i<3;i++){document.querySelectorAll('main section *').forEach(e=>{if(e.closest('svg'))return;const d=e.scrollWidth-e.clientWidth;if(d>2&&e.clientWidth>0&&getComputedStyle(e).overflowX!=='visible'){const sec=e.closest('main > div > section');if(sec){sec.style.flexBasis=Math.ceil(sec.getBoundingClientRect().width+d+2)+'px';sec.style.flexShrink='0'}}})}});
  const r=await p.evaluate((write)=>{
    const scales=[];
    document.querySelectorAll('main svg').forEach(s=>{const vb=s.viewBox.baseVal;if(!vb||!vb.width)return;const w=s.getBoundingClientRect().width;if(w<100)return;const k=w/vb.width;scales.push(+k.toFixed(2));
      if(write)s.querySelectorAll('text').forEach(t=>{const fs=parseFloat(t.getAttribute('font-size')||'12');const target=fs<=12?12:fs<=14?13:fs;t.setAttribute('font-size',(target/k).toFixed(1))})});
    const m=document.querySelector('main');const mb=m.getBoundingClientRect();
    const rows=[...m.children].slice(2).map(row=>{const ss=[...row.children].filter(c=>c.tagName==='SECTION');const bs=ss.map(c=>Math.round(c.getBoundingClientRect().bottom));return bs.join('/')});
    const last=m.lastElementChild.getBoundingClientRect();
    const sizes={};document.querySelectorAll('main *').forEach(e=>{if(e.closest('svg'))return;if([...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim())){const z=getComputedStyle(e).fontSize;sizes[z]=(sizes[z]||0)+1}});
    return {docH:document.documentElement.scrollHeight,docW:document.documentElement.scrollWidth,lastBottom:Math.round(last.bottom),rows,scales,sizes:Object.keys(sizes).sort((a,b)=>parseFloat(a)-parseFloat(b)).join(' ')}
  },write);
  console.log(f.padEnd(26),JSON.stringify(r));
  if(write){const html='<!doctype html>\n'+await p.evaluate(()=>document.documentElement.outerHTML);fs.writeFileSync(dir+'/'+f,html)}
}
await b.close()})();
