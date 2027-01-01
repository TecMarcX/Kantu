// Animaciones originales de Matemática de 3.º de secundaria. Zona de dibujo y = 118 a 373.
module.exports=function matematicaTres({ctx,recta,bloque,circulo,rotulo,entrada,luz,tinta,verde,azul,rojo,ocre,violeta,blanco}){
 const claro='#edf4f8',ambar='#fff1cf',gris='#64818b',palido='#e1f5ed',agua='#dceafa';
 const coma=n=>String(n).replace('.',',').replace('-','−');
 function unir(x,y,a,b,c=tinta,g=4){
  ctx.beginPath();ctx.strokeStyle=c;ctx.lineWidth=g;ctx.lineCap='round';ctx.moveTo(x,y);ctx.lineTo(a,b);ctx.stroke();
 }
 function mostrar(t,inicio,accion){
  ctx.save();ctx.globalAlpha=entrada((t-inicio)/.85);accion();ctx.restore();
 }
 function caja(x,y,w,h,t,c=azul,fondo=claro,tam=31){
  bloque(x,y,w,h,fondo,13);rotulo(x+w/2,y+h/2,t,tam,c,true,w-20);
 }
 function colaDecimal(t,n){
  const renglon=(y,etiqueta,entero,otros,desfase=0)=>{
   rotulo(177,y,etiqueta,33,tinta,true,176);
   const paso=47,pre=entero.split(''),inicio=406-(pre.length-1)*paso;
   pre.forEach((dig,i)=>caja(inicio+i*paso,y-26,43,52,dig,tinta,claro,33));
   rotulo(462,y+5,',',33,tinta);
   otros.split('').forEach((dig,i)=>{
    const avanzar=entrada((t-.25*i)/1.1);
    const color=i<desfase?verde:(Math.floor((i-desfase)/2)%2? violeta:azul);
    caja(480+paso*i,y-26+5*(1-avanzar),43,52,dig,color,i<desfase?palido:n===4?ambar:agua,33);
   });
   rotulo(877,y,'…',34,gris);
   if(n===4)unir(477,y,477+364*entrada((t-.6)/1.9),y,rojo,5);
  };
  if(n<3){
   renglon(193,'x =','0','13636363',1);
   if(n===1){
    for(let i=0;i<3;i++)mostrar(t,.75+i*.72,()=>unir(530+94*i,229,616+94*i,229,i%2?violeta:azul,5));
    mostrar(t,2,()=>caja(147,265,262,63,'Anteperíodo  1',verde,palido,26));
    mostrar(t,2.9,()=>caja(469,265,333,63,'Período  36',azul,agua,27));
   }else mostrar(t,1.3,()=>renglon(299,'10x =','1','36363636'));
  }else{
   renglon(167,'1 000x =','136','36363636');
   renglon(246,'10x =','1','36363636');
   rotulo(63,245,'−',37,rojo);
   unir(84,286,887,286,tinta,3);
   if(n===4)mostrar(t,2.1,()=>rotulo(354,327,'990x   =   135',37,verde));
   else mostrar(t,1.2,()=>rotulo(482,327,'Las dos colas coinciden',29,verde));
  }
 }
 function impuesto(t,n){
  const bruto=['0','8','7','2','5'];
  const cifras=n<2?bruto:n<4?bruto.slice(0,3):['0','8','5'];
  const titulos=['Sin ajuste','Se suprimen las cifras posteriores a la centésima','Se conservan dos cifras','La centésima es 7','Resultado con el ajuste del ITF'];
  rotulo(478,149,titulos[n],26,tinta,true,764);
  const x=i=>244+i*98+(i>0?40:0);
  rotulo(178,239,'S/',41,tinta);rotulo(354,262,',',41,tinta);
  cifras.forEach((v,i)=>{
   const sube=n===1&&i>2?entrada((t-.6)/2):0;
   ctx.save();ctx.globalAlpha=1-sube;
   caja(x(i),191-69*sube,83,93,v,i===2?verde:i>=3?rojo:azul,i===2?palido:i>=3?ambar:agua,56);
   ctx.restore();
  });
  if(n===3){
   for(let j=0;j<10;j++)mostrar(t,j*.18,()=>caja(157+j*65,306,60,43,j,j===7?blanco:j>=5?verde:azul,j===7?verde:j>=5?palido:agua,25));
  }else mostrar(t,1.8,()=>rotulo(470,332,['Impuesto antes de aplicar el artículo 13','El tercer decimal no hace subir al segundo','Observa la posición de las centésimas','', 'La centésima baja de 7 a 5'][n],25,verde,true,800));
 }
 function ahorroSimple(t,n){
  const monto=[1000,1024,1048,1072];
  const salto=entrada((t-.2)/3.1);
  if(n<3){
   monto.forEach((v,i)=>{
    const x=130+172*i;
    const valor=n===0&&i>0?0:entrada((salto-i/6)*2.5);
    if(n===0&&i>0)return;
    if(n===0)caja(411,195,335,64,'S/ 12 por mes',azul,agua);
    const h=(v-1000)*1.52*valor;
    if(h)bloque(x,298-h,128,h,verde,6);
    rotulo(x+64,278-h,'S/ '+Math.round((v-1000)*valor),24,verde);
    unir(128,300,784,300,gris,2);
    rotulo(x+64,332,'Mes '+2*i,22,tinta);
   });
   rotulo(477,146,n===2?'Interés acumulado en soles':'Interés sobre S/ 1 000 de capital',26,tinta);
  }else{
   [[72,n===3?72:52,'A'],[60,60,'B']].forEach(([bruto,neto,plan],i)=>{
    const y=156+i*89;
    rotulo(129,y+29,'Plan '+plan,25,tinta);
    const valor=bruto+(neto-bruto)*salto;
    bloque(201,y,7.9*valor,58,i?verde:azul,7);
    if(bruto>valor)bloque(201+7.9*valor,y,7.9*(bruto-valor),58,ambar,6);
    rotulo(260,y+29,'S/ '+Math.round(valor),26,blanco);
    if(bruto>valor&&salto>.85)rotulo(690,y+29,'− S/ 20',23,rojo,true,132);
   });
   rotulo(473,337,n===3?'Intereses antes de los cargos':'Ganancias tras el cobro único',26,tinta);
  }
 }
 function medirPoste(t,n){
  const base=335,h=189.5,pie=428,o=125,lleno=entrada(t/2.2);
  unir(68,base+5,525,base+5,gris,3);
  bloque(pie-4,base-h,9,h,gris,4);
  bloque(pie-14,base-h-9,28,15,ocre,6);
  circulo(o,base-38,8,azul);unir(o,base-30,o,base-17,azul,4);
  unir(o,base-17,o+7,base,azul,3);unir(o,base-17,o-7,base,azul,3);
  const y=base-38;
  unir(o,y,o+(pie-o)*lleno,y,verde,4);
  if(n>=2){
   unir(o,y,o+(pie-o)*lleno,y-(h-38)*lleno,azul,4);
   unir(pie-16,y,pie-16,y-16,verde,2);unir(pie-16,y-16,pie,y-16,verde,2);
   ctx.beginPath();ctx.arc(o,y,78,-Math.atan((h-38)/(pie-o)),0);ctx.strokeStyle=violeta;ctx.lineWidth=3;ctx.stroke();
   rotulo(221,276,'α',23,violeta);
  }
  if(n>1)unir(pie,base-h,pie,base-h+(h-38)*lleno,rojo,5);
  rotulo(269,y+22,'12 m',22,verde);
  rotulo(474,base-17,'1,5 m',20,tinta,true,74);
  if(n>=2)rotulo(472,225,n<=3?'h':n===5?'':'6 m',26,rojo);
  const datos=[['',''],['Nivel de los ojos','1,5 m sobre el suelo'],['Tangente del ángulo','tan α = h / 12'],['Dato de la observación','tan α = 0,5'],['Sobre el nivel de los ojos','h = 12 × 0,5 = 6 m'],['Del suelo al extremo','6 + 1,5 = 7,5 m']];
  const c=datos[n];rotulo(716,189,c[0],25,tinta,true,354);
  mostrar(t,1.45,()=>caja(529,218,372,74,c[1],n>=4?rojo:azul,claro,32));
  if(n>=5)mostrar(t,2.8,()=>{unir(pie,base-h,pie,base,verde,7);rotulo(714,326,'Altura total',23,verde)});
 }
 function lata(t,n){
  function elipse(x,y,r,a,color,borde){
   ctx.beginPath();ctx.ellipse(x,y,r,a,0,0,Math.PI*2);
   ctx.fillStyle=color;ctx.fill();ctx.lineWidth=3;ctx.strokeStyle=borde;ctx.stroke();
  }
  const u=n===1?0:n===2?entrada(t/2.9):1;
  const ancho=345,h=146,x=126,y=166;
  elipse(x+86,y+h,86,30,agua,azul);
  bloque(x,y,172,h,agua,0);
  unir(x,y,x,y+h,azul,3);unir(x+172,y,x+172,y+h,azul,3);
  elipse(x+86,y,86,30,palido,verde);
  unir(x+86,y,x+172,y,verde,3);
  rotulo(x+127,y-15,'3 cm',17,verde,true,70);
  rotulo(x-40,244,'8 cm',20,azul,true,66);
  if(u>0){
   recta(322,238,381,238,violeta,4);
   bloque(405,175,ancho*u,h,n>3?palido:agua,4);
   unir(405,175,405+ancho*u,175,verde,5);
   if(u>.75){
    rotulo(580,151,'2π × 3 = 6π cm',24,verde);
    rotulo(801,240,'8 cm',23,azul,true,72);
    rotulo(576,245,n<3?'Lateral':'48π cm²',30,azul,true,212);
   }
  }else{
   rotulo(608,206,'Radio de las bases',26,tinta);
   rotulo(608,267,'3 cm',44,verde);
  }
  if(n>3){
   for(const a of [819,877])elipse(a,172,25,25,ambar,rojo);
   rotulo(846,212,'2 bases',18,rojo,true,94);
   mostrar(t,1.1,()=>rotulo(688,345,'2 × 9π = 18π cm²',24,rojo));
  }
 }
 function crucePrecios(t,n){
  const x=v=>113+v*49,y=v=>325-7.2*v;
  unir(x(0),y(0),x(8.3),y(0),gris,3);
  unir(x(0),y(0),x(0),y(26),gris,3);
  for(let a=0;a<=8;a+=2)rotulo(x(a),346,a,19,gris);
  for(let a=4;a<=24;a+=4){unir(x(0)-4,y(a),x(8),y(a),claro,2);rotulo(81,y(a),a,18,gris)}
  const u=8*entrada(t/2.9);
  if(n!==2)unir(x(0),y(8),x(u),y(8+2*u),azul,5);
  if(n!==1)unir(x(0),y(0),x(u),y(3*u),verde,5);
  rotulo(720,161,'Costo en soles',26,tinta);
  caja(568,190,303,61,'A = 8 + 2x',azul,agua,30);
  caja(568,262,303,61,'B = 3x',verde,palido,30);
  if(n>=3)mostrar(t,1.65,()=>{
   const v=n===4?4:8;
   for(const [a,c]of [[8+2*v,azul],[3*v,verde]]){
    circulo(x(v),y(a),8,c);circulo(x(v),y(a),3,blanco);
   }
   if(v===8)rotulo(445,136,'(8, 24)',20,violeta,true,83);
   rotulo(718,344,v===8?'8 unidades, igual costo':'4 unidades, S/ 16 y S/ 12',22,tinta,true,340);
  });
 }
 function parcelaMaxima(t,n){
  const a=[0,3,4,5,6,5][n],k=19;
  const y=173,w=(20-2*a)*k,h=a*k;
  unir(89,y-7,479,y-7,gris,8);
  for(let j=0;j<16;j++)unir(93+24*j,y-7,102+24*j,y-19,gris,3);
  const inicio=278-w/2,f=entrada(t/2.7);
  bloque(inicio,y,w,h,palido,3);
  unir(inicio,y,inicio,y+h*f,azul,6);
  unir(inicio+w,y,inicio+w,y+h*f,azul,6);
  unir(inicio,y+h,inicio+w*f,y+h,verde,6);
  rotulo(inicio-30,y+h/2,a+' m',21,azul,true,50);
  rotulo(278,y+h+30,(20-2*a)+' m',23,verde);
  rotulo(278,y+h/2,a*(20-2*a)+' m²',24,tinta,true,w-10);
  const X=v=>553+31*v,Y=v=>333-3.53*v;
  unir(X(0),Y(0),X(10),Y(0),gris,2);unir(X(0),Y(0),X(0),Y(56),gris,2);
  for(let v=1;v<=100*f;v++){
   const A=z=>20*z/10-2*(z/10)**2;
   unir(X((v-1)/10),Y(A(v-1)),X(v/10),Y(A(v)),violeta,4);
  }
  for(const j of [0,5,10])rotulo(X(j),Y(0)+19,j,16,gris);
  mostrar(t,2.1,()=>{
   circulo(X(a),Y(a*(20-2*a)),9,rojo);
   rotulo(710,135,'Área según el lateral',22,tinta);
   rotulo(710,283,'A = 20x − 2x²',23,violeta,true,200);
  });
 }
 function dispersion(t,n){
  const A=n===1?[5,5,5,5]:[2,4,6,8],x=v=>360+(v-5)*67;
  unir(x(1),248,x(9),248,gris,3);
  for(let j=1;j<=9;j++){unir(x(j),243,x(j),255,gris,2);rotulo(x(j),276,j,20,tinta)}
  unir(x(5),130,x(5),237,verde,3);
  A.forEach((v,i)=>{
   const y=n===1?219-24*i:((i===1||i===2)?220:163);
   const k=entrada((t-i*.25)/2);
   const u=x(5)+(x(v)-x(5))*k;
   if(n>2)unir(x(5),y,u,y,azul,3);
   circulo(u,y,10,n===1?verde:azul);
   if(n>2)mostrar(t,2.1,()=>rotulo(x(v),y-26,coma(v-5),21,violeta));
  });
  rotulo(355,324,'Media = 5',25,verde);
  rotulo(760,165,n<3?'Datos':'Desviaciones',23,tinta,true,247);
  caja(651,190,221,57,n<3?A.join('   '):'−3  −1   1   3',azul,agua,24);
  if(n>3){
   mostrar(t,1,()=>rotulo(761,275,'Cuadrados',22,tinta));
   mostrar(t,2,()=>caja(651,299,221,51,'9 + 1 + 1 + 9',violeta,claro,23));
  }
 }
 function sinReposicion(t,n){
  const resultado=n===1?null:n===2?0:n===3?1:2;
  const cod=[azul,verde],nombres=['Azul','Verde'];
  rotulo(155,144,'Al inicio',23,tinta);
  bloque(61,180,195,143,claro,19);
  for(let i=0;i<5;i++){
   const x=101+i%3*55,y=225+Math.floor(i/3)*54;
   circulo(x,y,21,cod[+(i>=3)]);
   rotulo(x,y,i<3?'A':'V',18,blanco);
  }
  rotulo(472,141,'Primera',21,gris);rotulo(774,141,'Segunda',21,gris);
  for(let i=0;i<=1;i++){
   const y=205+99*i,c=cod[i];
   const visible=resultado===i||resultado===2;
   ctx.save();ctx.globalAlpha=n===1||visible?1:.22;
   unir(275,253,397,y,c,4);
   caja(401,y-20,142,42,nombres[i]+'  '+(3-i)+'/5',c,i?palido:agua,19);
   if(n>1&&visible)for(let j=0;j<=1;j++){
    const y2=y-25+50*j,k=(j===0?3:2)-(i===j?1:0);
    ctx.save();ctx.globalAlpha=entrada((t-.4-j*.55)/1.4)*(n===5&&i!==j?.22:1);
    unir(558,y,691,y2,cod[j],3);
    caja(695,y2-19,160,38,nombres[j]+'  '+k+'/4',cod[j],j?palido:agua,18);
    ctx.restore();
   }
   ctx.restore();
  }
 }
 const escenas={colaDecimal,impuesto,ahorroSimple,medirPoste,lata,crucePrecios,parcelaMaxima,dispersion,sinReposicion};
 return (nombre,datos,segundos)=>{
  if(!Object.hasOwn(escenas,nombre))return false;
  escenas[nombre](segundos,...datos);return true;
 };
};
