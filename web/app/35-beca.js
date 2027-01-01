// Cronograma de selección del artículo 11 de las bases de Beca 18 de 2027.
// Las RDE 180 y 182 de 2026 modificaron disposiciones de preselección.
const calendarioBeca27=[
 ['Postulación','7 ene. al 25 feb.','7 al 30 abr.'],
 ['Subsanación','15 feb. al 8 mar.','19 abr. al 10 may.'],
 ['Revisión','15 feb. al 15 mar.','19 abr. al 17 may.'],
 ['Resultados','22 mar.','24 may.'],
 ['Aceptación','23 al 29 mar.','25 al 31 may.'],
 ['Relación de becarios','30 mar.','1 jun.']
];
const tareasBeca27=[
 ['Confirma tu preselección','La etapa de selección está dirigida a quienes obtuvieron la condición de preseleccionado. Consulta tu resultado y tu modalidad en Pronabec.',36],
 ['Comprueba tu ingreso','Revisa que tu institución, sede y carrera sean elegibles. Solicita la constancia o certificado de ingreso para iniciar estudios en el año académico 2027.',38],
 ['Revisa el expediente','Contrasta tus documentos de egreso, rendimiento y condiciones de la modalidad con la tabla de requisitos. Revisa los impedimentos y los anexos que te correspondan.',37],
 ['Confirma el registro en el portal','Sigue las indicaciones de firma de Pronabec y verifica el estado de tu postulación. Si eres menor de edad, coordina el trámite con tu representante.',37],
 ['Consulta el buzón del SIBEC','Revisa las observaciones durante la postulación y después del envío. El periodo para subsanar empieza antes del cierre de postulaciones. Responde dentro del plazo que corresponda.',43],
 ['Revisa el resultado y la aceptación','Si te seleccionan, completa a tiempo la aceptación y el Compromiso de Servicio al Perú. Si eres menor de edad, tu representante debe firmar. Comprueba después la relación oficial de becarios.',49]
];
function enlaceBasesBeca27(n,t){
 return filaConEnlace(t,'Bases de Pronabec · Pág. '+n+' del PDF','file-text',()=>abrirRecurso('pub_prb11',{sourcePage:n}));
}
function datosBeca27(){
 const datos=S.beca2027||(S.beca2027={});
 datos.momento=datos.momento===2?2:1;
 for(const i of [1,2])if(!Array.isArray(datos[i]))datos[i]=[];
 return datos;
}
function portadaGuia27(){
 const datos=datosBeca27(),m=datos.momento,hechas=tareasBeca27.filter((t,i)=>datos[m][i]).length;
 return `<div class="lines b27-puertas">
   ${filaConEnlace('Mi lista de postulación','Convocatoria 2027 · '+hechas+' de 6 pasos revisados','calendar-days',()=>mostrar('guiaBeca',{zone:'A'}))}
   ${filaConEnlace('Calcula un puntaje de práctica','Examen y criterios de selección 2027','calculator',()=>mostrar('puntajeBeca',{zone:'A'}))}
 </div>`;
}
function guiaPostulacion27(){
 const datos=datosBeca27(),m=datos.momento;
 const contador=()=>tareasBeca27.filter((t,i)=>datos[m][i]).length;
 function elegir(i){
  datos.momento=i;guardarProgreso();actualizarVista();
  document.querySelector('[data-beca-momento="'+i+'"]').focus({preventScroll:true});
 }
 function avance(){
  return `<div class="line"><b>Mi revisión</b><strong>${contador()} de 6 pasos</strong></div>${barraAvance(contador(),6,'Pasos que ya revisé')}`;
 }
 function marcar(i,el){
  datos[m][i]=el.checked;guardarProgreso();
  $('#b27-avance').innerHTML=avance();
 }
 return {bar:barraInterior('Beca 18 · 2027'),cls:'article',body:`
  <section class="b27-cabecera">
   ${crearEtiqueta('Pronabec · Selección','graduation-cap')}
   <h1 class="title">Mi lista de postulación</h1>
   <p>Primero comprueba tu preselección. Para la siguiente etapa necesitas acreditar que ingresaste a una institución, sede y carrera elegibles.</p>
  </section>
  <div role="group" aria-label="Momento de selección" class="b27-control">
   ${[1,2].map(i=>crearBoton(i===1?'Primer momento':'Segundo momento',()=>elegir(i),'',`aria-pressed="${i===m}" data-beca-momento="${i}"`)).join('')}
  </div>
  <div class="b27-fechas" aria-live="polite">
   <div><span>${crearIcono('calendar-days',18)} Postulación 2027</span><b>${calendarioBeca27[0][m]}</b></div>
   <dl>${calendarioBeca27.slice(1).map(([titulo,...par])=>`<div><dt>${titulo}</dt><dd>${par[m-1]}</dd></div>`).join('')}</dl>
  </div>
  <p class="fine">Calendario de las bases consultadas el 1 de enero de 2027. Confirma con Pronabec los cambios de fecha, los horarios de cierre y las condiciones para cada momento.</p>
  <div class="lines">${enlaceBasesBeca27(17,'Ver el cronograma original')}
   ${enlaceExterno('Convocatoria de Pronabec','https://www.pronabec.gob.pe/beca-18/','Verifica bases, cambios y canales de atención')}</div>
  <section class="b27-lista">
   <div id="b27-avance" aria-live="polite">${avance()}</div>
   <p class="fine">Marca lo que revisaste en este momento de selección. Las marcas se guardan en este dispositivo. El trámite se realiza en Pronabec.</p>
   ${tareasBeca27.map(([titulo,detalle,pag],i)=>`<div class="b27-tarea">
     <label><input type="checkbox" ${datos[m][i]?'checked':''} ${accion((e,el)=>marcar(i,el),'change')}><span>${titulo}</span></label>
     <p>${detalle}</p>
     ${crearBoton('Ver pág. '+pag+' de las bases '+crearIcono('arrow-right',16),()=>abrirRecurso('pub_prb11',{sourcePage:pag}),'b27-ver')}
   </div>`).join('')}
  </section>
  <div class="lines">
   ${enlaceExterno('Ir al módulo SIBEC de 2027','https://becas.pronabec.gob.pe/beca18-2027','Solo en el sitio oficial de Pronabec')}
   ${filaConEnlace('Puntaje de práctica','Comprende el cálculo con un ejemplo','calculator',()=>mostrar('puntajeBeca',{zone:'A'}))}
  </div>
  <p class="fine">La selección depende de los requisitos, el orden de mérito y las vacantes. Los pasos de Kantu son una guía de estudio y organización. Nunca necesitas escribir aquí tu DNI, contraseña ni datos de tu familia.</p>`};
}

// Datos solo para el ejemplo que está en pantalla. Las notas personales no se archivan.
function calcularPuntajeBeca27({lectura,matematica,modalidad,condiciones,gestion,regional}){
 const aciertos=lectura+matematica;
 const examen=aciertos*2,umbral=modalidad===0?84:66;
 const base=examen+condiciones;
 const total=base+gestion+regional;
 return {aciertos,examen,umbral,faltan:Math.max(0,(umbral-examen)/2),base,total};
}
function simuladorBeca27(){
 const v=vistaActual;
 const origen=v.pruebaBeca;
 const ejemplo=()=>origen?{lectura:origen.lectura,matematica:origen.matematica,modalidad:0,condiciones:0,gestion:10,regional:0}:{lectura:24,matematica:21,modalidad:0,condiciones:6,gestion:10,regional:15};
 const caso=v.ejemploBeca||(v.ejemploBeca=ejemplo());
 function elegir(clave,valor){
  caso[clave]=Number(valor);
  $('#b27-suma').innerHTML=resumen();
 }
 function desplegable(clave,titulo,opciones){
  return `<label><span>${titulo}</span><select ${accion((e,el)=>elegir(clave,el.value),'change')} data-factor="${clave}">
    ${opciones.map(([n,t])=>`<option value="${n}" ${n===caso[clave]?'selected':''}>${escapar(t)}</option>`).join('')}
  </select></label>`;
 }
 function numeros(maximo,palabra){
  return Array.from({length:maximo+1},(_,i)=>[i,palabra?i+' '+(i===1?'punto':'puntos'):i+' de '+maximo]);
 }
 function resumen(){
  const r=calcularPuntajeBeca27(caso);
  const minimo=caso.modalidad===0?'ordinaria':'especial';
  return `<div class="b27-puntaje">
     <span>Examen de preselección</span><div><b>${r.examen}</b> de 120 puntos</div>
     ${barraAvance(r.examen,120,'Puntaje del examen')}
     <p>(${caso.lectura} + ${caso.matematica}) × 2 = ${r.examen} puntos</p>
     <p>El mínimo para una modalidad ${minimo} es de <b>${r.umbral} puntos</b>. ${r.faltan?(r.faltan===1?'Falta un acierto.':'Faltan '+r.faltan+' aciertos.'):'Este ejemplo alcanza el mínimo del examen.'}</p>
   </div>
   ${r.faltan?`<p class="small">Los puntos adicionales no sustituyen el mínimo del examen. Sube los aciertos para explorar la siguiente etapa.</p>`:`
   <div class="b27-desglose">
   <h2>Si pasas a selección</h2>
   <dl><div><dt>Examen</dt><dd>${r.examen}</dd></div>
    <div><dt>Condiciones priorizables</dt><dd>+ ${caso.condiciones}</dd></div>
    <div><dt>Gestión de la institución</dt><dd>+ ${caso.gestion}</dd></div>
    <div><dt>Permanencia o movilidad</dt><dd>+ ${caso.regional}</dd></div>
    <div><dt>Puntaje del ejemplo</dt><dd>${r.total} de 170</dd></div></dl>
   <p class="small">La preselección suma ${r.base} puntos en este ejemplo. Para calcular la selección se agregan los criterios de la institución y la región. Cumplir el mínimo del examen no asegura un lugar ni una beca.</p>
   </div>`}`;
 }
 return {bar:barraInterior('Beca 18 · Práctica'),cls:'article',body:`
 <section class="b27-cabecera">
   ${crearEtiqueta('Convocatoria 2027','calculator')}
   <h1 class="title">Puntaje de práctica</h1>
   <p>${origen?`El ejemplo parte de tus aciertos de ${escapar(origen.nombre)}. La modalidad y los demás criterios son ficticios. Prueba otros valores sin cambiar tu resultado.`:'Cambia el ejemplo para entender las reglas de Pronabec.'} Cada acierto del examen vale dos puntos. Los errores no descuentan.</p>
 </section>
 <div class="b27-formulario">
  <div>${desplegable('lectura','Aciertos de lectura',numeros(30))}${desplegable('matematica','Aciertos de matemática',numeros(30))}</div>
  ${desplegable('modalidad','Modalidad de beca',[[0,'Beca 18 Ordinaria'],[1,'Beca especial']])}
  <details class="b27-opciones">
   <summary>Otros criterios del ejemplo ${crearIcono('chevron-down',18)}</summary>
   <p class="fine">Usa los puntos que correspondan según las tablas oficiales. Estos valores son hipotéticos y sirven para practicar la suma.</p>
   ${desplegable('condiciones','Condiciones priorizables',numeros(20,true))}
   ${desplegable('gestion','Gestión de la institución',[[10,'Pública · 10 puntos'],[5,'Privada · 5 puntos']])}
   ${desplegable('regional','Permanencia o movilidad regional',[[0,'Sin puntos'],[5,'5 puntos'],[10,'10 puntos'],[15,'15 puntos'],[20,'20 puntos']])}
   <p class="fine">Permanencia y movilidad son excluyentes. La movilidad se aplica cuando la región de los estudios superiores es distinta de la región de egreso escolar. Verifica el puntaje que corresponde en las bases y anexos vigentes.</p>
  </details>
 </div>
 <div id="b27-suma" aria-live="polite">${resumen()}</div>
 ${crearBoton(origen?'Volver a mis aciertos':'Restablecer el ejemplo',()=>{v.ejemploBeca=ejemplo();actualizarVista(0,true)},'outline wide')}
 ${encabezado('Comprueba las reglas')}
 <div class="lines">
  ${enlaceBasesBeca27(32,'Puntaje mínimo por modalidad')}
  ${enlaceBasesBeca27(98,'Valor de cada pregunta')}
  ${enlaceBasesBeca27(33,'Condiciones priorizables')}
  ${enlaceBasesBeca27(44,'Puntaje técnico de selección')}
  ${enlaceBasesBeca27(45,'Orden de mérito y criterios')}
 </div>
 <p class="fine">Simulación educativa independiente. Los resultados oficiales dependen también de la acreditación de requisitos, las vacantes, las prioridades y el desempate previstos en las bases.</p>`};
}
