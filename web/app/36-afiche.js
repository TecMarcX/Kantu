// Los paisajes de esta mesa de trabajo son ilustraciones originales de Kantu.
const tintasAfiche=[
 ['Noche','#112d39'],['Marfil','#fff4d9'],['Hoja','#00745d'],['Sol','#ffc04d'],
 ['Ladrillo','#ae392a'],['Niebla','#a8e0e2'],['Uva','#583264'],['Flor','#f59289']
];
const paisajesAfiche=['Costa','Andes','Amazonía'];
const modelosAfiche=[
 ['Cuidemos el mar','Día de limpieza de playas','Sábado · 9 a. m. · Punto de encuentro'],
 ['Arte en la plaza','Muestra de nuestra comunidad','Viernes · 4 p. m. · Patio del colegio'],
 ['Voces del río','Festival escolar de narración','Martes · 3 p. m. · Biblioteca escolar']
];
const ejemplosAfiche=[[0,5],[1,4],[1,2]];
function nuevoAfiche(paisaje){
 const [titulo,lema,pie]=modelosAfiche[paisaje], [tinta,fondo]=ejemplosAfiche[paisaje];
 return {titulo,lema,pie,tinta,fondo,paisaje,centro:false};
}
function luzAfiche(hex){
 const [r,v,a]=[1,3,5].map(p=>{
  const c=parseInt(hex.slice(p,p+2),16)/255;
  return c<=.04045?c/12.92:((c+.055)/1.055)**2.4;
 });
 return .2126*r+.7152*v+.0722*a;
}
function razonAfiche(a,b){
 const x=luzAfiche(tintasAfiche[a][1]), y=luzAfiche(tintasAfiche[b][1]);
 return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);
}
function cifraContraste(r){
 // Se trunca para que un valor inferior al umbral nunca parezca superarlo.
 return String(Math.floor(r*100+1e-9)/100).replace('.',',')+' a 1';
}
function paisajeDeAfiche(g,tema){
 const plano=(tinta,trazo)=>{g.fillStyle=tinta;g.fill(new Path2D(trazo))};
 const linea=(color,ancho,trazo)=>{g.strokeStyle=color;g.lineWidth=ancho;g.stroke(new Path2D(trazo))};
 const caja=(t,x,y,w,h)=>{g.fillStyle=t;g.fillRect(x,y,w,h)};
 const rueda=(color,x,y,r)=>{g.beginPath();g.fillStyle=color;g.arc(x,y,r,0,2*Math.PI);g.fill()};
 const aves=(color,x,y,n)=>{
  g.save();g.translate(x,y);g.scale(n,n);
  plano(color,'M0 0 Q36 -5 55 14 Q78 -5 114 4 Q71 7 54 27 Q38 7 0 0');
  g.restore();
 };
 const crema='#fff5d6',azul='#0d394d';
 g.save();g.beginPath();g.rect(0,0,800,490);g.clip();
 if(tema===0){
  caja('#ffab68',0,0,800,490);rueda('#ffe891',560,184,145);
  plano('#ed734e','M0 72L80 167 151 206 203 212 263 245H0Z');
  plano('#b64f48','M0 94L92 244H0ZM800 130L740 210 680 221 631 244 800 251Z');
  caja('#3cbbbd',0,240,800,252);
  for(const [x,y,w]of [[470,248,185],[529,264,91],[424,286,184],[458,327,87],[416,346,58]])caja(crema,x,y,w,4);
  plano('#127586','M0 274 Q61 248 214 288 T568 280 Q718 240 800 282 V490 H0Z');
  plano('#218f95','M0 354 Q200 265 464 346 T800 327 V490H0Z');
  // Embarcación de vela y reflejo.
  plano('#092f46','M186 302H451L416 342H227Z');
  caja(azul,303,72,5,231);
  plano(crema,'M295 90L213 288H295Z');
  plano('#f7593c','M317 117L415 288H317Z');
  plano('#f9bd3e','M317 203L368 261H317Z');
  plano('#ffc645','M301 73L247 87 301 98Z');
  plano('#103d55','M0 337 Q149 394 318 355 Q487 319 616 355 Q679 379 800 353 V490 H0Z');
  plano('#127586','M0 425 Q223 363 369 419 T800 404 V490 H0Z');
  linea('#a6e5d4',4,'M39 330q43 -19 103 -13 M159 386q67 -4 139 -18 M497 394q84 -11 170 15 M183 453Q307 420 412 458 M606 315Q680 297 744 311');
  aves(azul,43,57,.95);aves(azul,135,110,.55);aves(azul,559,69,.81);aves(azul,645,120,.57);
 }else if(tema===1){
  caja('#92d7e2',0,0,800,490);rueda('#ffcb5d',548,128,103);
  plano('#fff5d6','M0 100H167Q182 87 203 100H291Q229 68 160 79Q113 42 84 76Q39 60 0 77Z M595 188H800V145Q760 133 738 154Q684 147 650 171Z');
  plano('#8b83a9','M0 283L184 107L259 156L353 101L470 202L578 143L708 68L800 143V490H0Z');
  plano('#555880','M0 265L113 206L172 220L354 42L580 271L800 151V490H0Z');
  plano('#2a5069','M354 42L406 267L285 312L185 318Z M708 68L800 143V245L619 258Z');
  plano(crema,'M235 158L354 42L461 150L392 125L385 179L339 120L320 147L299 131Z M648 100L708 68L765 115L698 93L685 116Z');
  plano('#339573','M0 187Q319 215 562 365L800 215V490H0Z');
  plano('#edb741','M0 237Q235 242 535 396L566 432Q210 306 0 301Z');
  plano('#bc633e','M0 279Q245 305 527 432L394 470L0 324Z');
  plano('#30624e','M0 311Q291 382 424 485V490H0ZM800 182Q605 204 431 353L215 490H800Z');
  plano('#68a850','M800 277Q563 261 268 490H800Z');
  for(let i=0;i<5;i++)linea(i%2?'#156154':'#efaa44',15,`M800 ${298+49*i}Q622 ${268+59*i} ${299+i*102} 490`);
  // Casas de adobe escalonadas.
  for(const [x,y,k]of [[114,319,.71],[189,304,1],[335,357,.64],[48,374,.9],[232,404,.77]]){
   g.save();g.translate(x,y);g.scale(k,k);
   caja('#ffe8bb',0,0,75,61);caja('#e59963',75,0,36,61);
   plano('#fff4d8','M0 0L37 -41L75 0Z');
   plano('#ac4031','M37 -41H73L118 0H75Z');linea('#802c22',6,'M-5 1L37 -41L78 1');
   caja(azul,29,23,18,38);caja(azul,86,18,12,15);g.restore();
  }
  aves(azul,453,63,.55);aves(azul,525,99,.75);
 }else{
  caja('#f6cb6c',0,0,800,490);rueda('#fff3bf',324,154,121);
  plano('#80a65a','M0 167Q98 103 193 173Q292 129 355 200Q477 144 561 172Q743 69 813 109L820 490H0Z');
  plano('#13856a','M0 162Q141 169 354 232L463 232Q690 169 800 137V490H0Z');
  plano('#7cddce','M338 228 C670 227 592 268 429 291 C203 330 469 350 808 374 L800 490H40Q-100 310 382 274Q595 247 338 228');
  linea(crema,5,'M188 354Q267 311 350 309 M214 389Q275 378 341 386 M434 409Q506 414 556 424 M468 257H510');
  plano('#0a4e49','M0 233 Q217 242 230 269Q92 268 0 345Z M800 256 Q631 255 462 314L800 355Z');
  const palma=(x,y,k,lado)=>{
   g.save();g.translate(x,y);g.scale(lado*k,k);
   plano('#163b39','M-5 8Q32 145 -13 316H17Q47 157 5 -5Z');
   for(let i=0;i<7;i++){
    g.save();g.rotate(i*.63-2.25);
    plano(i%2?'#0e5d4b':'#163b39','M0 0Q100 -105 187 7L136 -8L160 13L94 -9L121 14L74 -3L91 13L0 5Z');g.restore();
   }g.restore();
  };
  palma(63,123,.96,1);palma(732,80,1.31,-1);palma(584,177,.51,1);
  plano('#163b39','M0 279Q128 351 158 490H0ZM800 281Q640 354 580 490H800Z');
  for(let i=0;i<5;i++){
   for(const lado of [-1,1]){
    g.save();g.translate(lado<0?800:0,490);g.scale(lado,1);g.rotate(-i*.33);
    plano(i%2?'#188c6d':'#4ea756','M0 0Q134 -93 219 -11Q151 33 0 2Z');linea('#0c6451',3,'M0 0Q120 -27 201 -13');g.restore();
   }
  }
  aves('#943924',227,126,.8);aves('#c54234',359,90,.61);aves('#0d5149',364,145,.45);
 }
 g.restore();
}
function trazarAfiche(lienzo,d,ancho=1200){
 lienzo.width=ancho;lienzo.height=ancho*1.25;
 const g=lienzo.getContext('2d');
 const tinta=tintasAfiche[d.tinta][1],fondo=tintasAfiche[d.fondo][1];
 g.scale(ancho/800,ancho/800);
 g.fillStyle=fondo;g.fillRect(0,0,800,1000);
 g.save();g.translate(0,369);paisajeDeAfiche(g,d.paisaje);g.restore();
 g.fillStyle=tinta;g.textAlign=d.centro?'center':'left';g.textBaseline='alphabetic';
 const x=d.centro?400:44;
 const limpio=t=>t.trim().replace(/\s+/g,' ');
 function escribir(frase,y,tam,peso,familia='DM'){
  let final=tam;
  const fuente=()=>{g.font=peso+' '+final+'px '+familia+', sans-serif'};
  fuente();
  const w=g.measureText(frase).width;
  if(w>708){final=Math.floor(708*tam/w);fuente()}
  g.fillText(frase,x,y,708);
 }
 const titulo=limpio(d.titulo).toUpperCase();
 // Se prueban todos los saltos entre palabras para equilibrar las dos líneas.
 g.font='800 103px Jakarta, sans-serif';
 const medida=t=>g.measureText(t).width;
 let partes=[titulo],anchoMayor=medida(titulo);
 if(anchoMayor>708){
  const palabras=titulo.split(' ');
  for(let i=1;i<palabras.length;i++){
   const a=palabras.slice(0,i).join(' '), b=palabras.slice(i).join(' '), w=Math.max(medida(a),medida(b));
   if(w<anchoMayor){partes=[a,b];anchoMayor=w}
  }
 }
 escribir(limpio(d.lema),69,34,650);
 g.fillRect(d.centro?352:x,99,96,6);
 if(partes.length===1)escribir(titulo,264,145,800,'Jakarta');
 else{
  const altura=Math.min(99,Math.floor(708*103/anchoMayor));
  escribir(partes[0],216,altura,800,'Jakarta');
  escribir(partes[1],216+altura*1.1,altura,800,'Jakarta');
 }
 escribir(limpio(d.pie),945,38,760);
 lienzo.setAttribute('aria-label',[d.lema,d.titulo,'Paisaje de '+paisajesAfiche[d.paisaje],d.pie].filter(Boolean).join('. '));
 return lienzo;
}
function pngDeAfiche(d){
 const lienzo=document.createElement('canvas');
 const png=trazarAfiche(lienzo,d).toDataURL('image/png').split(',')[1];
 return png&&png.length<=2000000?png:'';
}
function enlaceAfiche(grado){
 return filaConEnlace('Diseña un afiche','Crea tu composición y prueba el contraste del texto','paintbrush',()=>mostrar('afiche',{zone:'C',grade:grado}));
}
function desafioDeAfiche(numero){
 const fase=Math.floor(numero/8)%2;
 const fondo=[1,0,3,4,7,6,5,2][numero%8],meta=fase?7:4.5;
 const razon=i=>razonAfiche(i,fondo);
 const tintas=tintasAfiche.map((_,i)=>i).filter(i=>i!==fondo).sort((i,j)=>razon(j)-razon(i));
 const aptas=tintas.filter(i=>razon(i)>=meta),otras=tintas.filter(i=>razon(i)<meta);
 const objetivo=aptas.length?meta:4.5;
 const buenas=tintas.filter(i=>razon(i)>=objetivo),malas=otras.filter(i=>razon(i)<objetivo);
 const clave=buenas[(numero+Math.floor(numero/16))%buenas.length],opciones=[malas[0],malas[malas.length-1]];
 opciones.splice((numero*5+1+Math.floor(numero/16))%3,0,clave);
 return {numero,fondo,meta:objetivo,clave,opciones,marcadas:[],bien:false};
}
function tallerAfiche(){
 const grado=vistaActual.grade||8;
 const trabajos=S.afiches||(S.afiches={});
 const libro=trabajos[grado]||(trabajos[grado]={hojas:[nuevoAfiche(1),nuevoAfiche(2)],actual:0,resueltos:0,primero:0});
 const d=libro.hojas[libro.actual];
 const apartado=vistaActual.parte||'texto',enJuego=apartado==='practica';
 const proximo=vistaActual.retoAfiche||(vistaActual.retoAfiche=desafioDeAfiche(libro.resueltos));
 const {fondo,opciones,meta,marcadas,bien,clave}=proximo;
 const nombre=i=>tintasAfiche[i][0];
 const poner=()=>guardarProgreso();
 const modificar=(cambio,y=window.scrollY)=>{Object.assign(d,cambio);poner();actualizarVista(y)};
 const redibujar=()=>{
  const c=$('#afi-lienzo');
  if(!c)return;
  if(enJuego){
   const ejemplo=nuevoAfiche(proximo.numero%3);
   ejemplo.fondo=fondo;ejemplo.tinta=marcadas.length?marcadas[marcadas.length-1]:fondo;
   trazarAfiche(c,ejemplo,800);
   if(!marcadas.length)c.setAttribute('aria-label','Afiche sin tinta. Fondo '+nombre(fondo)+'. Elige un color para poder leerlo.');
  }else trazarAfiche(c,d,800);
 };
 function guardar(){
  if(!d.titulo.trim())return mensajeCorto('Escribe el título del afiche.');
  const png=pngDeAfiche(d);
  if(!png)return mensajeCorto('No se pudo crear el archivo. Prueba con un texto más corto.');
  if(esAndroid){window.Kantu.afiche(png);return}
  const a=document.createElement('a');a.href='data:image/png;base64,'+png;a.download='Mi afiche de Kantu.png';a.click();
 }
 function revisar(){
  if(razonAfiche(d.tinta,d.fondo)<4.5)confirmarAccion('Contraste bajo','Parte del texto puede perderse al ver el afiche en pequeño. Puedes ajustar la tinta en Color o guardar esta versión para compararla.','Guardar igual',guardar);
  else guardar();
 }
 const pestañas=selectorSegmentado([['texto','Diseño'],['paleta','Color'],['practica','Reto']],apartado,parte=>{vistaActual.parte=parte;actualizarVista(0)},'afi-opciones','Actividad');
 const hojas=selectorSegmentado([[0,'Afiche A'],[1,'Afiche B']],libro.actual,n=>{libro.actual=n;poner();actualizarVista(0)},'afi-hojas','Borrador');
 const elegirPais=selectorSegmentado(paisajesAfiche.map((x,i)=>[i,x]),d.paisaje,i=>modificar({paisaje:i}),'afi-paisajes','Paisaje');
 function edicion(){
  const campos=[['titulo','Título',30],['lema','Frase inicial',36],['pie','Datos de la actividad',42]];
  const campo=([k,n,max])=>`<label for="afi-${k}">${n}</label><input type="text" autocomplete="off" id="afi-${k}" maxlength="${max}" value="${escapar(d[k])}" ${accion(e=>{d[k]=e.target.value;poner();redibujar()},'input')}>`;
  return `${elegirPais}<div class="afi-campos">${campos.map(campo).join('')}</div>
   <p class="fine">Usa datos ficticios. Tus dos borradores se guardan en este dispositivo.</p>
   ${selectorSegmentado([[false,'A la izquierda'],[true,'Al centro']],d.centro,centro=>modificar({centro}),'afi-alinea','Alineación de los textos')}
   <div class="afi-acciones">${crearBoton(crearIcono('copy',18)+' Copiar al '+(libro.actual?'A':'B'),()=>{
     confirmarAccion('Copiar este diseño','Se reemplazará el otro borrador. Así podrás cambiar un detalle y comparar los resultados.','Copiar',()=>{libro.actual=1-libro.actual;libro.hojas[libro.actual]={...d};poner();actualizarVista(0)})},'ghost')}
   ${crearBoton(crearIcono('rotate-ccw',18)+' Usar ejemplo',()=>confirmarAccion('Usar textos del ejemplo','Se reemplazarán el texto y los colores de este borrador con el ejemplo de '+paisajesAfiche[d.paisaje]+'.','Usar ejemplo',()=>modificar(nuevoAfiche(d.paisaje),0)),'ghost')}</div>`;
 }
 function contraste(){
  const r=razonAfiche(d.tinta,d.fondo);
  const resultado=r>=7?'Contraste alto':r>=4.5?'Alcanza la meta':'Contraste bajo';
  const indicacion=r>=7?'También alcanzas la referencia de 7 a 1 para texto pequeño.':r>=4.5?'Alcanzas la referencia de 4,5 a 1. Prueba llegar a 7 a 1.':'Prueba una tinta más '+(luzAfiche(tintasAfiche[d.fondo][1])>.179?'oscura':'clara')+' para llegar a 4,5 a 1.';
  return `<div class="afi-resultado ${r>=4.5?'apto':''}" role="status"><span class="afi-muestra" aria-hidden="true" style="background:${tintasAfiche[d.fondo][1]};color:${tintasAfiche[d.tinta][1]}">Aa</span><strong>${resultado} · ${cifraContraste(r)}</strong><p>${indicacion}</p></div>`;
 }
 function paleta(){
  const elegir=(k,t)=>`<div class="afi-muestras" role="group" aria-label="${t}"><p>${t} · ${nombre(d[k])}</p>${tintasAfiche.map(([n,hex],i)=>crearBoton('<i style="background:'+hex+'"></i>',()=>modificar({[k]:i}),'','aria-label="'+t+' '+n+'" aria-pressed="'+(i===d[k])+'"')).join('')}</div>`;
  return contraste()+elegir('tinta','Tinta')+elegir('fondo','Fondo')+crearBoton(crearIcono('repeat-2',18)+' Intercambiar colores',()=>modificar({tinta:d.fondo,fondo:d.tinta}),'ghost afi-cambio');
 }
 function practica(){
  function probar(i){
   if(bien||marcadas.includes(i))return;
   marcadas.push(i);
   if(i===clave){
    proximo.bien=true;libro.resueltos++;
    if(marcadas.length===1)libro.primero++;
    poner();
   }
   actualizarVista();
  }
  const botones=opciones.map(i=>{
   const vista=marcadas.includes(i)||bien;
   const texto=vista?cifraContraste(razonAfiche(fondo,i)):'Probar';
   const marca=vista&&i===clave?crearIcono('circle-check',22):'';
   return crearBoton('<i style="background:'+tintasAfiche[i][1]+'"></i><b>'+nombre(i)+'</b>'+marca+'<span>'+texto+'</span>',()=>probar(i),'afi-tinta',vista?'disabled':'');
  }).join('');
  const luminosa=luzAfiche(tintasAfiche[fondo][1])>.179;
  const explicacion=bien?'La tinta '+nombre(clave)+' sobre el fondo '+nombre(fondo)+' alcanza '+cifraContraste(razonAfiche(fondo,clave))+'. Verifica los demás valores para comparar.':'La tinta elegida se acerca demasiado a la luminosidad del fondo. Prueba un tono más '+(luminosa?'oscuro.':'claro.');
  return `<div class="afi-nota"><b>Fondo ${nombre(fondo)}</b><p>¿Qué tinta alcanza por lo menos ${cifraContraste(meta)} de contraste?</p></div>
    ${botones}
    ${marcadas.length?'<div class="afi-resultado '+(bien?'apto':'')+'" role="status"><strong>'+(bien?'¡Lograste la meta!':'Aún falta contraste')+'</strong><p>'+explicacion+'</p></div>':''}
    ${bien?crearBoton('Siguiente reto '+crearIcono('arrow-right',20),()=>{vistaActual.retoAfiche=null;actualizarVista(0)},'solid afi-sigue'):''}
    <p class="fine">Retos resueltos · ${libro.resueltos} &nbsp; Al primer intento · ${libro.primero}</p>`;
 }
 return {
  bar:barraInterior('Diseña un afiche',enJuego?'':botonIcono('download','Guardar afiche como imagen',revisar)),
  cls:'article afi-estudio',
  body:pestañas+`<div class="afi-area"><section class="afi-cabina">
   ${enJuego?'':hojas}
   <div class="afi-tablero"><canvas id="afi-lienzo" width="800" height="1000" role="img"></canvas></div>
   </section>
   <section class="afi-mesa">${enJuego?practica():apartado==='texto'?edicion():paleta()}
    ${enJuego?'':crearBoton(crearIcono('download',20)+' Guardar imagen PNG',revisar,'solid afi-sigue')}
   </section>
  </div>
  <details class="details"><summary>${crearIcono('lightbulb',20)} Cómo revisar tu afiche ${crearIcono('chevron-down',20)}</summary>
   <p>Imagina que alguien pasa frente a tu afiche. ¿Qué leerá primero? Escribe un título corto, añade una invitación y completa los datos de la actividad.</p>
   <p>Haz una copia en la otra hoja. Cambia solo la alineación o el color, alterna los dos borradores y explica cuál comunica mejor tu idea.</p>
   <p>El contraste compara la luz de la tinta y del fondo. Va de 1 a 1 para dos colores de igual luminancia a 21 a 1 para el blanco y el negro. Para texto pequeño en pantalla, la guía peruana recomienda al menos 4,5 a 1 y sugiere llegar a 7 a 1.</p>
   <p>Kantu mide el contraste de las letras con el fondo liso. Revisa también el tamaño, el orden del mensaje y cómo queda una impresión de prueba.</p>
   ${enlaceExterno('Guía peruana de contraste de color','https://guias.servicios.gob.pe/accesibilidad/ofimatica-accesible/contraste','Servicios digitales del Estado peruano')}
  </details>`,
  after(){
   redibujar();
   const hoja=$('#afi-lienzo');
   if(document.fonts)document.fonts.ready.then(()=>{if(hoja.isConnected)redibujar()});
  }
 };
}
