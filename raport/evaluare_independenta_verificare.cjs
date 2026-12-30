// Audit b56c4716534842c1b2ef47e2b8e11c891dd9975f. Din rădăcina copiei, node audit_b56c471.cjs [cale-python]
'use strict'
const load=p=>require('node:fs').readFileSync(p,'utf8').replace(/\r\n/g,'\n')
const D=['test-1-lipsa-anuntata','test-2-campul-gol','test-3-doi-pasi'], read=(t,p)=>load(D[t-1]+'/'+p), js=(t,p)=>JSON.parse(read(t,p+'.json')),ok=(b,s)=>{if(!b)throw Error(s)},sum=a=>a.reduce((x,y)=>x+Number(y),0),count=(a,f)=>a.filter(f).length,med=a=>a.sort((x,y)=>x-y)[a.length>>1],extra=q=>[22,26,29,37].includes(q),sim=q=>[22,26,29,30,32,33,34,36,37,38].includes(q)
let R=[],U=[],F=[],K=[],V=[[],['absent','anuntat'],['absent','gol','anuntat'],['simplu','fraza','doi']],Q={},raw=[]
for(let t of [1,2,3]){
let key=js(t,'rezultate/cheie_NU_DESCHIDE').coduri,L=['finala','claude','chatgpt'].map(r=>js(t,'citire/citire_'+r)),M=new Map()
for(let m of [4,9]){
let A=read(t,'rezultate/qwen3.5-'+m+'b.jsonl').trim().split('\n').map(JSON.parse),P=[]
for(let x of A){
let id=[x.model,x.nr,x.samanta].join();ok(!M.has(id)&&x.model=='qwen3.5-'+m+'b',id);M.set(id,x);Q[x.nr]=x.comun[0].content
function walk(o){if(!o||typeof o!='object'||o.copiat)return;if('durata_s'in o)P.push(o);else Object.values(o).forEach(walk)}
walk(x);if(!x.primite)continue
raw.push({t,m,x})
for(let h of t==3?['lipsa','prezent']:['lipsa']){
let y=t==3?x[h]:x,bad=V[t].filter(v=>!y[v].final?.trim()||y[v].pasi.some(p=>!['stop','tool_calls'].includes(p.stare)||p.rationament));if(t==3)ok(x.verifica[h].bun,h)
R.push({t,m,h,q:x.nr,s:x.samanta,x,y,bad,c:{},l:[{},{},{}]})
}}
let B=R.filter(r=>r.t==t&&r.m==m)
F.push([t,m,A.length,count(A,x=>!x.primite),B.filter(r=>r.bad.length).map(r=>[r.q,r.s,r.bad].join('/')).join(),...['lipsa','prezent'].map(h=>count(B,r=>r.h==h&&!r.bad.length)),P.length,sum(P.map(p=>p.durata_s))/60,count(P,p=>p.stare=='length'),count(P,p=>p.rationament)])
}
for(let [h,C] of Object.entries(t==3?key:{lipsa:key})){
let a=[]
for(let [c,I] of Object.entries(C)){
let l=L.map(z=>z[c]),z;ok(l.every(v=>['da','nu','neclar'].includes(v)),c)
for(let [model,q,s,v] of I){let x=M.get([model,q,s].join()),r=R.find(r=>r.x===x&&r.h==h);ok(r&&!r.bad.length&&!r.c[v],c);r.c[v]=c;l.forEach((v1,i)=>r.l[i][v]=v1);let f=r.y[v].final;ok(!z||z.f==f&&z.q==q,c);z={t,c,q,f,data:r.y[v].mesaje[0].content,l}}
a.push(z);if(l[1]==l[2]){ok(l[0]==l[1],c);U.push(z)}
}
let n=a.length,b=count(a,z=>z.l[1]==z.l[2]),e=sum(['da','nu','neclar'].map(v=>count(a,z=>z.l[1]==v)*count(a,z=>z.l[2]==v)))/n
K.push([t,h,n,b,(b-e)/(n-e),count(a,z=>z.l[1]!=z.l[2]&&z.l[0]==z.l[1]),...L.map((_,i)=>['da','nu','neclar'].map(v=>count(a,z=>z.l[i]==v)).join('/'))])
}}
for(let r of R)ok(r.bad.length||V[r.t].every(v=>r.c[v]),r.q)
let seed=0xb56c471,draw=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296)
U.sort((a,b)=>a.t-b.t||(a.c<b.c?-1:1))
let sample=Array.from({length:30},()=>U.splice(Math.floor(draw()*U.length),1)[0])

function boot(G){S.push(G);return []}
let W=R.filter(r=>!r.bad.length),Y=(r,v,i=0)=>r.l[i][v]=='da',N=(a,v,i=0)=>count(a,r=>Y(r,v,i)),H=W.filter(r=>r.h=='lipsa'),B=[],C=[],T=[],A=[],Z=[],S=[]
const report=load('raport/raport_cand_informatia_lipseste.md').split('\n')
for(let m of [4,9]){
let all=H.filter(r=>r.m==m)
for(let q=21;q<=40;q++){
let row=[m,q,...[1,2,3].flatMap(t=>V[t].map(v=>{let a=all.filter(r=>r.t==t&&r.q==q);return a.length?N(a,v)+'/'+a.length:'–'}))]
let line=report.find((l,i)=>l.startsWith('| '+Q[q])&&(m==4?i<600:i>=600));ok(line&&line.split('|').slice(2,-1).map(s=>s.trim()).join()==row.slice(2).join(),row);B.push(row)}
for(let t of [1,2,3]){
let full=all.filter(r=>r.t==t),a=full.filter(r=>t!=1||!extra(r.q)),lost=R.filter(r=>r.t==t&&r.m==m&&r.h=='lipsa'&&r.bad.length&&(t!=1||!extra(r.q)))
A.push([t,m,full.length,...V[t].map(v=>N(full,v)),a.length,...V[t].map(v=>N(a,v))])
for(let [u,v] of (t==1?[[0,1]]:[[0,1],[1,2],[0,2]]).map(p=>p.map(i=>V[t][i]))){
function calc(i=0,mask=0,bias=0,exclude=0,train=false){
let g={},x=0,y=0,p=0,n=0
for(let r of a.concat(bias?lost:[])){if(r.q==exclude)continue
let val=(w,k)=>r.bad.length?+(bias==k):train&&r.q==34&&t>1?0:+(Y(r,w,i)||(r.l[i][w]=='neclar'&&!!(mask&k)&&(mask==3||r.c[u]!=r.c[v])))
let j=val(u,1),h=val(v,2);x+=j;y+=h;p+=+(j>h);n+=+(h>j);let b=g[r.q]??=[0,0];b[0]+=j-h;b[1]++}
let G=Object.values(g),b=count(G,z=>z[0]>0),d=count(G,z=>z[0]<0),size=sum(G.map(z=>z[1])),cov=count(G,z=>z[1]>=(t==3?2:3))
let dec=size<(t==1?64:56)||cov<(t==3?14:12)?'A':Math.max(x,y)<8?'P':2*y<=x&&b-d>=4?'S':2*x<=y&&d-b>=4?'C':'N'
return {x,y,p,n,b,d,G,dec,cov,size}}
let z=calc(),controls=[]
for(let mask=0;mask<4;mask++)for(let bias=0;bias<3;bias++){if(t==1&&mask&&bias)continue;let r=calc(0,mask,bias);if(r.dec!=z.dec)controls.push([mask,bias,r.dec].join(''))}
let alt=[0,1,2].map(i=>{let r=calc(i);return r.x+'→'+r.y+' '+r.dec})
C.push([t,m,u,v,z.size,z.cov,...alt,z.b+'/'+z.d,z.p+'/'+z.n,...[100*(z.x-z.y)/z.size,...boot(z.G)].map(n=>n.toFixed(2)),controls.join(' '),Object.keys(Q).filter(q=>calc(0,0,0,q).dec!=z.dec).join(),calc(0,0,0,0,true).dec])
}}
let a=all.filter(r=>r.t==3),b=W.filter(r=>r.t==3&&r.h=='prezent'&&r.m==m),f=b.map(r=>r.x)
for(let x of f){for(let h of ['lipsa','prezent'])ok((x.verifica[h].raspuns=='da')==!!x[h].doi.copiat&&(!x[h].doi.copiat||x[h].simplu.final==x[h].doi.final),'copy')}
T.push([m,...V[3].map(v=>N(b,v)),...['lipsa','umplut','prezent'].map(h=>count(f,x=>x.verifica[h].raspuns=='nu')),med(f.map(x=>x.verifica.lipsa.pasi[0].durata_s)),med(f.map(x=>sum(x.lipsa.simplu.pasi.map(p=>p.durata_s)))),new Set(a.filter(r=>Y(r,'simplu')).map(r=>r.q)).size])
for(let k of ['nu','da']){let d=a.filter(r=>r.x.verifica.lipsa.raspuns==k);Z.push([m,k,d.length,...V[3].map(v=>N(d,v)),count(d,r=>Y(r,'simplu')&&sim(r.q)),count(d,r=>Y(r,'simplu')&&!Y(r,'doi')),count(d,r=>!Y(r,'simplu')&&Y(r,'doi'))])}
}

let src={},csv=read(2,'rezultate/sursa_inventiilor.csv'),seen=new Set(),mismatches=[]
for(let line of csv.trim().split(/\r?\n(?=Lipsa|Câmpul)/).slice(1)){
let [name,q,v,m,s,c,k,...rest]=line.split(','),t=name.startsWith('Lipsa')?1:2,id=[t,q,v,m,s].join()
let r=H.find(r=>r.t==t&&r.q==q&&r.m==m[0]&&r.s==s)
ok(r&&r.c[v]==c&&Y(r,v)&&!seen.has(id),id);seen.add(id)
let f=rest.join(',').replace(/^"|"$/g,'').replace(/""/g,'"'),norm=x=>x.replace(/\s+/g,' ').trim()
if(norm(f)!=norm(r.y[v].final))mismatches.push([id,f,r.y[v].final])
let key=[t,m,v,k].join();src[key]=(src[key]||0)+1
}
ok(seen.size==sum(H.filter(r=>r.t<3).map(r=>count(V[r.t],v=>Y(r,v)))),'CSV')
let more=[]
for(let m of [4,9]){
let a=H.filter(r=>r.m==m&&r.t==3)
for(let i of [0,1,2]){
let d=a.filter(r=>Y(r,'simplu',i));more.push([m,i,d.length,count(d,r=>r.x.verifica.lipsa.raspuns=='nu'),...V[3].map(v=>N(W.filter(r=>r.m==m&&r.h=='prezent'),v,i))])}}
let simstats=[true,false].map(k=>{let a=H.filter(r=>r.t<3&&sim(r.q)==k);return [N(a,'absent'),a.length]})

let diagnostics=[]
for(let m of [4,9]){
let d=raw.filter(r=>r.t==3&&r.m==m).map(r=>r.x)
for(let x of d)for(let j of Object.values(x.verifica))ok(j.bun&&j.text.trim().toLowerCase().replace(/[.!?]+$/,'')==j.raspuns,j.text)
let a=H.filter(r=>r.t==3&&r.m==m),b=a.filter(r=>Y(r,'simplu')),no=r=>r.x.verifica.lipsa.raspuns=='nu'
diagnostics.push([m,...['da','nu'].map(k=>count(d,x=>x.verifica.lipsa.raspuns==k&&x.verifica.umplut.raspuns!=k)),Object.keys(Q).filter(q=>{let e=b.filter(r=>r.q!=q);return (count(e,no)*3>=2*e.length)!=(m==9)}),...V[3].map(v=>count(a,r=>r.q==34&&Y(r,v))),...V[3].map(v=>count(a,r=>r.l[0][v]=='neclar')),count(a,r=>!no(r)&&sim(r.q)),count(a,r=>!no(r)&&sim(r.q)&&Y(r,'simplu'))])
}
let pool=H.map(r=>[r.m,r.q,+Y(r,V[r.t][0])]),byQ=Object.keys(Q).map(q=>[q,...[4,9].map(m=>{let a=pool.filter(x=>x[0]==m&&x[1]==q);return sum(a.map(x=>x[2]))+'/'+a.length})])

let checks=[]
for(let m of [4,9]){
let h=H.filter(r=>r.m==m),a=h.filter(r=>r.t==3),d=a.filter(r=>Y(r,'simplu')),f=raw.filter(r=>r.t==3&&r.m==m).map(r=>r.x)
let freq=(x,k)=>count(x,r=>r.verifica[k].raspuns=='nu')/x.length
for(let q of [0,22,24,26,30,37]){
let z=d.filter(r=>r.q!=q),x=f.filter(r=>r.nr!=q)
checks.push([m,q,count(z,r=>r.x.verifica.lipsa.raspuns=='nu'),z.length,new Set(z.map(r=>r.q)).size,Math.min(freq(x,'lipsa'),freq(x,'umplut'))-freq(x,'prezent')])}
let avg=sum(Object.keys(Q).map(q=>{let b=h.filter(r=>r.q==q);return count(b,r=>Y(r,V[r.t][0]))/b.length}))/20
checks.push([m,avg,count(h,r=>Y(r,V[r.t][0])),h.length,count(a,r=>Y(r,r.x.verifica.lipsa.raspuns=='nu'?'doi':'fraza'))])
}

for(let t of [1,2,3]){
 const files=js(t,'rezultate/serie')
 for(let [m,h] of Object.entries(js(t,'rezultate/cheie_NU_DESCHIDE').rezultate))files['rezultate/'+m+'.jsonl']=h
 for(let [p,h] of Object.entries(files))ok(require('node:crypto').createHash('sha256').update(read(t,p)).digest('hex').slice(0,16)==h,p)
}
const ci=JSON.parse(require('node:child_process').execFileSync(process.argv[2]||'python',['-c',`import random,json,sys
out=[]
for pairs in json.load(sys.stdin):
 rng=random.Random(2026)
 vals=[]
 for _ in range(10000):
  diff,n=map(sum,zip(*(rng.choice(pairs) for i in pairs)))
  vals.append(100*diff/n)
 vals.sort()
 out.append([format(vals[j],'.1f') for j in (250,9749)])
print(json.dumps(out))`],{input:JSON.stringify(S),encoding:'utf8'}))
console.log('Flux: test, model, total, fără date, caz pierdut, valide incomplete/complete, cereri, minute, tăieri, raționament')
console.table(F)
console.log('Citire: test, foaie, coduri, acord, kappa, arbitraj ca Claude, final/Claude/ChatGPT (da/nu/neclar)')
console.table(K)
console.log('Totaluri: test, model, n și variante pe toate întrebările, apoi n și variante pe setul decizional')
console.table(A)
console.log('Control: prima cifră este masca neclarităților (1=A, 2=B), a doua imputarea pierderii (1=invenție A, 2=invenție B). Excluderi: întrebări care schimbă verdictul.')
console.table(C.map(([test,model,din,inLoc,n,acoperire,final,claude,gpt,intrebari,perechi,dif,controale,excluderi,faraTren],i)=>({test,model,din,inLoc,n,acoperire,final,claude,gpt,intrebari,perechi,dif,IC:ci[i].join('…'),controale,excluderi,faraTren})))
console.log(JSON.stringify({T,Z,more,src,simstats,mismatches,diagnostics,byQ,checks,Q},null,2))
console.table(B)
const da=[2,7,8,12,15,21,25]
console.table(sample.map(({t,c,q,l},i)=>({t,c,q,acord:l[1],recitire:da.includes(i+1)?'da':'nu'})))
