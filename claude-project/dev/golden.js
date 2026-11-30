module.paths.push('/Users/somanchill/.npm/_npx/705bc6b22212b352/node_modules');
const { chromium } = require('playwright');
const fs=require('fs');
(async()=>{
  const b=await chromium.launch(); const p=await b.newPage();
  await p.goto('file://'+require('path').resolve(__dirname,'../../index.html')+''); await p.waitForTimeout(800);
  const snap=async(tag)=>{
    await p.evaluate(()=>runOptimization()); await p.waitForTimeout(100);
    await p.waitForFunction(()=>document.getElementById('runBtn').disabled===false,{timeout:120000});
    return await p.evaluate((tag)=>{
      const r=lastResult; const sys=x=>x&&({cost:x.avgCost,conc:x.avgConcCost,rough:x.avgRoughCost,status:x.status,penalty:x.penalty,
        concF:formulaPlain(x.conc.formula),concDm:formulaPlain(x.conc.formula,'dm'),roughF:x.roughLabel,
        details:x.details.map((d,i)=>({id:x.classes[i].id,st:d.status,tot:d.totalDm,c:d.concDm,r:d.roughDm,g:d.greenAsFed,cost:d.cost}))});
      const all=r.allResults;
      return {tag,best:sys(r.best),feasibleCount:all.filter(x=>x.avgCost!==undefined).length,
        topOverall:all.topOverall.slice(0,5).map(sys),topConc:all.topConcentrate.slice(0,3).map(sys),topRough:all.topRoughage.slice(0,3).map(sys),
        topInf:all.topInfeasible.slice(0,3).map(sys),
        classes:r.classes.map(c=>({id:c.id,dmi:c.dmi,me:c.me,cp:c.cp,rule:c.rule,adg:c.source&&c.source.adg})),
        diag:document.getElementById('diagnostics').textContent.slice(0,600),
        sens:[...document.querySelectorAll('#sensitivityTable tbody tr')].map(tr=>tr.textContent),
        status:document.getElementById('status').textContent};
    },tag);
  };
  const out={};
  const setv=(id,v)=>p.evaluate(([id,v])=>{const e=document.getElementById(id); if(e.type==='checkbox') e.checked=v; else e.value=v;},[id,v]);
  out.base=await snap('base');
  await setv('optMode','explore'); out.explore=await snap('explore'); await setv('optMode','fixed');
  await setv('concMode','grains'); await p.evaluate(()=>syncConcModeUI()); out.grains=await snap('grains'); await setv('concMode','compound'); await p.evaluate(()=>syncConcModeUI());
  await setv('includeRicePolish',true); await p.evaluate(()=>syncConcModeUI()); out.rice=await snap('rice'); await setv('includeRicePolish',false); await p.evaluate(()=>syncConcModeUI());
  await setv('lactationMode','milkEstimate'); await setv('milkTarget','1.8'); await setv('greenMaxKg','1.5'); await setv('lateGestConcG','300'); out.tight=await snap('tight');
  await setv('lactationMode','twinRow'); await setv('milkTarget','1.5'); await setv('greenMaxKg','2.5'); await setv('lateGestConcG','600');
  await setv('roughageMode','noMix'); out.nomix=await snap('nomix'); await setv('roughageMode','mixAllowed');
  out.base2=await snap('base2');
  // herd (auto feed)
  await p.evaluate(()=>hpRun()); await p.waitForTimeout(3000);
  out.herd=await p.evaluate(()=>{const {sim,yf,feed}=hpLast; return {label:feed.label,note:feed.note,
    years:sim.years.map((y,i)=>({end:y.end.total,adult:y.end.adultDoes,born:y.born,sold:y.soldHead,gAf:yf[i].gAf,rAf:yf[i].rAf,cost:yf[i].cost,me:feedMeGcal(hpLast.reqs,sim,y),cp:feedCpT(hpLast.reqs,sim,y),ing:yf[i].ing,over:yf[i].over})),
    comp:document.getElementById('hp_compTable').textContent.slice(0,800),
    cc:[...document.querySelectorAll('#cc_table tbody tr')].map(t=>t.textContent)}});
  await p.evaluate(()=>{document.getElementById('cc_source').value='herd'; renderCostCard();});
  out.herdCost=await p.evaluate(()=>[...document.querySelectorAll('#cc_table tbody tr')].map(t=>t.textContent));
  await p.evaluate(()=>gbRender()); await p.waitForTimeout(300);
  out.gb=await p.evaluate(()=>({sum:[...document.querySelectorAll('#gb_summary tbody tr')].map(t=>t.textContent),yrs:[...document.querySelectorAll('#gb_years tbody tr')].map(t=>t.textContent)}));
  await setv('hp_startMode','stable'); await p.evaluate(()=>hpRun()); await p.waitForTimeout(4000);
  out.herdStable=await p.evaluate(()=>hpLast.sim.years.map(y=>({end:y.end.total,born:y.born,sold:y.soldHead})));
  out.selfTest=await p.evaluate(()=>meshaSelfTest().filter(x=>!x.pass));
  fs.writeFileSync(process.argv[2],JSON.stringify(out,null,1)); await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
