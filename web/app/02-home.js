const ordenEscolar=['Matemática','Comunicación','Ciencia y Tecnología','Personal Social','Ciencias Sociales','Inglés','Arte y Cultura','Desarrollo Personal, Ciudadanía y Cívica','Educación Física','Educación para el Trabajo','Educación Religiosa','Castellano como segunda lengua','Competencias transversales'];
const cursoCastellano='Castellano como segunda lengua';
function ofreceIngles(grado){return grado>6||(S.englishGrades||[]).includes(grado)}
function materiaActiva(ficha){
 if(ficha.subject==='Inglés')return ofreceIngles(ficha.grade);
 if(ficha.subject===cursoCastellano)return (S.gradosCastellano||[]).includes(ficha.grade);
 return true;
}
const clasesDelGrado=(grado=S.grade)=>sinRepetidos(D.school.filter(d=>d.grade===grado&&materiaActiva(d)).map(d=>d.subject)).sort((a,b)=>ordenEscolar.indexOf(a)-ordenEscolar.indexOf(b));
function cursosOpcionales(){
 const grado=S.grade;
 function opcion(curso,clave,nombre,explicacion){
   if(!temasDelCurso('C',grado,curso).length)return '';
   const incluido=materiaActiva({subject:curso,grade:grado});
   const rotulo=(incluido?'Quitar ':'Añadir ')+nombre+(incluido?' de este grado':' a este grado');
   return `<div class="curso-opcional"><p class="small">${explicacion}</p>
   ${crearBoton(rotulo,()=>{
     const grados=new Set(S[clave]||[]);
     if(incluido)grados.delete(grado);else grados.add(grado);
     S[clave]=Array.from(grados);guardarProgreso();actualizarVista();
     if(!incluido){
       const ficha=$('.course-tile[data-course="'+curso+'"]');
       if(ficha)ficha.scrollIntoView({block:'center'});
     }
     mensajeCorto(incluido?nombre+' se quitó de '+nombreGrado(grado)+'.':nombre+' se añadió a '+nombreGrado(grado)+'.');
   },'outline wide','aria-pressed="'+incluido+'"')}</div>`
 }
 const ingles=grado<=6?opcion('Inglés','englishGrades','Inglés','<b>Inglés como segunda lengua.</b> Añádelo si lo llevas en '+nombreGrado(grado)+'.'):'';
 const apoyo=opcion(cursoCastellano,'gradosCastellano','Castellano de apoyo','<b>Castellano de apoyo.</b> Para estudiantes que tienen otra lengua materna y quieren practicar el castellano.');
 if(!ingles&&!apoyo)return '';
 return `<details class="details electives"><summary>${crearIcono('settings-2',19)} Cursos opcionales${crearIcono('chevron-down',18)}</summary>
 <p class="fine">Estos cursos aparecen en el inicio y las prácticas del grado que elijas. Siempre se guarda tu avance.</p>${ingles}${apoyo}</details>`;
}
const gradosDisponibles=sinRepetidos(D.school.map(d=>d.grade)).sort((a,b)=>a-b);
function estadoGrado(g){
 if(gradosDisponibles.length===11)return '';
 const vigente=D.school.filter(d=>d.grade===g);
 const portada=agrupar(vigente,d=>d.subject);
 if(portada.size>=(g<=6?10:12)&&[...portada.values()].every(v=>v.length>=20))return '';
 return aviso('Edición de prueba. La selección de temas para '+nombreGrado(g)+' está en preparación.','info','idea');
}
const carreras=sinRepetidos(D.majors.map(d=>d.area));
const cursosUniversidad=sinRepetidos(D.college.map(d=>d.subject)).sort(porNombre);
const areasPractica=sinRepetidos(D.bank.map(d=>d.subject));
function selectorDeGrado(){
 const primaria=S.grade<=6;
 return `<div class="grade-wrap"><div class="line"><h2>Mi grado</h2>
 ${selectorSegmentado([[true,'Primaria'],[false,'Secundaria']],primaria,v=>{S.grade=v?S.primary:S.secondary;guardarProgreso();actualizarVista();},'level','Nivel escolar')}</div>
 <div class="grades ${primaria?'primary':''}" role="group" aria-label="Grado escolar">${Array.from({length:primaria?6:5},(_,i)=>{
   let valorActual=i+(primaria?1:7);let escogido=valorActual===S.grade;
   return crearBoton(`${i+1}.<sup>o</sup>`,()=>{if(!gradosDisponibles.includes(valorActual))return mensajeCorto('Este grado está en preparación. Prueba con '+nombreGrado(gradosDisponibles[gradosDisponibles.length-1])+'.');
   S.grade=valorActual;S[primaria?'primary':'secondary']=valorActual;guardarProgreso();actualizarVista()},escogido?'on':!gradosDisponibles.includes(valorActual)?'soon':'',`aria-label="${nombreGrado(valorActual)}" aria-pressed="${escogido}"`)
 }).join('')}</div></div>`;
}
function portadaInicio(){
 const z=S.zone, esColegio=z==='C',esAdmision=z==='A';
 let diario=diaLocal()+'C'+S.grade;
 let diarioCompleto=!!S.daily[diario];
 let tituloVisible=esColegio?(diarioCompleto?'¡Reto listo!':'Reto del día'):esAdmision?'Simulacro':'Tu carrera';
 let detalle=esColegio?(diarioCompleto?S.daily[diario]:'5 preguntas para ti'):esAdmision?'Elige tu universidad':contar(D.majors.length,'ruta de estudio','rutas de estudio');
 let botonVisible=esColegio?(diarioCompleto?'Practicar más':'Empezar'):esAdmision?'Configurar':'Explorar';
 let sesion=esColegio?()=>iniciarRetoDiario('C',S.grade):esAdmision?()=>configurarPrueba('A'):()=>mostrar('majors');
 return `<section class="hero h-${z}"><div class="banner-art" aria-hidden="true"></div><div class="hero-info"><h2>${tituloVisible}</h2><p>${escapar(detalle)}</p>${crearBoton(botonVisible+crearIcono('arrow-right',18),sesion,'hero-button')}</div></section>`;
}
function tarjetaContinuar(seccion){
 let enCurso=S.current;
 if(enCurso&&enCurso.zone===seccion){
   return `<div class="carry">${filaConEnlace('Continuar práctica',enCurso.title+' · '+Object.keys(enCurso.answers).length+' de '+enCurso.ids.length,'circle-play',reanudarPrueba)}</div>`;
 }
 const d=S.seen.map(id=>db.get(id)).find(d=>d&&['college','school'].includes(d.kind)&&d.zone===seccion&&(d.zone!=='C'||d.grade===S.grade&&materiaActiva(d))&&!S.done.includes(d.id));
 return d?`<div class="carry">${filaConEnlace(d.title,'Continuar con '+d.subject,'book-marked',()=>abrirRecurso(d.id))}</div>`:'';
}
function temasDelCurso(z,g,t){return mapaDeCursos.get(claveDeCurso(z,g,t))||[];}
function abrirCurso(z,g,t,adicional={}){
 mostrar('course',{zone:z,grade:g,subject:t,...adicional});
}
function cursosColegio(){
 const g=S.grade;
 return `<div class="course-grid">${clasesDelGrado().map(t=>{
  let elementos=temasDelCurso('C',g,t),n=elementos.filter(d=>S.done.includes(d.id)).length;
  return crearBoton(`${simboloCurso(t,'lg',true)}<span><b>${escapar(nombreBreve(t))}</b><small>${n?`${n} de ${elementos.length} temas`:contar(elementos.length,'tema')}</small></span>`,()=>abrirCurso('C',g,t),'course-tile',colorDelCurso(t)+' data-course="'+escapar(t)+'"');
 }).join('')}</div>`;
}
function resumenPortada(k,tituloVisible,detalle,accion=''){
 return `<div class="intro-box">${simboloCurso(k,'xl',true)}<div class="grow"><h2>${escapar(tituloVisible)}</h2><p>${escapar(detalle)}</p></div>${accion}</div>`;
}
function sugerenciaOficial(){
 return `<div class="lines divide-block">${filaConEnlace('Exámenes para marcar','Práctica con PDF y soluciones paso a paso','clipboard-check',opcionesDeExamen)}
 ${filaConEnlace('Pruebas y temarios oficiales','Portales de admisión y claves publicadas','file-check',()=>mostrar('exams',{zone:'A'}))}</div>`;
}
function vistaInicio(){
 let z=S.zone;
 let comunes=pestanasSeccion();
 let adicional='';
 if(z==='C'){
    adicional=`<div class="home-start">${portadaInicio()}${tarjetaContinuar(z)}${selectorDeGrado()}</div><section class="home-list">${encabezado('Mis cursos',crearBoton('Ver esquemas'+crearIcono('chevron-right',16),()=>mostrar('schoolGallery',{grade:S.grade,zone:'C'}),'plain link-action'))}${estadoGrado(S.grade)}${cursosColegio()}${cursosOpcionales()}
    ${encabezado('Para descubrir')}
    <div class="lines">${filaConEnlace('Atlas escolar','Perú, naturaleza y espacio','map',()=>mostrar('photos'))}
    ${filaConEnlace('Lecturas peruanas','Relatos, autores y actividades','book-open',()=>mostrar('readings'))}
    ${filaConEnlace('Videoclases','Ejemplos en movimiento para practicar','clapperboard',()=>mostrar('videos',{filter:'C'}))}
    ${filaConEnlace('Bibliotecas y recursos','Fuentes del Perú en línea','globe',()=>mostrar('links',{filter:'C'}))}</div></section>`;
 }else if(z==='A'){
   const objetivoReto=db.get(S.univ)||D.schools[0];
   adicional=`<div class="home-start">${portadaInicio()}${tarjetaContinuar(z)}
    ${encabezado('Mi universidad',crearBoton('Cambiar'+crearIcono('chevron-down',17),()=>mostrar('schools'),'plain link-action'))}
    ${objetivoReto?filaUniversidad(objetivoReto,true):''}
    ${sugerenciaOficial()}
    <div class="lines grant-link">${filaConEnlace('Beca 18','Exámenes de Pronabec con hoja de respuestas','notebook-tabs',()=>mostrar('becas',{zone:'A'}))}</div></div>
    <section class="home-list">${encabezado('Banco de preguntas',crearBoton('Ver todas'+crearIcono('chevron-right',16),()=>mostrar('bank',{zone:'A'}),'plain link-action'))}
    <p class="muted small top-caption">${contar(D.bank.length,'ejercicio resuelto','ejercicios resueltos')} en ${contar(areasPractica.length,'materia')}.</p>
    <div class="course-grid exam-grid">${areasPractica.map(t=>{
      const q=D.bank.filter(d=>d.subject===t);
      return crearBoton(`${simboloCurso(t,'md')}<span><b>${escapar(t)}</b><small>${contar(q.length,'pregunta')}</small></span>`,()=>mostrar('bank',{zone:'A',subject:t}),'course-tile',colorDelCurso(t));
    }).join('')}</div></section>`;
 }else{
   let d=db.get(S.major);
   adicional=`<div class="home-start">${portadaInicio()}${tarjetaContinuar(z)}
    ${d?encabezado('Mi carrera',crearBoton('Cambiar',()=>mostrar('majors'),'plain link-action'))+filaCarrera(d,true):''}
    ${encabezado('Cursos universitarios') }
    <div class="lines divide-block">${filaConEnlace('Todos los cursos',contar(cursosUniversidad.length,'curso')+' con ejemplos y prácticas','notebook-tabs',()=>mostrar('allCourses'))}
    ${filaConEnlace('Libros de consulta',contar(D.books.length,'volumen','volúmenes')+' en español para leer sin conexión','library-big',()=>mostrar('books'))}
    ${filaConEnlace('Investigaciones del Perú','Datos, estudios y preguntas de análisis','microscope',()=>mostrar('peru'))}</div></div>
    <section class="home-list">${encabezado('Áreas de estudio')}<div class="area-grid">${carreras.map(a=>crearBoton(`${simboloCurso(a,'lg')}<span><b>${escapar(a)}</b><small>${contar(D.majors.filter(c=>c.area===a).length,'carrera')}</small></span>`,()=>mostrar('majors',{area:a}),'area-tile')).join('')}</div></section>`;
 }
 return {bar:barraPrincipal(''),body:comunes+`<div class="home-layout">${adicional}</div>`,cls:'home'};
}
function filaCarrera(d,grande=false){
 return crearBoton(`${simboloCurso(d.name,grande?'lg':'md')}<span class="grow"><b>${escapar(d.name)}</b><small>${escapar(d.area)} · ${contar(d.courses.filter(t=>temasDelCurso('U',0,t).length).length,'curso')}</small></span>${S.major===d.id?crearIcono('circle-check',21,'good'):''}${crearIcono('chevron-right',18,'dim')}`,()=>abrirRecurso(d.id),'list-row '+(grande?'featured':''));
}
function filaUniversidad(d,grande=false){
 return crearBoton(`<span class="monogram">${escapar(d.short)}</span><span class="grow"><b>${escapar(d.name)}</b><small>${escapar(d.type)} · ${escapar(d.city)}</small></span>${crearIcono('chevron-right',18,'dim')}`,()=>abrirRecurso(d.id),'list-row '+(grande?'featured':''));
}
function listaCarreras(){
 const area=vistaActual.area||'';
 return {bar:barraInterior('Carreras'),body:`${campoBusqueda('Busca una carrera o un curso') }
 ${grupoFiltros([['','Todas'],...carreras.map(a=>[a,a])],area,dato=>{vistaActual.area=dato;actualizarVista()})}
 ${zonaFiltrada(()=>{
 let renglones=filtrarPor(D.majors.filter(d=>!area||d.area===area),vistaActual.query,d=>[d.name,d.area,d.courses.join(' ')].join(' '));
 return encabezado(contar(renglones.length,'carrera'))+paginar(renglones,c=>filaCarrera(c));})}`};
}
function fechaDirectorio(iso){
 return iso.split('-').reverse().join('/');
}
function listaUniversidades(){
 const tipo=vistaActual.kind||'',region=vistaActual.region||'';
 const regiones=sinRepetidos(D.schools.map(d=>d.region)).sort((a,b)=>a.localeCompare(b,'es'));
 const cambiar=filtro=>{Object.assign(vistaActual,filtro,{take:36});actualizarVista()};
 const filtrar=lista=>filtrarPor(lista.filter(d=>(!tipo||d.type===tipo)&&(!region||d.region===region)),vistaActual.query,d=>[d.name,d.short,d.city,d.province,d.region,d.type].join(' '));
 return {bar:barraInterior('Universidades'),body:`${campoBusqueda('Nombre, sigla, ciudad o región')}
 ${grupoFiltros([['','Todas'],['Pública','Públicas'],['Privada','Privadas']],tipo,v=>cambiar({kind:v}))}
 ${selector('Región de la sede',[['','Todas las regiones'],...regiones.map(r=>[r,r])],region,v=>cambiar({region:v}),'schools-region')}
 <p class="fine">Directorio de SUNEDU al ${fechaDirectorio(D.sunedu.asOf)}. Consulta las filiales y las convocatorias vigentes en cada universidad.</p>
 ${zonaFiltrada(()=>{
 const elementos=filtrar(D.schools),posgrado=filtrar(D.sunedu.postgraduate);
 const otras=posgrado.length?`<details class="details" ${elementos.length?'':'open'}><summary>${crearIcono('graduation-cap',21)} Escuelas de posgrado (${posgrado.length})${crearIcono('chevron-down',19)}</summary>
 <div class="lines">${posgrado.map(d=>enlaceExterno(d.name,d.resolution,d.region+' · Licenciamiento del '+fechaDirectorio(d.licensed))).join('')}</div></details>`:'';
 return encabezado(contar(elementos.length,'universidad','universidades'))+((elementos.length||!posgrado.length)?paginar(elementos,c=>filaUniversidad(c)):'')+otras;
 })}
 <div class="lines">${enlaceExterno('Directorio de SUNEDU',D.sunedu.source,'Verificar licenciamiento y actualizaciones')}</div>`};
}
function detalleUniversidad(){
 const d=db.get(vistaActual.id);
 const preferido=S.univ===d.id;
 const pertinentes=D.exams.filter(e=>e.university===d.short||e.university===d.id);
 const general=!d.subjects.length;
 const asuntos=general?areasPractica:sinRepetidos(d.subjects).filter(t=>areasPractica.includes(t));
 const sede=d.region===d.province?d.region:d.province+', '+d.region;
 return {bar:barraInterior(d.short,botonGuardar(d.id)),body:`<article>
 ${crearEtiqueta(d.type+' · '+d.city,'map-pin')}<h1 class="title">${escapar(d.name)}</h1>
 <p class="fine">Sede en ${escapar(sede)} · Licenciamiento del ${fechaDirectorio(d.licensed)}</p>
 <p>${escapar(d.description)}</p>
 <div class="button-stack">
 ${crearBoton(crearIcono('timer',21)+(general?'Configurar práctica general':'Configurar simulacro'),()=>{S.univ=d.id;guardarProgreso();configurarPrueba('A',{univ:d.id})},'solid wide')}
 ${crearBoton(crearIcono(preferido?'circle-check':'landmark',19)+(preferido?'Mi universidad':'Elegir como mi universidad'),()=>{S.univ=d.id;guardarProgreso();actualizarVista();mensajeCorto('Universidad elegida')},'outline wide',`aria-pressed="${preferido}"`)}
 </div>
 ${aviso((general?'La práctica general combina materias del banco sin asignarles pesos propios de la universidad.':'Esta práctica es orientativa.')+' Verifica el temario, la modalidad y las reglas de puntuación de tu convocatoria en la página oficial.')}
 ${cuadroDeAdmision(d)}
 ${encabezado('Documentos y enlaces')}
 <div class="lines">${d.url!==D.sunedu.source?enlaceExterno('Portal oficial de '+d.short,d.url):''}
 ${pertinentes.length?filaConEnlace('Material de admisión',contar(pertinentes.length,'recurso en línea','recursos en línea'),'files',()=>mostrar('exams',{zone:'A',university:d.short})):''}
 ${enlaceExterno('Resolución de licenciamiento',d.resolution)}
 ${enlaceExterno('Directorio de SUNEDU',D.sunedu.source,'Información al '+fechaDirectorio(D.sunedu.asOf))}</div>
 ${encabezado(general?'Materias del banco general':'Materias para practicar')}
 <div class="link-grid">${asuntos.map(t=>filaConEnlace(t,contar(D.bank.filter(q=>q.subject===t).length,'pregunta'),categoriaDe(t)[2],()=>mostrar('bank',{zone:'A',subject:t}))).join('')}</div>
 </article>`,cls:'article'};
}
function detalleCarrera(){
 const d=db.get(vistaActual.id),objetivoReto=S.major===d.id;
 const cursos=d.courses.filter(t=>temasDelCurso('U',0,t).length);
 const identificadores=cursos.reduce((a,c)=>a.concat(temasDelCurso('U',0,c)),[]);
 return {bar:barraInterior('Carrera',botonGuardar(d.id)),body:`<article>
 ${simboloCurso(d.name,'xl')}<h1 class="title">${escapar(d.name)}</h1>
 <p>${escapar(d.description)}</p>
 ${crearBoton(crearIcono(objetivoReto?'circle-check':'graduation-cap',21)+(objetivoReto?'Mi carrera':'Elegir esta carrera'),()=>{S.major=d.id;guardarProgreso();actualizarVista();mensajeCorto('Ruta guardada en Inicio');},objetivoReto?'outline wide':'solid wide',`aria-pressed="${objetivoReto}"`)}
 <p class="fine">Esta ruta es una sugerencia de estudio. Cada universidad define su plan y sus ciclos.</p>
 ${inicioCarrera(d)}
 ${encabezado('Cursos de la ruta',crearEtiqueta(contar(identificadores.length,'tema')))}
 <div class="lines">${cursos.map(t=>filaCursoSuperior(t,d.id)).join('')}</div>
 ${encabezado('Proyecto de carrera')}${aviso(escapar(d.project),'lightbulb','idea')}
 ${crearBoton(crearIcono('clipboard-list',20)+'Practicar esta ruta',()=>configurarPrueba('U',{major:d.id}),'solid wide')}
 ${mostrarFuentes(d.sources,true)}${bloqueApuntes(d)}
 </article>`,cls:'article'};
}
function filaCursoSuperior(t,carrera=''){
 const lecciones=temasDelCurso('U',0,t);
 const gradosLista=sinRepetidos(lecciones.map(d=>d.grade)).sort((a,b)=>a-b),ciclo=gradosLista.length===1?'Ciclo '+gradosLista[0]:'Ciclos '+gradosLista[0]+' a '+gradosLista[gradosLista.length-1];
 let completados=lecciones.filter(d=>S.done.includes(d.id)).length;
 return crearBoton(`${simboloCurso(t)}<span class="grow"><b>${escapar(t)}</b><small>${ciclo} · ${completados?completados+' de ':''}${contar(lecciones.length,'tema')}</small></span>${crearIcono('chevron-right',19,'dim')}`,()=>abrirCurso('U',0,t,{major:carrera}),'list-row');
}
function listaCursos(){
 let g=Number(vistaActual.cycle)||0;
 let gradosLista=sinRepetidos(D.college.map(d=>d.grade)).sort();
 return {bar:barraInterior('Cursos universitarios'),body:`${campoBusqueda('Buscar entre '+cursosUniversidad.length+' cursos')}
 ${grupoFiltros([[0,'Todos'],...gradosLista.map(i=>[i,'Ciclo '+i])],g,v=>{vistaActual.cycle=v;actualizarVista()})}
 ${zonaFiltrada(()=>{let elementos=filtrarPor(cursosUniversidad.filter(t=>!g||temasDelCurso('U',0,t).some(d=>d.grade===g)),vistaActual.query,d=>d);
 return encabezado(contar(elementos.length,'curso'))+paginar(elementos,t=>filaCursoSuperior(t));})}`};
}
function filaTema(d,n){
 const terminado=S.done.includes(d.id);
 const respuestas=d.testIds.map(id=>S.logs[id]).filter(Boolean);
 const errores=respuestas.filter(a=>!a.last||a.assist).length;
 let subtitulo=errores?'Por repasar':terminado?'Estudiado':tiempoLectura(d)+' min de lectura';
 if(d.plus)subtitulo='Para ampliar · '+subtitulo;
 if(d.zone==='U')subtitulo='Ciclo '+d.grade+' · '+subtitulo;
 return crearBoton(`<span class="num ${terminado?'okay':''}">${terminado?crearIcono('check',18):n+1}</span><span class="grow"><b>${escapar(d.title)}</b><small class="${errores?'warn':''}">${escapar(subtitulo)}${d.testIds.length?' · '+contar(d.testIds.length,'ejercicio'):''}</small></span>${crearIcono(S.marked.includes(d.id)?'bookmark-check':'chevron-right',19,'dim')}`,()=>abrirRecurso(d.id),'list-row topic-row');
}
function recursosDelCurso(g,t,z){
 let especiales=enlaceRepaso(z,g,t);
 if((z==='C'&&g>=7&&t==='Matemática')||(z==='U'&&['Matemática básica','Cálculo I','Cálculo II'].includes(t)))especiales+=enlaceCurva(z,g);
 if((z==='C'&&g>=4&&['Ciencia y Tecnología','Educación Física'].includes(t))||
    (z==='U'&&t==='Nutrición humana'))especiales+=enlaceAlimentos(z,g);
 if(z==='C'&&t!=='Inglés')especiales+=enlaceMeta(g,t);
 if(z==='C'&&(t==='Competencias transversales'||g>=2&&t==='Matemática'))especiales+=enlaceRuta(g);
 if(z==='C'&&g>=4&&(t==='Personal Social'||t==='Ciencias Sociales'||t==='Matemática'))especiales+=enlaceAhorro(g);
 if(z==='C'&&g>=4&&t==='Arte y Cultura')especiales+=enlaceAfiche(g);
 if(z==='C'&&g>=7&&t==='Educación para el Trabajo')especiales+=enlacePuesto(g);
 if((z==='C'&&g>=7&&['Competencias transversales','Educación para el Trabajo','Matemática'].includes(t))||
    (z==='U'&&['Estadística descriptiva','Costos y presupuestos','Contabilidad general','Matemática financiera'].includes(t)))especiales+=enlaceHoja(z,g);
 if((z==='C'&&t==='Matemática'&&g>=5)||
    (z==='U'&&['Estadística descriptiva','Probabilidad','Inferencia estadística','Ciencia de datos','Epidemiología'].includes(t)))especiales+=enlaceDeDatos(z,g);
 if(z==='C'&&g>=4&&(t==='Personal Social'||t==='Ciencias Sociales'))especiales+=enlaceTiempo(g);
 if(z==='C'&&g>=6&&t==='Matemática')especiales+=enlaceDescuentos(g);
 if(z==='C'&&g>=4&&t==='Matemática')especiales+=filaConEnlace('Tiras de fracciones','Compara, suma y resta con tiras de color','ruler',()=>mostrar('strips',{grade:g,zone:'C'}));
 if(z==='C'&&g>=2&&g<=6&&t==='Matemática')especiales+=filaConEnlace('Tablero de canjes','Arma números, agrupa y resta','blocks',()=>mostrar('abacus',{grade:g,zone:'C'}));
 if(z==='C'&&temasDelCurso(z,g,t).some(d=>laminasDelTema(d).length))especiales+=filaConEnlace('Láminas e ilustraciones','Material publicado para este curso','images',()=>mostrar('printed',{subject:t,grade:g}));
 if(z==='C'&&(t==='Arte y Cultura'||g<=4&&t==='Matemática'))especiales+=filaConEnlace('Taller de patrones','Pinta, refleja y guarda tu dibujo','palette',()=>mostrar('patterns',{zone:'C'}));
 if(z==='C'&&D.shelf.some(o=>o.zone==='C'&&o.group!=='Currículo y orientación'&&correspondeAlCurso(o,g,t)))especiales+=filaConEnlace('Documentos del Perú','Cuadernos y publicaciones para este curso','book-marked',()=>mostrar('shelf',{filter:'C',subject:t,grade:g}));
 if(z==='C'&&g<=6&&t!=='Inglés')especiales+=glosarioPorCurso(t,g);
 if(z==='C'&&t==='Inglés')especiales+=filaConEnlace('Mi vocabulario','Tarjetas con pronunciación y práctica','languages',()=>mostrar('words',{zone:'C'}));
 if(z==='C'&&g===1&&t==='Matemática'){
   especiales+=filaConEnlace('La feria de Kantu','Cuenta y calcula con frutas','shopping-basket',()=>mostrar('mathPlay',{zone:'C'}));
 }
 const guias=D.guides.filter(d=>(d.grade===g&&d.subject===t&&d.zone===z));
 for(let a of guias)especiales+=filaConEnlace(a.title,a.pages+' páginas · Imprimir y jugar','scissors',()=>abrirRecurso(a.id));
 return especiales?`<details class="details projects"><summary>${crearIcono('puzzle',21)}Actividades y talleres${crearIcono('chevron-down',18)}</summary><div class="lines">${especiales}</div></details>`:'';
}
function vistaCurso(){
 let {zone:z,grade:g,subject:t}=vistaActual;
 let coleccion=temasDelCurso(z,g,t);
 const adicional=recursosDelCurso(g,t,z);
 let n=coleccion.filter(d=>S.done.includes(d.id)).length;
 const bloques=sinRepetidos(coleccion.map(d=>d.unit||'Para empezar')),bloque=vistaActual.block||'';
 const pestanaCurso=vistaActual.tab||'todos';let detalles=z==='C'?nombreGrado(g):'Universidad';
 return {bar:barraInterior(detalles,botonIcono('search','Buscar otros temas',()=>mostrar('search'))),body:`
 <div class="topic-header">${simboloCurso(t,'xl',z==='C')}<div class="grow"><h1>${escapar(t===cursoCastellano?'Castellano de apoyo':t)}</h1>${t==='Inglés'?'<p class="fine">Segunda lengua · Indicaciones en español</p>':''}<p class="fine">${n} de ${contar(coleccion.length,'tema estudiado','temas estudiados')}</p>${barraAvance(n,coleccion.length)}</div></div>
 <div class="row-buttons start-actions">${crearBoton(crearIcono('target',20)+'Practicar',()=>configurarPrueba(z,{subject:t,grade:g}),'solid wide')}
 ${crearBoton(crearIcono('images',20)+'Esquemas',()=>mostrar('schoolGallery',{zone:z,subject:t,grade:g}),'outline wide')}</div>
 ${adicional} ${campoBusqueda('Buscar en '+t)}
 ${bloques.length>1?selector('Unidad',[['','Todas las unidades'],...bloques.map(b=>[b,b+' ('+coleccion.filter(d=>(d.unit||'Para empezar')===b).length+')'])],bloque,v=>{vistaActual.block=v;vistaActual.take=36;actualizarVista()},'unit-sel'):''}
 ${grupoFiltros([['todos','Temas'],['repasar','Por repasar'],['listos','Estudiados']],pestanaCurso,v=>{vistaActual.tab=v;actualizarVista()})}
 ${zonaFiltrada(()=>{
   let renglones=filtrarPor(coleccion.filter(d=>!bloque||(d.unit||'Para empezar')===bloque).filter(d=>pestanaCurso==='todos'||(pestanaCurso==='repasar'?d.testIds.some(k=>S.logs[k]&&(!S.logs[k].last||S.logs[k].assist)):S.done.includes(d.id))),vistaActual.query,d=>[d.title,d.intro,d.unit||'',d.competency||'',d.sections.map(c=>c.title).join(' ')].join(' '));
   return !renglones.length&&pestanaCurso!=='todos'?sinContenido('book-open',pestanaCurso==='repasar'?'Sin errores pendientes':'Aún no has marcado temas','Abre Temas y elige qué estudiar.'):paginar(renglones,filaTema);
 })}
 ${coleccion.length?`<div class="end-links">${filaConEnlace('Ver recursos relacionados','Libros, videos y materiales de consulta','library',()=>mostrar('related',{id:coleccion[0].id,zone:z}))}</div>`:''}`,cls:'article'};
}
function galeriaCurso(){
 const z=vistaActual.zone||'C',g=vistaActual.grade||S.grade,s=vistaActual.subject||'';
 const elementos=z==='C'?D.school.filter(d=>d.grade===g&&(materiaActiva(d)||s===d.subject)):D.college;
 return {bar:barraInterior('Esquemas de estudio'),body:`
 ${selectorSegmentado([['C','Colegio'],['U','Universidad']],z,v=>{vistaActual.zone=v;vistaActual.subject='';vistaActual.query='';vistaActual.take=18;actualizarVista(0)},'reader-tabs','Nivel de los esquemas')}
 ${z==='C'?eleccionGrado(g,v=>{vistaActual.grade=v;vistaActual.subject='';actualizarVista(0)}):''}
 ${selector('Curso',[['','Todos los cursos'],...sinRepetidos(elementos.map(d=>d.subject)).map(t=>[t,t])],s,v=>{vistaActual.subject=v;actualizarVista()},'gal-subject')}
 ${campoBusqueda('Buscar un esquema')}
 ${zonaFiltrada(()=>{
  let renglones=filtrarPor(elementos.filter(d=>!s||d.subject===s),vistaActual.query,d=>d.title+' '+d.subject);
  return encabezado(contar(renglones.length,'esquema'))+paginar(renglones,d=>crearBoton(`<div class="poster-preview" ${colorDelCurso(d.subject)}>${graficoDe(d,true)}</div><b>${escapar(d.title)}</b><small>${escapar(d.subject)}</small>`,()=>abrirRecurso(d.id,{tab:'sheet'}),'preview-card'),'preview-grid',18);
 })}`};
}
function eleccionGrado(g,funcion){return selector('Grado',gradosDisponibles.map(v=>[v,nombreGrado(v)]),g,v=>funcion(+v),'grade-select');}

