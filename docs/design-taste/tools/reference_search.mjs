// Minimal deterministic bilingual tag search. This is a development prototype, not semantic retrieval.
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';
const read = p => JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
export const cases = read('../cases/real-world.json');
export function searchReferences(cases,query,surface="any",limit=3,includeDiscovery=false){
 if(!Number.isInteger(limit)||limit<1||limit>20) throw new Error("limit must be 1..20");
 const norm=s=>String(s).normalize("NFKC").toLowerCase().trim();
 const terms=[...new Set(norm(query).split(/[\s,，;；/]+/u).filter(Boolean))];
 if(!terms.length)return [];
 const eligible=cases.filter(c=>(surface==="any"||c.surface===surface||c.surface==="any")&&(includeDiscovery||c.kind!=="discovery-source"));
 const score=c=>terms.reduce((total,t)=>total+(c.tags.some(x=>norm(x)===t)?4:c.tags.some(x=>norm(x).includes(t))?2:norm(c.title).includes(t)?1:0),0);
 return eligible.map(c=>({c,score:score(c)})).filter(x=>x.score>0).sort((a,b)=>b.score-a.score||a.c.id.localeCompare(b.c.id)).slice(0,limit).map(x=>({...x.c,score:x.score}));
}
export function evaluate(cases,evals,searchReferences){
 return evals.map(e=>{const actual=searchReferences(cases,e.query,e.surface,3,e.include_discovery).map(x=>x.id);const hit=e.relevant.length?e.relevant.every(id=>actual.includes(id)):actual.length===0;return {id:e.id,actual,expected:e.relevant,pass:hit}});
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const args=process.argv.slice(2);
 if(args[0]==='--test'){
  const result=evaluate(cases,read('../benchmarks/reference-retrieval-cases.json'),searchReferences);
  console.log(JSON.stringify(result,null,2));
  if(!result.every(x=>x.pass))process.exitCode=1;
 }else{
  const [query='',surface='any',limit='3']=args;
  console.log(JSON.stringify(searchReferences(cases,query,surface,Number(limit),args.includes('--discovery')),null,2));
 }
}
