// Las longitudes se comparan con enteros. Ninguna decisión depende del redondeo.
function modeloTiras(g,modalidad,etapa){
 const mcd=(a,b)=>b?mcd(b,a%b):a;
 const anticipado=g<=4;
 const fijo=modalidad==='cmp'?[[2,3,3,5],[3,4,6,8],[1,4,1,3],[4,6,2,3],[5,8,3,4],[7,10,3,5]]
 :anticipado?[[1,5,2,5,1],[5,6,2,6,-1],[3,8,3,8,1],[8,10,3,10,-1],[1,3,2,3,1],[7,8,5,8,-1]]
 :[[1,2,1,4,1],[5,6,1,3,-1],[1,3,1,4,1],[3,4,3,8,-1],[2,5,1,2,1],[1,2,1,6,-1]];
 // Generador reproducible para poder reanudar el reto tras cerrar la app.
 const pasoAleatorio=azarConSemilla(g+'-'+modalidad+'-'+etapa);
 const seleccionar=n=>Math.floor(pasoAleatorio()*n);
 function siguiente(){
  for(let i=0;i<300;i++){
   const denominador=()=>anticipado?[2,3,4,5,6,8,10][seleccionar(7)]:2+seleccionar(11);
   const b=denominador(),d=modalidad==='op'&&anticipado?b:denominador();
   const a=1+seleccionar(b-1),c=1+seleccionar(d-1),signoVisible=etapa%2?-1:1;
   const l=b*d/mcd(b,d),total=a*d+signoVisible*b*c;
   if(modalidad==='op'&&(l>12||total<=0||total>b*d||(!anticipado&&b===d)))continue;
   if(modalidad==='cmp'&&(d===b||(!seleccionar(2)&&l>24)))continue;
   return [a,b,c,d,signoVisible];
  }
  return fijo[etapa%fijo.length];
 }
 const [a,b,c,d,signoVisible=1]=fijo[etapa]||siguiente();
 const unidadTema=b*d/mcd(b,d),x=a*unidadTema/b,y=c*unidadTema/d;
 return {a,b,c,d,x,y,unit:unidadTema,sign:signoVisible,total:x+signoVisible*y,step:etapa,n:0,m:anticipado?unidadTema:Math.max(b,d),tries:0,choice:'',msg:'',win:false};
}
function tallerFracciones(){
 const g=Number(vistaActual.grade)||4;
 const panelVista=vistaActual.strips||(vistaActual.strips={mode:'free',free:{a:2,b:3,c:4,d:6}}),modalidad=panelVista.mode;
 const libre=modalidad==='free',operacion=modalidad==='op',comparar=modalidad==='cmp';
 const estadisticas=S.strips||(S.strips={});
 const idEtiqueta=g+'-'+modalidad;
 const puntaje=estadisticas[idEtiqueta]||(estadisticas[idEtiqueta]={done:0,first:0});
 const r=panelVista[modalidad]||(panelVista[modalidad]=modeloTiras(g,modalidad,puntaje.done));
 const {a,b,c,d,sign:signoVisible,win:logrado}=r;
 const relacion=(x,y)=>x<y?'&lt;':x>y?'&gt;':'=';
 const locucion=(x,y)=>x<y?'es menor que':x>y?'es mayor que':'equivale a';
 const claveComparacion=relacion(a*d,b*c);
 const simbolico=(x,y)=>x+'/'+y;
 const nombres=['','','medio','tercio','cuarto','quinto','sexto','séptimo','octavo','noveno','décimo','onceavo','doceavo'];
 const decir=(x,y)=>x+' '+nombres[y]+(x===1?'':'s');
 const repetir=(n,f)=>Array.from({length:n},(_,i)=>f(i+1)).join('');
 function modificar(funcion){
   if(logrado)return;
   funcion();r.msg='';actualizarVista();
 }
 function tira(rotuloVisible,llave,denominadorBase,tono,puedeEditar){
   const n=r[llave],m=r[denominadorBase],enCurso=puedeEditar&&!logrado;
   function pintar(i){modificar(()=>{r[llave]=i===r[llave]?i-1:i})}
   function redimensionar(numeroActual){modificar(()=>{r[denominadorBase]=numeroActual;r[llave]=Math.min(r[llave],numeroActual)})}
   const superficie=repetir(m,i=>{
     const encendido=i<=n;
     const contenidoPrincipal=encendido?'<i></i>':'';
     const clasesCSS='slice'+(encendido?' painted':'');
     return enCurso?crearBoton(contenidoPrincipal,()=>pintar(i),clasesCSS,`aria-label="${rotuloVisible}, marcar hasta ${i} de ${m}" aria-pressed="${encendido}"`):`<span class="${clasesCSS}">${contenidoPrincipal}</span>`;
   });
   const tituloVisible=decir(n,m);
   const seleccionador=enCurso?`<div class="fr-controls">${botonIcono('minus','Quitar una parte de '+rotuloVisible,()=>modificar(()=>r[llave]--),'',n?'':'disabled')}
   <div class="fr-select"><select aria-label="Divisiones de ${rotuloVisible}" ${accion(e=>redimensionar(Number(e.target.value)),'change')}>${repetir(11,i=>`<option value="${i+1}" ${m===i+1?'selected':''}>${i+1} partes</option>`)}</select>${crearIcono('chevron-down',15)}</div>
   ${botonIcono('plus','Añadir una parte de '+rotuloVisible,()=>modificar(()=>r[llave]++),'',n===m?'disabled':'')}</div>`:'';
   return `<section class="fr-strip ${tono}">
   <div class="fr-name"><span>${rotuloVisible}</span><b aria-label="${tituloVisible}">${simbolico(n,m)}</b>${seleccionador}</div>
   <div class="fr-track" role="${enCurso?'group':'img'}" aria-label="${rotuloVisible}, ${tituloVisible}">${superficie}</div></section>`;
 }
 const descripcion=libre?'Dos tiras, un mismo entero':comparar?'¿Cómo se comparan?':simbolico(a,b)+(signoVisible>0?' + ':' − ')+simbolico(c,d)+' = ?';
 const instruccion=libre?'Toca una tira para pintarla hasta ese punto. Cambia el número de partes y busca dos longitudes iguales.':comparar?'Elige el signo que va entre A y B. Las tiras completas tienen la misma longitud.':'Elige cuántas partes tendrá la última tira y pinta el resultado. Se aceptan fracciones equivalentes.';
 const pestanas=selectorSegmentado([['free','Explora'],['cmp','Compara'],['op','Calcula']],modalidad,id=>{panelVista.mode=id;actualizarVista(0)},'reader-tabs','Modos de las tiras');
 const objetivoReto=simbolico(r.total,r.unit);
 const encontrado=simbolico(r.n,r.m);
 function verificar(){
   if(logrado)return;
   if(comparar&&!r.choice){r.msg='Elige primero uno de los tres signos.';actualizarVista();return}
   r.tries++;
   r.win=comparar?r.choice===claveComparacion:r.n*r.unit===r.total*r.m;
   if(r.win){
      const porcion=comparar?r.x+' '+(r.x===r.y?'=':r.x<r.y?'<':'>')+' '+r.y:r.x+(signoVisible>0?' + ':' − ')+r.y+' = '+r.total;
      const unidadTema=nombres[r.unit]?nombres[r.unit]+'s':'partes de tamaño 1/'+r.unit;
      const razon='Al dividir cada entero en '+r.unit+' partes, A ocupa '+r.x+' y B ocupa '+r.y+'.';
      r.msg='¡Correcto! '+razon+' En '+unidadTema+', '+porcion+'.'+(operacion&&objetivoReto!==encontrado?' Tu respuesta '+encontrado+' equivale a '+objetivoReto+'.':'');
      puntaje.done++;if(r.tries===1)puntaje.first++;
      contarActividad();guardarProgreso();
   }else if(comparar){
      r.msg=r.tries===1?'Mira dónde termina cada color. La punta del signo apunta hacia la cantidad menor. Si coinciden, usa el signo igual.':'Prueba a dividir cada tira en '+r.unit+' partes iguales. A cubriría '+r.x+' y B cubriría '+r.y+'.';
   }else{
      const importe=r.n*r.unit>r.total*r.m?'más de lo necesario':'menos de lo necesario';
      const orientacion=b===d?'Mantén las '+b+' divisiones iguales y '+(signoVisible>0?'junta':'resta')+' las partes pintadas.':'Prueba con '+r.unit+' divisiones. A ocupa '+r.x+' de esas partes y B ocupa '+r.y+'.';
      r.msg='Pintaste '+importe+'. '+orientacion;
   }
   actualizarVista();
 }
 const controles=comparar?`<div class="fr-cmp" role="group" aria-label="Comparar A con B">${[['&lt;','Menor'],['=','Igual'],['&gt;','Mayor']].map(([signoVisible,nombreVisible])=>crearBoton(`<b>${signoVisible}</b><span>${nombreVisible}</span>`,()=>modificar(()=>r.choice=signoVisible),r.choice===signoVisible?'picked':'',`aria-pressed="${r.choice===signoVisible}" aria-label="${nombreVisible}" ${logrado?'disabled':''}`)).join('')}</div>`:'';
 const resultado=libre?`<div class="fr-eq" aria-live="polite"><strong>${simbolico(a,b)} ${claveComparacion} ${simbolico(c,d)}</strong><small>${a*d===b*c?'Los colores llegan al mismo punto. Las fracciones representan la misma cantidad.':a*d>b*c?'A cubre más que B. Fíjate en el largo de cada parte.':'B cubre más que A. Fíjate en el largo de cada parte.'}</small></div>`
 :`<div class="ab-note ${logrado?'win':'retry'}" role="status">${escapar(r.msg)}</div>
 ${logrado?crearBoton('Siguiente reto'+crearIcono('arrow-right',18),()=>{delete panelVista[modalidad];actualizarVista(0)},'solid wide'):crearBoton('Comprobar',verificar,'solid wide')}`;
 const subtitulo=libre?'':`<div class="line block-score"><span>Reto ${r.step+1}</span><span>${contar(puntaje.done,'resuelto')} · ${puntaje.first} al primer intento</span></div>`;
 const lectura=(operacion?'Calcula '+decir(a,b)+(signoVisible>0?' más ':' menos ')+decir(c,d):descripcion+'. A tiene '+decir(a,b)+'. B tiene '+decir(c,d))+'. '+instruccion+' '+(libre?decir(a,b)+' '+locucion(a*d,b*c)+' '+decir(c,d):r.msg);
 const hojaEjercicios=db.has('fracciones4')?filaConEnlace('Fracciones para recortar','Tiras y retos para imprimir','scissors',()=>abrirRecurso('fracciones4')):'';
 return {bar:barraInterior('Tiras de fracciones',controlLectura(lectura)),cls:'article count-sheet fr-lab',body:pestanas+subtitulo+
 `<h1 class="title">${descripcion}</h1><p class="ab-brief">${instruccion}</p>
 <div class="fr-pair">${tira('A','a','b','jade',libre)}${tira('B','c','d','purple',libre)}
 ${operacion?tira(signoVisible>0?'Suma':'Resta','n','m','amber',true):''}</div>${controles}${resultado}
 <details class="details"><summary>${crearIcono('lightbulb',18)}Cómo leer las tiras${crearIcono('chevron-down',18)}</summary>
 <p>La tira completa vale 1. El número de abajo, llamado denominador, dice en cuántas partes iguales dividimos el entero. El de arriba, el numerador, cuenta las partes pintadas.</p>
 <p>En dos tiras del mismo tamaño, una mitad ocupa el mismo largo que dos cuartos. Para sumar o restar, primero busca partes del mismo tamaño y luego opera con las cantidades de esas partes.</p></details>${hojaEjercicios}`};
}
