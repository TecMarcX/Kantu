// Animaciones didácticas originales de Kantu. No usa pista de sonido.
const {createCanvas,GlobalFonts,loadImage}=require('@napi-rs/canvas'),fs=require('fs'),cp=require('child_process'),{once}=require('events');
const path=require('path');
process.chdir(path.resolve(__dirname,'..'));
GlobalFonts.registerFromPath('tmp/pdf/B.ttf','KantuHeading');
GlobalFonts.registerFromPath('tmp/pdf/K.ttf','KantuBody');
const W=960,H=540,FPS=15,seconds=7;
const canvas=createCanvas(W,H),ctx=canvas.getContext('2d');
const ink='#133340',light='#F0F7F8',white='#fff',b='#2361AF',m='#087663',r='#ce4537',g='#ffba3f',p='#6d4eaa';
const clamp=v=>Math.min(1,Math.max(0,v)),ease=x=>1-(1-clamp(x))**3;
function box(x,y,w,h,color=white,rad=15){ctx.beginPath();ctx.roundRect(x,y,w,h,rad);ctx.fillStyle=color;ctx.fill()}
function circle(x,y,sz,color){ctx.beginPath();ctx.arc(x,y,Math.max(.1,sz),0,Math.PI*2);ctx.fillStyle=color;ctx.fill()}
function text(x,y,t,size,color=ink,head=true,mw=860,align='center'){
 ctx.textBaseline='middle';ctx.textAlign=align;ctx.fillStyle=color;ctx.font=size+'px '+(head?'KantuHeading':'KantuBody')+', "DejaVu Sans"';ctx.fillText(String(t),x,y,mw);
}
function multi(y,t,size=27,mw=826,lines=2,color=white){
 const words=t.split(' ');let a=[];
 do{
 ctx.font=size+'px KantuBody';a=[''];
 for(const w of words){const line=(a[a.length-1]+' '+w).trim();if(ctx.measureText(line).width>mw)a.push(w);else a[a.length-1]=line;}
 if(a.length<=lines)break;size--;
 }while(size>15);
 a.forEach((a1,i)=>text(480,y+(i-(a.length-1)/2)*(size*1.22),a1,size,color,false,mw))
}
function segment(x,y,r,c,ang,final){
 ctx.fillStyle=c;ctx.beginPath();ctx.moveTo(x,y);ctx.arc(x,y,r,ang,final);ctx.closePath();ctx.fill();ctx.strokeStyle=white;ctx.lineWidth=4;ctx.stroke()
}
function bullet(x,y,rad,c){
 circle(x,y+rad*.12,rad,'#1739441D');circle(x,y,rad,c);circle(x-rad*.36,y-rad*.36,rad*.18,'#ffffffa0')
}
function arrow(x1,y1,x2,y2,c=b,w=6){
 ctx.lineCap='round';ctx.strokeStyle=c;ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();
 let a=Math.atan2(y2-y1,x2-x1);
 for(let m of [-1,1]){ctx.beginPath();ctx.moveTo(x2,y2);ctx.lineTo(x2-15*Math.cos(a+m*.7),y2-15*Math.sin(a+m*.7));ctx.stroke()}
}
const animarSecundaria=require('./videos_secundaria.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarMovimiento=require('./videos_movimiento.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarRondas=require('./videos_rondas.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarTablas=require('./videos_tablas.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarFeria=require('./videos_feria.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarArteVisual=require('./videos_arte.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarLectura=require('./videos_lectura.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarMatematicaTres=require('./videos_matematica_tres.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarModelos=require('./videos_modelos.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarExperimentos=require('./videos_experimentos.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarCienciaTres=require('./videos_ciencia_tres.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarMatematicaCuatro=require('./videos_matematica_cuatro.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarCienciaCuatro=require('./videos_ciencia_cuatro.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarVariosCuatro=require('./videos_varios_cuatro.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarMatematicaCinco=require('./videos_matematica_cinco.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const animarHistoria=require('./videos_historia.cjs')({ctx,recta:arrow,bloque:box,circulo:circle,rotulo:text,luz:clamp,entrada:ease,tinta:ink,verde:m,azul:b,rojo:r,ocre:g,violeta:p,blanco:white});
const obrasDeArchivo=new Map(JSON.parse(fs.readFileSync('content/peru/atlas.json','utf8')).map(item=>[item.id,item]));
function rutaDeArchivo(id){
 const obra=obrasDeArchivo.get(id);
 if(!obra||obra.license!=='Public domain'||!/^atlas\/p[0-9]+\.(jpg|png)$/.test(obra.image))throw new Error('Se requiere una obra de dominio público del atlas '+id);
 return 'out/assets/'+obra.image;
}
function digits(args,sec){
 if(animarMatematicaCinco(args[0],args.slice(1),sec))return;
 if(animarVariosCuatro(args[0],args.slice(1),sec))return;
 if(animarCienciaCuatro(args[0],args.slice(1),sec))return;
 if(animarMatematicaCuatro(args[0],args.slice(1),sec))return;
 if(animarMovimiento(args[0],args.slice(1),sec))return;
 if(animarRondas(args[0],args.slice(1),sec))return;
 if(animarTablas(args[0],args.slice(1),sec))return;
 if(animarFeria(args[0],args.slice(1),sec))return;
 if(animarArteVisual(args[0],args.slice(1),sec))return;
 if(animarLectura(args[0],args.slice(1),sec))return;
 if(animarMatematicaTres(args[0],args.slice(1),sec))return;
 if(animarModelos(args[0],args.slice(1),sec))return;
 if(animarHistoria(args[0],args.slice(1),sec,images))return;
 if(animarExperimentos(args[0],args.slice(1),sec))return;
 if(animarCienciaTres(args[0],args.slice(1),sec))return;
 if(animarSecundaria(args[0],args.slice(1),sec))return;
 let [t,n,k]=args;const start=150;
 if(t==='clock'){
  const min=n+(k-n)*(.5-.5*Math.cos(Math.PI*clamp((sec-.8)/4)));
  const x=283,y=242;
  circle(x,y,119,b);circle(x,y,110,'#f6faff');
  for(let i=1;i<=12;i++){let a=i*Math.PI/6;text(x+88*Math.sin(a),y-88*Math.cos(a),i,23,ink,true,36)}
  function hand(angle,length,c,w){let a=angle*2*Math.PI;ctx.strokeStyle=c;ctx.lineCap='round';ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+length*Math.sin(a),y-length*Math.cos(a));ctx.stroke()}
  hand(min/720,50,r,11);hand(min/60,72,m,8);circle(x,y,9,ink);
  text(634,223,(Math.floor(Math.round(min)/60)%12||12)+':'+String(Math.round(min)%60).padStart(2,'0'),68,ink,true,355);
  text(634,291,'Horas',29,r,true,140,'right');text(661,291,'Minutos',29,m,true,148,'left');
 }else if(t==='syll'){
  const parts=args.slice(1),dx=Math.min(215,785/parts.length);
  for(let i=0;i<parts.length;i++){
   let x=480+(i-(parts.length-1)/2)*dx,y=234;
   const hit=clamp((sec-.65-i*(4/parts.length))*parts.length*.38),pop=Math.sin(hit*Math.PI);
   let active=hit>.01;
   box(x-(dx-12)*.5,y-55-20*pop,dx-12,110,active?['#ceefe5','#ffdfaa','#dee8ff','#ffdcd9'][i%4]:'#f1f5f8',24);
   text(x,y-24*pop,parts[i],58,active?ink:'#7d929b',true,dx-38);
   if(active)bullet(x,325,14*ease(hit*3),[m,g,b,r][i%4])
  }
 }else if(t==='base'){
  const tens=Math.floor(n/10),ones=n%10;
  for(let i=0;i<tens;i++){
   const x=143+i*41;
   for(let j=0;j<10;j++){const q=ease((sec-.24*i-.06*j)*4);if(q>.04)box(x,143+j*17,34*q,15,b,3)}
  }
  for(let j=0;j<ones;j++){const q=ease((sec-.3*tens-.12*j)*4);if(q>.04)box(573+j%5*51,171+Math.floor(j/5)*62,45*q,45*q,m,6)}
  text(310,339,tens+' decenas',29,b);text(700,339,ones+' unidades',29,m)
 }else if(t==='diez'){
  for(let i=0;i<10;i++){
   let x=220+130*(i%5),y=188+119*Math.floor(i/5);
   box(x-56,y-51,112,102,'#d9e8f1');
   if(i<n||i<n+k){let a=ease((sec-.1-.22*i)*2.8);
   if(a>.01)bullet(x,y-(1-a)*19,38*a,i<n?b:r)}
   if(i>=n+k&&sec>3)text(x,y+1,'?',42,'#597586');
  }
 }else if(t==='resta'||t==='junta'){
  let total=t==='junta'?n+k:n,dx=Math.min(123,792/total);
  for(let i=0;i<total;i++){
   const leave=t==='resta'&&i>=n-k,arrive=t==='junta'&&i>=n;
   const progress=ease((sec-1.9-.23*(i-(arrive?n:n-k)))*1.25);
   const x=480+dx*(i-(total-1)/2),y=235+(arrive?1-progress:leave?-progress:0)*88;
   ctx.save();if(leave)ctx.globalAlpha=1-progress*.77;else if(arrive)ctx.globalAlpha=Math.max(.2,progress);
   bullet(x,y,dx*.36,arrive||leave?r:m)
   text(x,y,String(i+1),29,white);ctx.restore();
  }
 }else if(t==='grupos'){
  let dx=Math.min(104,775/Math.max(n,k)),x0=480-(Math.max(n,k)-1)*dx/2;
  for(let i=0;i<Math.max(n,k);i++){
   let x=x0+i*dx;
   if(i<Math.min(n,k)){
    let a=ease((sec-.45-i*.43)*2.2);box(x-dx*.424,130,dx*.848,224,'#e0f3ec',dx*.39);
    if(a>.02)box(x-5,190,10,109*a,m,5);
   }
   if(i<n)bullet(x,182,dx*.3,b);
   if(i<k)bullet(x,298,dx*.3,r);
  }
 }else if(t==='recta'){
  let dx=77;
  for(let i=0;i<=10;i++){
   let x=95+dx*i;
   box(x-2,217,4,38,ink,1);text(x,298,i,28);
  }
  arrow(64,235,898,235,ink,4);
  let a=ease((sec-.5)/4),v=Math.min(Math.abs(k),Math.max(0,(sec-.4)/.83));
  for(let j=0;j<Math.abs(k);j++){
   const x=95+(n+Math.sign(k)*j)*dx;
   const q=clamp(v-j);if(q<=0)continue;
   ctx.lineWidth=5;ctx.strokeStyle=b;ctx.beginPath();
   for(let h=0;h<=q+.01;h+=.01){ctx.lineTo(x+dx*Math.sign(k)*Math.min(h,q),234-Math.sin(Math.PI*Math.min(h,q))*63)}
   ctx.stroke()
  }
  bullet(95+dx*(n+Math.sign(k)*v),235-63*Math.sin(Math.PI*(v%1)),19,r);
 }else if(t==='bar'){
  ['Soga','Ronda'].forEach((word,i)=>{
    let y=186+113*i; text(119,y,word,28,ink,true,124);
    for(let j=0;j<(i?k:n);j++){
     let v=ease((sec-.3-j*.27-i*1.3)*3);
     if(v)box(213+j*76,y-33,68*v,66,i?m:b,9);
    }
  })
 }else if(t==='pattern'){
  let j=0;
  for(let i=0;i<6;i++){
   let x=120+i*144;
   box(x-61,157,122,141,i>=3?'#fff2ce':'#e2efff',28);
   if(i===5&&!n){text(x,227,'?',60);continue}
   let a=ease((sec-i*.39)*3);
   if(i%3===2)box(x-32*a,226-32*a,64*a,64*a,r,7);
   else bullet(x,227,a*35,b);
   if(i===2||i===5)box(x-325,316,364*ease((sec-1.2-(i-2)*.38)*1.45),9,m,5);
  }
 }else if(t==='label'){
  text(480,241,n,73,ink,true,780);
 }else if(t==='svg'){
  const img=images[n],scale=Math.min(850/img.width,255/img.height);
  ctx.drawImage(img,480-img.width*scale/2,245-img.height*scale/2,img.width*scale,img.height*scale);
 }else if(t==='tiras'){
   const vals=args.slice(1),font=vals.length>4?26:34;
   for(let i=0;i<vals.length/2;i++){
    const a=vals[2*i],d=vals[2*i+1],w=645/d;
    if(d<1||a>d||a<0||vals.length%2!==0)throw new Error(args);
    const up=vals.length>4?82:100,y=245+up*(i-vals.length/4+.5);
    box(90,y-28,645,56,light,5);
    const pause=.35+i*.9;
    for(let j=0;j<d;j++){
     const frac=ease((sec-pause-j*1.33/d)*3);
     if(j<a&&frac>0)box(90+w*j,y-28,w*frac,56,[m,p,b][i],2);
    }
    for(let j=0;j<=d;j++)box(90+w*j-1,y-28,2,56,ink,0);
    box(89,y-28,647,2,ink,0);box(89,y+26,647,2,ink,0);
    text(820,y,a+'/'+d,font,[m,p,b][i]);
   }
 }else if(t==='area'){
   const dim=Math.min(614/n,175/k,65);
   const l=480-dim*n/2,u=225-dim*k/2;
   if(args[3]!=='borde'){
    for(let row=0;row<k;row++)for(let col=0;col<n;col++){
     const delta=ease((sec-.17-2*(row*n+col)/(n*k))*2);
     if(delta>.01)box(l+col*dim+1,u+row*dim+1,dim-2,(dim-2)*delta,(row+col)%2===0?'#80d5bf':'#b2ecdb',1);
    }
   }
   for(let j=0;j<=n;j++)box(l+j*dim-.7,u,1.4,dim*k,ink,0);
   for(let j=0;j<=k;j++)box(l,u+j*dim-.7,dim*n,1.4,ink,0);
   text(l-65,u+dim*k/2,k+' m',24,m,true,90);
   text(480,u+dim*k+33,n+' m',25,m,true,180);
   if(args[3]==='suelo')return;
   const nodes=[[l,u],[l+n*dim,u],[l+n*dim,u+k*dim],[l,u+k*dim],[l,u]];
   const q=Math.max(0,(sec-(args[3]==='borde'?.26:2.3))*.98);
   for(let i=0;i<4;i++){
     const [x0,y0]=nodes[i],[x1,y1]=nodes[i+1],progress=clamp(q-i);
     if(progress>0){
      const xf=x0+(x1-x0)*progress,yf=y0+(y1-y0)*progress;
      ctx.lineWidth=6;ctx.strokeStyle=p;ctx.beginPath();ctx.moveTo(x0,y0);ctx.lineTo(xf,yf);ctx.stroke();
      if(progress<1)bullet(xf,yf,8,p)
     }
   }
 }else if(t==='camino'){
   const x0=285,y0=327,unit=47;
   for(let j=0;j<=8;j++){
     const x=x0+unit*j;
     box(x-1,y0-4*unit,2,4*unit,'#accacf',0);
     text(x,y0+23,j,19,ink)
   }
   for(let j=0;j<=4;j++){
     const y=y0-unit*j;
     box(x0,y-1,8*unit,2,'#accacf',0);
     text(x0-29,y,j,19,ink)
   }
   text(752,157,'Norte',23,m);arrow(752,231,752,192,m,4);
   const count=args.length/2-.5;
   for(let j=0;j<count;j++){
    const x=x0+unit*args[j*2+1],y=y0-unit*args[j*2+2];
    if(j===0)bullet(x,y,11,m);
    if(j===count-1)break;
    const nx=x0+unit*args[j*2+3],ny=y0-unit*args[j*2+4];
    const d=clamp((sec-.4)*(count-1)/5-j);
    if(d===0)break;
    const tx=x+(nx-x)*d,ty=y+(ny-y)*d;
    box(Math.min(x,tx)-3,Math.min(y,ty)-3,Math.abs(tx-x)+6,Math.abs(ty-y)+6,p,3);
    bullet(tx,ty,10,g)
   }
 }else if(t==='estado'){
   const h=args[2]||9;
   const base=334;
   box(278,154,8,186,ink,5);box(671,154,8,186,ink,5);box(278,334,401,9,ink,4);
   if(n!=='gas'&&n!=='solido')box(286,240,385,94,'#d9efff',0);
   const qty=48,frozen=n==='solido',gas=n==='gas';
   for(let i=0;i<qty;i++){
     const col=i%12,row=Math.floor(i/12),vx=Math.cos(sec*3+i*6.75),vy=Math.sin(sec*2+i*3.21);
     const up=n==='vapor'&&i>=qty-h;
     let x=305+31*col+vx*(frozen?1:5),y=base-(frozen?15:13)-22*row+vy*(frozen?1:4);
     if(gas){
        x=480+172*Math.sin(i*5+sec*(.68+.047*row));
        y=223+86*Math.cos(i*3.7+sec*(1+.061*col));
     }else if(up){
        const w=ease((sec-(i-qty+h)*.4-.1)*.28);
        y=base-79+vy*3-110*w;
     }
     bullet(x,y,8.8,up||gas?p:b);
   }
   text(165,227,frozen?'Sólido':gas?'Gas':'Líquido',27,m,true,160);
   if(n==='vapor')text(793,162,'Vapor',27,p);
   text(480,358,'Modelo de partículas',20,ink)
 }else if(t==='mil'){
   const cols=args.slice(1);
   const sum=cols.reduce((a,v)=>a*10+v,0);
   for(let i=0;i<cols.length;i++){
      const dx=Math.min(780/cols.length,210),x=480+dx*(i-(cols.length-1)/2);
      const c=[p,b,m,r,ink][i];
      const growth=ease((sec-.18-.38*i)*2);
      box(x-dx*.465,137,dx*.93,151,light,14);
      text(x,168,['U','D','C','UM','DM'][cols.length-1-i],26,c);
      if(growth>0)text(x,233,cols[i],growth*67,c);
      text(x,313,'× '+10**(cols.length-1-i),23,ink);
   }
   if(sec>2.2)text(480,352,'Número = '+sum,27,ink);
 }else if(t==='cdu'){
  const values=args.slice(1,4),colors=[b,m,p];let sum=0;
  for(let j=0;j<3;j++){
   const x=211+269*j,val=values[j];sum+=val*10**(2-j);
   box(x-128,124,256,207,'#ffffff',26);
   text(x,150,['Centenas','Decenas','Unidades'][j],25,colors[j]);
   for(let h=0;h<val;h++){
    const v=ease((sec-.17-.09*h-.26*j)*3.2);
    box(x-99+h%5*41,179+22*Math.floor(h/5)+10*(1-v),33,17*v,colors[j],7);
   }
   const a=ease((sec-.28*j)*2.8);
   text(x,287,val,47*a+1,colors[j]);
  }
  text(480,355,'Valor total = '+sum,28,ink);
 }else if(t==='matrix'){
  const top=args[3]||0,w=Math.min(700/k,206/n,55);
  for(let i=0;i<n;i++){
   for(let j=0;j<k;j++){
    const color=top&&i>=top?m:b,px=480+(j-(k-1)/2)*w,py=222+(i-(n-1)/2)*w;
    let a=ease((sec-.26-i*.22-j*.052)*3.4);
    circle(px,py,Math.max(.01,w*.395*a),color)
   }
  }
  if(sec>2.8)text(480,356,top?top+' × '+k+' + '+(n-top)+' × '+k:n+' × '+k,29,ink)
 }else if(t==='qty'){
  let vals=[];
  for(let i=1;i<args.length;i+=2)vals.push([args[i],Number(args[i+1])]);
  let max=Math.max(...vals.map(a=>a[1])),dy=244/vals.length;
  vals.forEach(([s,v],j)=>{
   const length=ease((sec-.4-j*.51)*1.1)*526*(v/max);
   let y=245+dy*(j-(vals.length-1)/2);
   text(195,y,s.replaceAll('_',' '),27,ink,true,180,'right');
   box(219,y-dy*.31,532,dy*.62,'#ddebe8',10);
   if(length>.1)box(219,y-dy*.31,length,dy*.62,[b,m,p,r][j%4],10);
   text(819,y,String(Math.round(v*ease((sec-.4-j*.51)*1.1)*10)/10).replace('.',','),29,ink,true,95)
  })

 }else if(t==='porcentaje'){
   const a=Number(n),total=Number(k),v=ease((sec-.32)/2.5),celdas=Math.round(v*a);
   if(!Number.isInteger(a)||a<0||a>100||!(total>0))throw new Error('Porcentaje fuera de rango');
   const forma=x=>String(Math.round(x*1000)/1000).replace('.',',');
   for(let j=0;j<100;j++){
    const fila=Math.floor(j/10),col=j%10;
    box(154+23*col,131+23*fila,20.4,20.4,j<celdas?m:'#dce7ed',3);
   }
   text(631,166,a+' % de '+forma(total),37,b,true,421);
   text(631,237,forma(total)+' ÷ 100 = '+forma(total/100),29,ink,true,410);
   ctx.save();ctx.globalAlpha=ease((sec-2.1)/.85);
   text(631,305,forma(total/100)+' × '+a+' = '+forma(total*a/100),31,m,true,420);ctx.restore();
 }else if(t==='dados'){
   const modo=n,casillas=Number(k),tamaño=Math.floor(216/casillas);
   if(casillas<2||casillas>6)throw new Error('Tablero de casos no válido');
   const ancho=tamaño*casillas,ox=300-ancho/2,oy=261-ancho/2;
   text(300,134,'Segundo resultado',21,b,true,223);
   text(113,249,'Primer',21,m,true,95);text(113,275,'resultado',20,m,true,113);
   let favorables=0;
   for(let i=1;i<=casillas;i++){
    for(let j=1;j<=casillas;j++){
     const x=ox+(j-1)*tamaño,y=oy+(i-1)*tamaño;
     const ok=modo==='igual'?i===j:modo==='suma'?i+j===args[3]:modo==='unico'?(i===args[3])!==(j===args[3]):modo==='uno'?i===args[3]||j===args[3]:false;
     if(ok)favorables++;
     const color=ok&&sec>.72+(i+j)*.2;
     box(x+1.5,y+1.5,tamaño-3,tamaño-3,color?m:'#e4edf7',5);
     text(x+tamaño/2,y+tamaño/2,(i+','+j),Math.min(27,tamaño*.46),color?white:b,true,tamaño-5);
    }
   }
   text(666,179,args[4].replaceAll('_',' '),29,ink,true,400);
   text(666,251,casillas+' × '+casillas+' = '+casillas**2+' casos',32,b,true,390);
   if(modo!=='todos'){
    ctx.save();ctx.globalAlpha=ease(sec-3.18);
    text(666,317,favorables+' favorables de '+casillas**2,30,m,true,382);ctx.restore();
   }
 }else if(t==='paralelogramo'){
   const [modo,largo,alto]=[n,k,args[3]],ox=199,oy=316,u=Math.min(338/largo,143/alto),w=largo*u,h=alto*u,dx=87;
   const pieza=(puntos,color)=>{
    ctx.beginPath();for(const [a,c] of puntos)ctx.lineTo(ox+a,oy+c);
    ctx.closePath();ctx.fillStyle=color;ctx.fill();ctx.strokeStyle=white;ctx.lineWidth=4;ctx.stroke()
   };
   if(modo==='doble'||modo==='mitad'){
    pieza([[0,0],[w,0],[dx,-h]],b);
    if(modo==='doble'){
     const v=ease((sec-.7)*.43);
     ctx.save();ctx.globalAlpha=Math.min(1,v*1.35);
     ctx.translate(ox+(w+dx)/2,oy-h/2);
     ctx.rotate(v*Math.PI);ctx.translate(-ox-(w+dx)/2,-oy+h/2);
     pieza([[0,0],[w,0],[dx,-h]],m);ctx.restore();
    }
   }else{
    pieza([[dx,-h],[w+dx,-h],[w,0],[dx,0]],m);
    const v=modo==='mueve'?ease((sec-.62)*.32):0;
    pieza([[0+w*v,0],[dx+w*v,-h],[dx+w*v,0]],'#e39c25');
   }
   ctx.strokeStyle=ink;ctx.lineWidth=3;ctx.setLineDash([7,8]);ctx.beginPath();ctx.moveTo(ox+dx,oy-h);ctx.lineTo(ox+dx,oy);ctx.stroke();ctx.setLineDash([]);
   ctx.beginPath();ctx.moveTo(ox+dx,oy-14);ctx.lineTo(ox+dx+14,oy-14);ctx.lineTo(ox+dx+14,oy);ctx.stroke();
   text(ox+w/2+(modo==='mueve'?dx*ease((sec-.62)*.32):0),345,'base de '+largo+' cm',25,ink);
   text(ox+dx,148,'altura de '+alto+' cm',24,ink);
   text(748,221,args[4].replaceAll('_',' '),29,b,true,276);
   text(748,279,args[5].replaceAll('_',' '),31,m,true,279);
 }else if(t==='luna'){
   // Diagrama visto desde el norte de la órbita. La fuente de luz queda a la derecha.
   const paso=n+(k-n)*(.5-.5*Math.cos(Math.PI*clamp((sec-.18)/3.6))),a=paso*Math.PI/4;
   const x=241,y=245,rad=94,oscuridad='#24395a',luz='#f8de8b',nr=79;
   box(43,123,874,246,'#0a2040',19);
   ctx.strokeStyle='#789cb8';ctx.lineWidth=1.8;ctx.setLineDash([6,5]);ctx.beginPath();ctx.arc(x,y,rad,0,2*Math.PI);ctx.stroke();ctx.setLineDash([]);
   function esfera(cx,cy,r,c1,c2){
    circle(cx,cy,r,c1);ctx.beginPath();ctx.arc(cx,cy,r,-Math.PI/2,Math.PI/2);ctx.closePath();ctx.fillStyle=c2;ctx.fill();
   }
   esfera(x,y,26,'#1a507d','#45c5d6');
   text(x,y+46,'Tierra',16,'#d6f9ff');
   esfera(x+rad*Math.cos(a),y-rad*Math.sin(a),15,'#627796',luz);
   for(let j=0;j<3;j++)arrow(531,201+j*44,391,201+j*44,'#fedc75',3.6);
   text(459,164,'Luz solar',21,'#ffedb4');
   const cx=739,cy=221;
   circle(cx,cy,nr,oscuridad);
   // Columnas de la mitad visible de una esfera bajo luz paralela.
   const sentido=Math.sin(a)>=0?1:-1;
   if(1-Math.cos(a)>.0001){
    ctx.fillStyle=luz;ctx.beginPath();
    for(let j=0;j<=120;j++){
     let z=-Math.PI/2+j*Math.PI/120;
     ctx.lineTo(cx+sentido*nr*Math.cos(z),cy+nr*Math.sin(z));
    }
    for(let j=120;j>=0;j--){
     let z=-Math.PI/2+j*Math.PI/120;
     ctx.lineTo(cx+sentido*nr*Math.cos(z)*Math.cos(a),cy+nr*Math.sin(z));
    }
    ctx.closePath();ctx.fill();
   }
   text(740,334,sec<3.66&&n!==k?'Vista desde la Tierra':args[3].replaceAll('_',' '),24,white,true,304);
   text(104,352,'Modelo sin escala',14,'#bfd2ee',false,106);

 }else if(t==='entradas'){
   // Tres intérpretes inician el mismo motivo con un pulso de desfase.
   const momento=clamp((sec-.45)/5.9)*6,tiempo=Math.min(5,Math.floor(momento));
   const colores=[m,b,p,g],acciones=['Juntar','Abrir','Volver','Pausa'];
   for(let i=0;i<6;i++){
    let x=222+112*i;
    if(i===tiempo)box(x-53,124,106,239,'#d6efe6',16);
    text(x,144,i+1,26,i===tiempo?m:ink);
   }
   for(let fila=0;fila<3;fila++){
    const y=195+65*fila;
    text(99,y,'Equipo '+(fila+1),22,ink,true,114);
    for(let i=0;i<6;i++){
     const parte=i-fila,x=222+112*i;
     if(parte<0||parte>3){text(x,y,'·',38,'#76929e');continue}
     ctx.save();
     ctx.globalAlpha=i<=tiempo?1:.33;
     box(x-48,y-23,96,46,colores[parte],12);
     text(x,y+2,acciones[parte],23,parte===3?ink:white,true,90);
     ctx.restore();
     if(i===tiempo)box(x-33,y+25,66,4,ink,2);
    }
   }
 }else if(t==='contacto'){
   const a=Number(n),z=Number(k),suelo=306,radio=24;
   if(!(a>=220&&a<=690&&z>a&&z<=838))throw new Error('Revisar las posiciones de la pelota.');
   box(80,306,800,13,'#d6e1eb',5);box(404,306,263,13,m,5);
   box(404,237,263,69,'#def5e8',3);
   text(535,347,'Zona de llegada',26,m);
   const tiempo=clamp((sec-.35)/5.65);
   let x,y;
   if(tiempo<.46){
     const u=tiempo/.46;
     x=101+(a-101)*u;y=suelo-radio-400*u*(1-u)-48*(1-u);
   }else{
     const u=(tiempo-.46)/.54;
     x=a+(z-a)*(2*u-u*u);y=suelo-radio;
     circle(a,suelo,7,r);text(a,169,'Primer contacto',25,r,true,196);
     arrow(a,188,a,239,r,4);
   }
   if(tiempo>.88){
     text(z,201,'Reposo',25,b,true,120);
     arrow(z,218,z,246,b,4);
   }
   bullet(x,y,radio,g);
   circle(x+Math.cos(x/radio)*12,y+Math.sin(x/radio)*12,6,ink);
 }else if(t==='pulsos'){
   const total=Number(n);
   if(![8,12].includes(total))throw new Error('La frase requiere ocho o doce pulsos.');
   const tiempo=clamp((sec-.28)/6.27)*total,foco=Math.min(total-1,Math.floor(tiempo)),ancho=800/total;
   let nombres=total===12?['Mar en calma','Viento','Encuentro']:['Primera parte','Segunda parte'];
   for(let i=0;i<total;i++){
     const x=80+ancho*(i+.5),indice=Math.floor(i/4),color=[b,m,p][indice];
     if(i%4===0){
       box(x-ancho*.5+3,138,ancho*4-6,56,color,15);
       text(x+ancho*1.5,166,nombres[indice],26,white,true,ancho*4-15);
     }
     let acento=args.slice(2).includes(i+1);
     const radio=(acento?30:23)+(foco===i?3:0);
     circle(x,261,radio,acento?g:i<=foco?color:'#d6e1eb');
     text(x,262,i+1,25,acento||i>foco?ink:white);
     if(i===foco)arrow(x,343,x,309,ink,5);
   }
 }else if(t==='calendario'){
   const dias=['Miércoles','Jueves','Viernes'],acciones=['Preparar cajas','Llevar libros','Recoger opiniones'];
   const pos=Number(n);
   for(let i=0;i<3;i++){
     const x=94+263*i,altura=166,v=ease((sec-i*.42)*2),color=[b,m,p][i];
     ctx.save();ctx.globalAlpha=v;
     box(x,140,242,altura,color,16);
     box(x+3,197,236,106,white,13);
     text(x+121,168,dias[i],34,white,true,225);
     if(i===pos)box(x+17,202,208,43,'#ffe2a1',12);
     text(x+121,224,['Ayer','Hoy','Mañana','En dos días'][i-pos+1],28,ink,true,210);
     text(x+121,274,acciones[i],26,color,true,219);
     if(i===pos)arrow(x+121,355,x+121,315,color,6);
     ctx.restore();
   }
 }else if(t==='tablaestudio'){
   const dias=['Lunes','Martes','Miércoles','Jueves','Viernes'],colores=[m,b,p];
   const celdas=args.slice(1);
   if(celdas.length!==5)throw new Error('Faltan días en la semana');
   for(let i=0;i<5;i++){
      const x=62+169*i,v=ease((sec-.5*i)*1.8);
      box(x,160,157,145,'#eff4f8',17);
      text(x+78,196,dias[i],25,ink,true,150);
      if(!v)continue;
      const celda=celdas[i].toString().replaceAll('_',' ');
      ctx.save();ctx.globalAlpha=v;
      box(x+6,228,145,57,celda==='Libre'?'#d3dfe2':colores[i%3],11);
      text(x+79,255,celda,23,celda==='Libre'?ink:white,true,136);
      ctx.restore();
   }
 }else if(t==='cards'){
   let words=args.slice(1);
   words.forEach((word,i)=>{
    const w=815/words.length,x=480+(i-(words.length-1)/2)*w,y=239;
    let v=ease((sec-i*.55)*2);
    if(!v)return;
    ctx.save();ctx.globalAlpha=v;
    box(x-w/2+6,y-67+22*(1-v),w-12,134,['#e0ede9','#fceacf','#e8edff','#fbe2dd'][i%4],23);
    text(x,y+22*(1-v),word,42,[m,'#954b13',b,r][i%4],true,w-28);ctx.restore();
   });
 }else throw new Error(t)
}
const images={};
function frame(meta,i,sec,poster=false){
 const [headline,phrase,...anim]=meta.frames[i],n=meta.frames.length,accent=meta.zone==='A'?r:meta.zone==='U'?p:m;
 box(0,0,W,H,'#f2f8f6',0);box(0,0,W,7,accent,0);
 text(36,42,'Kantu Perú',22,accent,true,180,'left');
 if(!poster){
  text(W-36,42,(i+1)+' de '+n,21,ink,true,120,'right');
  const ww=420/n;
  for(let j=0;j<n;j++){const x=480-210+j*ww;box(x,36,ww-7,11,'#d7e5e2',6);if(j<=i)box(x,36,(ww-7)*(j===i?sec/seconds:1),11,accent,6)}
 }
 const shift=1-ease(sec*3);
 text(480,83+9*shift,poster?meta.title:headline,poster?42:37,ink,true,878);
 box(32,112,896,266,white,27);
 ctx.save();ctx.beginPath();ctx.rect(34,118,892,255);ctx.clip();digits(anim,sec);ctx.restore();
 box(32,394,896,118,ink,25);multi(450,poster?meta.intro:phrase,poster?25:29,820,3);
}
// Se vuelve a producir un clip si cambia el texto o el arte de origen.
const anteriores=new Map((fs.existsSync('content/peru/videos.json')?JSON.parse(fs.readFileSync('content/peru/videos.json','utf8')):[]).map(v=>[v.id,v]));
function huellaVideo(meta){
 const firma=require('crypto').createHash('sha256');
 firma.update(JSON.stringify([meta.title,meta.intro,meta.frames,meta.cover,FPS,seconds]));
 if(meta.id.startsWith('sec'))firma.update(fs.readFileSync('tools/videos_secundaria.cjs'));
 if(meta.frames.some(f=>['codo','pase'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_movimiento.cjs'));
 if(meta.frames.some(f=>['cruceRutas','ronda','granos'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_rondas.cjs'));
 if(meta.frames.some(f=>['hoja'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_tablas.cjs'));
 if(meta.frames.some(f=>['postales','consumoCeplan','letrero'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_feria.cjs'));
 if(meta.frames.some(f=>['pasajeFuga','tintaAfiche','teatroPeru'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_arte.cjs'));
 if(meta.frames.some(f=>['cotejo','textoMarcado'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_lectura.cjs'));
 if(meta.frames.some(f=>['colaDecimal','impuesto','ahorroSimple','medirPoste','lata','crucePrecios','parcelaMaxima','dispersion','sinReposicion'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_matematica_tres.cjs'));
 if(meta.frames.some(f=>['cotas','potenciaDiez','frecuencias','dados'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_modelos.cjs'));
 if(meta.frames.some(f=>['rodar','vaiven','aguacero','lluviaAcumulada','eco','redLocal'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_experimentos.cjs'));
 if(meta.frames.some(f=>['balanzaEscolar','sombraAlero','caudalCentro','llegadas'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_ciencia_tres.cjs'));
 if(meta.frames.some(f=>['raizMosaico','horarioComun','acumularLotes','pendienteSierra','centroEscala','cuartilesGrupo'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_matematica_cuatro.cjs'));
 if(meta.frames.some(f=>['vasosPrueba','doblarPapel','calorCiclo','tablaKiwicha','rioRimac','colectorSol'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_ciencia_cuatro.cjs'));
 if(meta.frames.some(f=>['operacionIgv','margenVenta','moduloArte','canchaPase','tablaDinamica','canales'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_varios_cuatro.cjs'));
 if(meta.frames.some(f=>['fraccionIntermedia','amortizarLote','rectaTangente','crecerDoble','giroAccesible','cintaCilindro','informeEducacion','tresMonedas'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_matematica_cinco.cjs'));
 if(meta.frames.some(f=>['periodo','archivo','feria','parcela'].includes(f[2])))firma.update(fs.readFileSync('tools/videos_historia.cjs'));
 for(const parte of meta.frames)if(parte[2]==='archivo')firma.update(fs.readFileSync(rutaDeArchivo(parte[3])));
 for(const parte of meta.frames)if(parte[2]==='svg')firma.update(fs.readFileSync('out/assets/graficos/'+parte[3]+'.svg'));
 return firma.digest('hex');
}
async function gen(meta){
 const path='out/assets/'+meta.path,poster='out/assets/'+meta.poster;
 const previo=anteriores.get(meta.id);
 const historial='tmp/video-'+meta.id+'.huella',huella=huellaVideo(meta);
 const coincide=fs.existsSync(historial)?fs.readFileSync(historial,'utf8')===huella:previo&&previo.title===meta.title&&previo.intro===meta.intro&&previo.cover===meta.cover&&JSON.stringify(previo.steps)===JSON.stringify(meta.steps);
 if(coincide&&fs.existsSync(path)&&fs.existsSync(poster)&&!process.argv.includes('--force')&&!(process.argv.includes('--refresh-svg')&&meta.frames.some(f=>f[2]==='svg'))){if(!fs.existsSync(historial))fs.writeFileSync(historial,huella);return;}
 for(const fr of meta.frames){
  if(fr[2]==='archivo'&&!images[fr[3]])images[fr[3]]=await loadImage(rutaDeArchivo(fr[3]));
  if(fr[2]==='svg'&&!images[fr[3]]){
   if(!/^[a-z0-9]+$/.test(fr[3]))throw new Error(fr[3]);
   const data=cp.execFileSync('inkscape',['out/assets/graficos/'+fr[3]+'.svg','--export-type=png','--export-width=1296','--export-filename=-'],{maxBuffer:10000000});
   images[fr[3]]=await loadImage(data);
  }
 }

 frame(meta,meta.cover||0,5.8,true);fs.writeFileSync(poster,canvas.toBuffer('image/png'));
 const processVideo=cp.spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',W+'x'+H,'-r',String(FPS),'-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-preset','veryfast','-threads','2','-movflags','+faststart',path+'.tmp.mp4'],{stdio:['pipe','ignore','inherit']});
 let closed=once(processVideo,'close');
 for(let i=0;i<meta.frames.length;i++)
 for(let t=0;t<seconds*FPS;t++){
  frame(meta,i,t/FPS);
  if(!processVideo.stdin.write(canvas.data()))await once(processVideo.stdin,'drain');
 }
 processVideo.stdin.end();let [exit]=await closed;if(exit)throw new Error('ffmpeg '+exit);
 fs.renameSync(path+'.tmp.mp4',path);fs.writeFileSync(historial,huella);
 console.log(meta.id,meta.title,fs.statSync(path).size)
}
(async()=>{
 for(const f of ['videos','media'])fs.mkdirSync('out/assets/'+f,{recursive:true});
 const vids=fs.readdirSync('content/peru/guiones/').filter(f=>f.endsWith('.json')).sort().flatMap(f=>JSON.parse(fs.readFileSync('content/peru/guiones/'+f)));
 for(let v of vids){
  let time=v.frames.length*seconds;v.path='videos/'+v.id+'.mp4';v.poster='media/'+v.id+'.png';
  v.duration=Math.floor(time/60)+':'+String(time%60).padStart(2,'0');
  v.steps=v.frames.map(f=>f[1]);
  if(!v.sources)v.sources=[{name:'Programa Curricular de Educación Primaria del Perú',url:'https://www.gob.pe/institucion/minedu/informes-publicaciones/6790803-programa-curricular-de-educacion-primaria'}];
  await gen(v);delete v.frames;
 }
 fs.writeFileSync('content/peru/videos.json',JSON.stringify(vids,null,1))
})().catch(e=>{console.error(e);process.exit(1)})
