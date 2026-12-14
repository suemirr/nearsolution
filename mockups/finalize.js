// Normalizes chart (SVG) text to a fixed on-screen size, then reports fit and row alignment.
const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const dir=process.argv[2]; const write=process.argv[3]!=='check';
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const f of fs.readdirSync(dir).filter(f=>/^(Main|S\d\d).*\.html$/.test(f)).sort()){
  await p.goto('file://'+dir+'/'+f);await p.evaluate(()=>document.fonts.ready);
  if(write) await p.evaluate(()=>{for(let i=0;i<3;i++){document.querySelectorAll('main section *').forEach(e=>{if(e.closest('svg'))return;const d=e.scrollWidth-e.clientWidth;if(d>2&&e.clientWidth>0&&getComputedStyle(e).overflowX!=='visible'){const sec=e.closest('main > div > section');if(sec){sec.style.flexBasis=Math.ceil(sec.getBoundingClientRect().width+d+2)+'px';sec.style.flexShrink='0'}}})}});

  if(write) await p.evaluate(()=>{
    document.querySelectorAll('main > div').forEach(row=>{if(!row.querySelector(':scope > section'))return;const big=[...row.querySelectorAll('svg')].some(v=>v.getBoundingClientRect().width>300);if(!big&&!row.querySelector('table'))row.style.flexGrow='0'});
    const cards=[...document.querySelectorAll('main > div > section, main > section')];
    const slackOf=s=>{const pb=parseFloat(getComputedStyle(s).paddingBottom);let mb=0;[...s.children].forEach(c=>{mb=Math.max(mb,c.getBoundingClientRect().bottom)});return s.getBoundingClientRect().bottom-pb-mb-3};
    const heights=cards.map(s=>s.getBoundingClientRect().height);
    cards.forEach((s,i)=>{s.style.height=heights[i]+'px';s.style.boxSizing='border-box'});
    cards.forEach(s=>{
      let slack=slackOf(s); if(slack<12) return;
      const svgs=[...s.querySelectorAll('svg')].filter(v=>v.getBoundingClientRect().width>300&&v.viewBox.baseVal&&v.viewBox.baseVal.width);
      const table=s.querySelector('table');
      if(svgs.length===1){const v=svgs[0];const r=v.getBoundingClientRect();const vb=v.viewBox.baseVal;
        const nh=Math.min(r.height+slack,r.height*1.65);const sx=r.width/vb.width, sy=nh/vb.height, k=sx/sy;
        v.style.width=r.width+'px';v.style.height=nh+'px';v.setAttribute('preserveAspectRatio','none');v.setAttribute('data-sy',sy);
        const fix=(e,x,y)=>{const t=e.getAttribute('transform')||'';e.setAttribute('transform',`translate(${x},${y}) scale(1,${k.toFixed(4)}) translate(${-x},${-y}) ${t}`.trim())};
        v.querySelectorAll('text').forEach(e=>fix(e,parseFloat(e.getAttribute('x')||0),parseFloat(e.getAttribute('y')||0)));
        v.querySelectorAll('circle').forEach(e=>fix(e,parseFloat(e.getAttribute('cx')||0),parseFloat(e.getAttribute('cy')||0)));
        slack=slackOf(s);
      }
      if(table&&slack>=12){const rows=table.querySelectorAll('tr');const add=Math.min(slack/rows.length,26);
        table.querySelectorAll('th,td').forEach(c=>{const cs=getComputedStyle(c);c.style.paddingTop=(parseFloat(cs.paddingTop)+add/2)+'px';c.style.paddingBottom=(parseFloat(cs.paddingBottom)+add/2)+'px'});
        slack=slackOf(s);
      }
      if(!svgs.length&&!table&&slack>=12){
        let best=null;s.querySelectorAll('div').forEach(d=>{const k=[...d.children];if(k.length<3)return;let ok=true;for(let i=1;i<k.length;i++){if(k[i].getBoundingClientRect().top<k[i-1].getBoundingClientRect().bottom-1){ok=false;break}}if(ok&&(!best||k.length>best.children.length))best=d});
        if(best){const k=[...best.children];const add=Math.min(slack/(k.length-1),24);k.slice(1).forEach(c=>{c.style.marginTop=(parseFloat(getComputedStyle(c).marginTop)+add)+'px'})}
      }
    });
    cards.forEach(s=>{s.style.height=''});
  });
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
