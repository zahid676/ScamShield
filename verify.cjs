const fs=require('fs'),assert=require('assert')
const src=fs.readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0]
new Function(src)
const {rows,w,b,lr}=JSON.parse(src.slice(src.indexOf('=')+1,src.indexOf(';')))
const [score,baseline]=Function('w','b','lr',src.slice(src.indexOf('function baseline'),src.indexOf('function scan('))+';return [score,baseline]')(w,b,lr)
assert.equal(rows.length,1000)
for(const r of rows){
 assert(Math.abs(score(r[1])[0]-r[10])<1e-9,r[0])
 assert(Math.abs(baseline(r[1])[0]-r[6])<1e-9)
}
assert.equal(score('1234')[0],null)
for(let i=1;i<100;i++)for(let j of [6,7,8,9]){
 const sub=rows.filter(r=>j==6?r[5]:true)
 const cm=[0,0,0,0]
 sub.forEach(r=>cm[r[2]*2+Number(r[j]>=i/100)]++)
 assert.equal(cm.reduce((a,b)=>a+b),j==6?203:1000)
 if(i==50)assert.deepEqual(cm,[[116,0,0,87],[358,237,11,394],[538,57,38,367],[587,8,26,379]][j-6])
}
console.log('Both scoring engines matched 1000 Python predictions each. All four confusion matrices passed.')
