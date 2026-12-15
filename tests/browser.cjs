const {chromium}=require('playwright'),assert=require('node:assert'),url=require('url');
(async()=>{
const b=await chromium.launch({channel:'chrome',args:['--disable-gpu']});
try{
let p=await b.newPage({viewport:{width:1440,height:980}});
p.on('pageerror',console.error);
await p.goto(url.pathToFileURL('Dashboard.html').href);
let cards=()=>p.locator('strong').allTextContents();
console.log(await cards());
assert.equal((await cards())[0],'$2,261,536.78');
assert.equal(await p.locator('circle').count(),48);
assert.equal(await p.locator('#products button').count(),10);
await p.screenshot({path:'docs/Dashboard.png',fullPage:true});
await p.locator('select').nth(1).selectOption('West');
assert.equal((await cards())[0],'$710,219.68');
await p.locator('circle').first().click();
assert.equal(await p.locator('circle').count(),31);
await p.locator('#products button').first().click();
assert(await p.locator('dialog').isVisible());
console.log('PASS')
}finally{await b.close()}
})()
