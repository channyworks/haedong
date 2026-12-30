// Runs repository UI code against a minimal DOM test double. No browser or network.
const assert = require('node:assert/strict');
const path = require('node:path');
const dir = path.resolve(process.argv[2] || '.', 'scenario-preview');
const delta = require('./Haedong-A3.json');
class Element {
  constructor(tag) {
    this.tag=tag; this.children=[]; this.events={}; this.style={setProperty(){}};
    this.validity={valid:true};
  }
  append(...args){ this.children.push(...args); }
  replaceChildren(...args){ this.children=args; }
  setAttribute(key,value){ this[key]=value; }
  addEventListener(name,fn){ this.events[name]=fn; }
  add(item){ this.append(item); }
  child(tag){ const el=new Element(tag); this.append(el); return el; }
  createTHead(){return this.child('thead');}
  createTBody(){return this.child('tbody');}
  insertRow(){return this.child('tr');}
  showModal(){this.open=true;}
  all(){return [this,...this.children.flatMap(x=>typeof x==="string"?[]:x.all())];}
  enter(value){this.value=String(value); this.events.input();}
}
const view = new Element('section');
global.window={};
global.document={body:new Element('body'), getElementById:()=>view,
  createElement:tag=>new Element(tag),querySelector:()=>null};
global.Option=class extends Element {
  constructor(label,value){super('option'); this.textContent=label; this.value=value;}
};
global.matchMedia=()=>({matches:false});
for(const file of ['data.js','history-data.js','history.js']) require(path.join(dir,file));
const {people,sites}=window.haedong;
const {characters}=window.haedongHistoryData;
for (const p of characters){
  if(p.legacy_id) assert(people.some(x=>x[0]===p.legacy_id));
  if(p.legacy_site) assert(sites.some(x=>x[0]===p.legacy_site));
}
window.haedongHistory.render('people');
const nodes=view.all();
const q=nodes.find(e=>e.type==='search'), y=nodes.find(e=>e.type==='number');
const list=nodes.find(e=>e.className==='history-roster');
assert.equal(list.children.length,202);
for(const p of delta) {
  assert.deepEqual(characters.find(x=>x.person_id===p.person_id),p);
  for (const term of [p.name_original,...p.aliases,p.name_ko]){
    q.enter(term);
    assert.deepEqual(list.children.map(e=>e.textContent),[p.name_ko]);
  }
  list.children[0].events.click();
  const dialog=document.body.children.at(-1);
  assert(dialog.open);
  const fields=dialog.all();
  assert.deepEqual(fields.filter(e=>e.tag==='a').map(x=>x.href),p.sources.map(s=>s.url));
  assert(fields.some(e=>e.textContent==='능력치 설계 대기'));
  assert.deepEqual(fields.filter(e=>e.tag==='td').map(e=>e.textContent),Array(5).fill('미확인'));
  for(let year=644;year<=671;year++){
    y.enter(year);
    assert.equal(list.children.filter(e=>e.tag==='button').length,Number(p.availability.some(([start,end])=>start<=year&&year<=end)),p.name_ko+' '+year);
  }
  y.enter('');
}
for(const name of ['신성','사택지적']){q.enter(name);assert.equal(list.children.filter(e=>e.tag==='button').length,0);}
console.log('PASS | DOM test double: 3 dialogs, 10 source links, 84 year checks, 2 exclusions, legacy IDs and sites');

// The optional patch must change only the three requested search results.
const supplement = process.argv.includes('--supplement');
const selects = nodes.filter(e => e.tag === 'select');
const [faction, basis, , grade] = selects;
q.enter('');
grade.enter('A');
assert.equal(list.children.length,48);
const results = () => list.children.filter(e => e.tag === 'button').map(e => e.textContent);
for (const [name, expected] of [
  ['김유신', supplement ? [645,647,660,662] : [645,660]],
  ['김흠순', supplement ? [660,669] : [660]],
]) {
  q.enter(name);
  for (let year=644; year<=671; year++) {
    y.enter(year);
    assert.deepEqual(results(),expected.includes(year) ? [name] : [],name+' '+year);
  }
}
for (const [year, first, other] of [[647,'의직','김유신'],[662,'김양도','김유신'],[669,'김양도','김흠순']]) {
  q.enter('');
  y.enter(year);
  assert(results().includes(first));
  assert.equal(results().includes(other),supplement,other+' '+year);
  faction.enter('sil');
  basis.enter('service');
  assert.equal(results().includes(other),supplement,other+' service '+year);
  faction.enter('');
  basis.enter('origin');
}
console.log('PASS | '+(supplement ? 'supplement' : 'base')+' | 56 year checks, 3 pairs, 3 affiliation filters');
