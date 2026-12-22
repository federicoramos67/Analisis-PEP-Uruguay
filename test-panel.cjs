const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict')
const html=fs.readFileSync('index.html','utf8')
class El{
 constructor(){this.children=[];this.value='';this.style={}}
 append(...a){this.children.push(...a)}
 replaceChildren(){this.children=[]}
 insertRow(){const e=new El();this.append(e);return e}
 insertCell(){return this.insertRow()}
}
const el=Object.fromEntries([...html.matchAll(/id="(\w+)"/g)].map(m=>[m[1],new El()]))
el.threshold.value='4'
const document={getElementById:k=>el[k],createElement:()=>new El()}
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document})
assert.equal(el.list.children.length,10)
el.more.onclick();assert.equal(el.list.children.length,124)
el.query.value='mtss';el.query.oninput();assert.equal(el.list.children.length,2)
el.merge.checked=true;el.merge.onchange();assert.equal(el.list.children.length,1)
assert.equal(el.list.children[0].children[2].textContent,'18')
el.threshold.value='5';el.threshold.onchange();assert.equal(el.lab.children[0].children[0].textContent,'7')
console.log('OK: 10 / 124 / MTSS 2 -> 1 / 18 / 7')
