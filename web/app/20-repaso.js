// El repaso se programa por días de calendario locales. Un acierto antes del
// día previsto no alarga el intervalo. Los fallos y las ayudas reabren el tema.
const intervalosRepaso=[1,3,7,14,30];
function indiceDia(tiempo=Date.now()){
 const d=new Date(tiempo);
 return Math.floor(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/86400000);
}
function pendientesRepaso(a){
 return Number.isInteger(a.due)?a.due:indiceDia(a.when||Date.now())+(a.last&&!a.assist?1:0);
}
function programarRepaso(a,ok,apoyoExtra,instante){
 const hoy=indiceDia(instante);
 if(!ok||apoyoExtra){a.stage=0;a.due=hoy;return}
 const dificultad=Number.isInteger(a.stage)?a.stage:a.last&&!a.assist?1:0;
 if(!dificultad||hoy>=pendientesRepaso(a)){
  a.stage=Math.min(dificultad+1,intervalosRepaso.length);
  a.due=hoy+intervalosRepaso[a.stage-1];
 }else{a.stage=dificultad;a.due=pendientesRepaso(a)}
}
function historialRepaso(seccion,g,materia=''){
 const hoy=indiceDia();
 const elementos=[];
 for(const id of Object.keys(S.logs)){
  const q=preguntas.get(id);
  if(!q||!cursoEnPractica(q.subject,materia)||q.zone!==seccion||materia&&materia!==q.subject||seccion==='C'&&(q.grade!==g||!materiaActiva(q)))continue;
  const medida=S.logs[id],espera=pendientesRepaso(medida)-hoy;
  const apoyoExtra=medida.last&&medida.assist;
  const tipoDato=!medida.last?'error':apoyoExtra?'hint':espera<=0?'due':'next';
  elementos.push({id,q,stat:medida,type:tipoDato,wait:espera});
 }
 const prioridad={error:0,hint:1,due:2,next:3};
 return elementos.sort((a,b)=>prioridad[a.type]-prioridad[b.type]||a.wait-b.wait||a.stat.when-b.stat.when);
}
function enlaceRepaso(seccion,nombreGrado,materia=''){
 const historial=historialRepaso(seccion,nombreGrado,materia);
 const paraHoy=historial.filter(o=>o.type!=='next').length;
 const detalleTema=paraHoy?contar(paraHoy,'pregunta para hoy','preguntas para hoy'):historial.length?'Consulta cuándo volver a practicar':'Empieza con un diagnóstico por curso';
 return filaConEnlace('Mi plan de repaso',detalleTema,'calendar-days',()=>mostrar('recall',{zone:seccion,grade:nombreGrado,subject:materia}));
}
function diagnostico(z,g,t){
 const banco=seleccionarPreguntas({zone:z,grade:g,subject:t,univ:z==='A'&&!t?S.univ:'',major:z==='U'&&!t?S.major:''});
 const recientes=mezclar(banco).sort((a,b)=>(S.logs[a.id]?.tried||0)-(S.logs[b.id]?.tried||0));
 // Un primer ejercicio por unidad y, en las siguientes vueltas, otro tema de esa unidad.
 const grupos=agrupar(recientes,q=>t?(q.owner?.unit||q.topic):q.subject);
 const usados=new Set(),seleccionar=[];
 const destino=Math.min(10,banco.length);
 const claves=mezclar([...grupos.keys()]);
 while(seleccionar.length<destino){
  for(const llave of claves){
   const a=grupos.get(llave);
   if(!a.length)continue;
   let i=a.findIndex(q=>!usados.has(q.topic));
   const escogido=a.splice(Math.max(i,0),1)[0];
   usados.add(escogido.topic);seleccionar.push(escogido.id);
   if(seleccionar.length===destino)break;
  }
 }
 return seleccionar;
}
function conjuntoRepaso(elementos,n=8){
 const visitados=new Set(),renglones=[],cola=[];
 for(let linea of elementos){
  const llave=linea.q.subject+'|'+linea.q.topic;
  if(!visitados.has(llave)){visitados.add(llave);renglones.push(linea)}else cola.push(linea);
 }
 return renglones.concat(cola).slice(0,n).map(r=>r.id);
}
function vistaRepaso(){
 const z=vistaActual.zone||S.zone,g=z==='C'?vistaActual.grade||S.grade:0;
 const cursos=z==='C'?clasesDelGrado(g):z==='A'?areasPractica:cursosUniversidad;
 const subtitulo=vistaActual.subject||'';
 const coleccion=historialRepaso(z,g,subtitulo),porResolver=coleccion.filter(t=>t.type!=='next');
 const proximos=coleccion.filter(t=>t.type==='next');
 const porFecha=new Map();
 for(const elemento of coleccion){
   const llave=Math.max(0,elemento.wait);porFecha.set(llave,(porFecha.get(llave)||0)+1);
 }
 const elegido=vistaActual.day||0;
 const seleccionar=elegido===0?porResolver:proximos.filter(t=>t.wait===elegido);
 const hoy=new Date();hoy.setHours(12,0,0,0);
 function fecha(desfase){
   const d=new Date(hoy);d.setDate(hoy.getDate()+desfase);return d;
 }
 function signoVisible(d){
   if(!d)return 'Hoy';if(d===1)return 'Mañana';
   return fecha(d).toLocaleDateString('es-PE',{day:'numeric',month:'short'});
 }
 function optar(x){vistaActual.day=x;vistaActual.take=15;actualizarVista()}
 const agrupacion=agrupar(seleccionar,linea=>linea.q.subject+'|'+linea.q.topic);
 const dias=Array.from({length:7},(_,k)=>{
   const marcaTiempo=fecha(k),n=porFecha.get(k)||0;
   const descripcion=(k===0?'Hoy':fechaCorta(marcaTiempo))+', '+contar(n,'pregunta');
   return crearBoton(`<span>${['D','L','M','M','J','V','S'][marcaTiempo.getDay()]}</span><b>${marcaTiempo.getDate()}</b>
    <i>${n||'·'}</i>`,()=>optar(k),'recall-date '+(elegido===k?'picked':''),`aria-label="${escapar(descripcion)}" aria-pressed="${elegido===k}"`);
 }).join('');
 const introduccion=z==='C'?nombreGrado(g):z==='A'?'Admisión':'Universidad';
 const criterio=subtitulo|| (z==='C'?'Varios cursos':z==='A'?(db.get(S.univ)||{}).short||'Admisión':(db.get(S.major)||{}).name||'Universidad');
 const primero=()=>iniciarPrueba(diagnostico(z,g,subtitulo),'Diagnóstico · '+criterio,z,'exam',0);
 const sesion=()=>iniciarPrueba(conjuntoRepaso(seleccionar),(elegido?'Práctica adelantada':'Repaso de hoy')+' · '+(subtitulo||etiquetaSeccion[z]),z,'learn',0);
 function tarjetaFila(renglones){
   const primero=renglones[0],q=primero.q;
   const rotuloVisible=primero.type==='hint'?'Con ayuda':primero.type==='error'?'Por corregir':primero.type==='due'?'Vuelve a intentarlo':'Programado';
   const memoriaRepaso=q.lesson?()=>abrirRecurso(q.lesson):()=>abrirRecurso(q.id,{reveal:true});
   const practica=()=>iniciarPrueba(renglones.map(r=>r.id),q.topic,z,'learn');
   return `<section class="recall-row">
    <div class="line"><span class="recall-reason ${primero.type}">${rotuloVisible}</span><small>${contar(renglones.length,'pregunta')}</small></div>
    <h3>${escapar(q.topic)}</h3>
    <small>${escapar(q.subject)} · ${escapar(fechaCorta(primero.stat.when))}</small>
    <div class="row-buttons">${crearBoton(crearIcono('book-open',16)+(q.lesson?'Estudiar':'Ver solución'),memoriaRepaso,'plain')}
     ${crearBoton('Practicar'+crearIcono('arrow-right',16),practica,'plain')}</div></section>`;
 }
 const despues=sinRepetidos(proximos.filter(x=>x.wait>6).map(x=>x.wait));
 const seccionPosterior=!despues.length?'':`<details class="details"><summary>${crearIcono('calendar',19)}Después de esta semana${crearIcono('chevron-down',18)}</summary>
 <div class="lines">${despues.map(n=>filaConEnlace(signoVisible(n),contar(porFecha.get(n),'pregunta'),'calendar-check',()=>{vistaActual.day=n;vistaActual.take=15;actualizarVista(0)})).join('')}</div></details>`;
 const tituloVisible=!coleccion.length?'Conoce tu punto de partida':!elegido?'Para hoy':signoVisible(elegido);
 const contenidoPrincipal=!seleccionar.length?`<div class="recall-free"><b>${!coleccion.length?'Prueba inicial':elegido?'Día libre de repasos':'Estás al día'}</b>
 <p>${!coleccion.length?'Resuelve hasta diez preguntas de distintos temas, sin reloj ni pistas. Podrás revisar tus aciertos y elegir qué estudiar después.':(proximos.length?'La próxima fecha con preguntas es '+signoVisible(proximos[0].wait).toLowerCase()+'. ':'')+'Si quieres explorar otros temas, haz una prueba inicial.'}</p>
 ${crearBoton('Iniciar diagnóstico',primero,'solid wide')}</div>`:
 `<p class="small">${contar(seleccionar.length,'pregunta','preguntas')} en ${contar(agrupacion.size,'tema')}. ${elegido?'Puedes adelantar la práctica sin cambiar la fecha si aciertas sin ayuda.':'Empezamos con los errores y las preguntas que resolviste con ayuda.'}</p>
 ${crearBoton(crearIcono('play',18)+(elegido?'Practicar antes':'Empezar repaso')+' ('+Math.min(8,seleccionar.length)+')',sesion,'solid wide')}
 ${paginar([...agrupacion.values()],tarjetaFila,'recall-items',15)}
 ${crearBoton('Hacer otro diagnóstico',primero,'plain wide')}`;
 return {bar:barraInterior('Mi plan de repaso'),cls:'article recall',body:`
 <div class="line"><span class="tag">${escapar(introduccion)}</span><small>${coleccion.length?contar(coleccion.length,'pregunta vista','preguntas vistas'):'Primera práctica'}</small></div>
 ${selector('Curso',[['','Todos los cursos'],...cursos.map(t=>[t,t])],subtitulo,x=>{vistaActual.subject=x;optar(0)},'recall-course')}
 ${coleccion.length?`<div class="recall-week" role="group" aria-label="Preguntas por día">${dias}</div>`:''}
 ${encabezado(tituloVisible)}${contenidoPrincipal}${seccionPosterior}
 <details class="details"><summary>${crearIcono('info',18)}Cómo se eligen las fechas${crearIcono('chevron-down',18)}</summary>
 <p>Si fallas, dejas una pregunta en blanco o usas una pista o una ficha, podrás repasarla hoy. Cada acierto sin ayuda el día previsto o después amplía el intervalo. Primero será de un día, luego de 3, 7, 14 y hasta 30 días.</p>
 <p>El número bajo cada fecha indica cuántas preguntas toca revisar. Tu historial se queda en este dispositivo. El diagnóstico sirve para organizar tu práctica y no otorga una nota oficial.</p></details>`};
}
