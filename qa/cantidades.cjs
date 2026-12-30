// Operaciones equivalentes en la escritura peruana, sin redondeo silencioso.
const fs=require('fs'),assert=require('node:assert');
const fuente=fs.readFileSync('web/app/04-assessment.js','utf8').split('function coincideRespuesta')[0];
const igual=require('vm').runInNewContext(fuente+'\nmismoNumero');
for(const [a,b] of [['−10,50','-10.5'],['1 200 345','1200345'],['2/-4','− 0,5'.replace(' ','')],['1/3','2/6'],['-0','0'],['0,005','1/200'],['1,2/2,4','0,50'],['1\u202f001,02','1001.02'],['5⁄8','0.625']])assert(igual(a,b),a);
for(const [a,b] of [['7 7','77'],['0/0','0'],['1/00','1'],['1,200','1200'],['1/3','0,333333333'],['1/1000000000','0'],['02.1.5','2'],['10','102'],['+','0'],['.','0'],['-4/5','4/5'],['1e6','1000000'],['000 000 0','0']])assert(!igual(a,b),a);
for(let i=1;i<=20000;i++){
 const a=(i*4503)%600017-325441,b=1+(i*13)%367,c=1+i%1003;
 assert(igual(a+'/'+b,(a*c)+'/'+(b*c)));
 assert(!igual(a+'/'+b,(a*c+1)+'/'+(b*c)));
}
console.log('40 022 comparaciones exactas verificadas.');
