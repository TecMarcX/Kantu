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
const potencias=(a,b)=>igual(a,b,true);
const positivos=[['−10⁻²','-0.01'],['-10^3','-1000'],['-10e-1','-1'],['-10×10^3','-10000'],['2 × 10^3','2000'],['−3.25e-3','-13/4000'],['7,125·10⁻³','0,007125'],['10⁺³','1000'],['10^0','1'],['0e-999','0'],['10^-12','1/1000000000000'],['1.2312501E+4','12312,501'],['-0,5 x 10 ^ 3','-500'],['1,2*10⁻¹','3/25'],['−9e3','-9000'],['10⁹⁹⁹','100e997']];
const negativos=[['1e-500','0'],['1e6','100000'],['10⁻⁴','-10000'],['0/0','0'],['10^-1,5','1'],['1e1000','1'],['1e10e1','1'],['×10^3','1000'],['1+2 × 10²','300'],['1/2x10^2','50'],['10**2','100'],['10²+3','103'],['10+3','1000'],['2 × 10','20'],['12,4 x 3^1','37.2'],['e5','100000'],['100e','100']];
for(const [a,b] of positivos)assert(potencias(a,b)&&potencias(b,a),a);
for(const [a,b] of negativos)assert(!potencias(a,b),a);
let pruebas=40022+positivos.length*2+negativos.length;
for(let n=-24;n<=24;n++){
 const valor=n>=0?'47'+'0'.repeat(n):'47/1'+'0'.repeat(-n);
 for(const texto of ['4,7e'+(n+1),'47 × 10^'+n,'470*10^'+(n-1)]){
  assert(potencias(texto,valor)&&!potencias(texto,'0'),texto);
  pruebas+=2;
 }
}
console.log(pruebas,'comparaciones exactas verificadas.');
