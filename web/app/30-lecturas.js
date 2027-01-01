// Lecturas completas y antologías peruanas, guardadas por partes en el dispositivo.
// Se parte del índice original. El salto de una clase conserva la última posición personal.
function ubicacionEnObra(tema,obra){
 const parte=tema.partesLectura?.[obra.id];
 if(!parte)return null;
 const n=parte-1,[inicio,titulo]=tituloDeLectura(obra,n);
 const seccion=/^[IVX]+$/.test(titulo)?'Sección '+titulo:titulo;
 const rotulo=obra.partesLibro===1?'Leer sin conexión':obra.indiceLibro.length>1&&inicio===n?seccion:'Parte '+parte;
 return {n,rotulo};
}
function accesoObraDesdeTema(tema,obra){
 const lugar=ubicacionEnObra(tema,obra);
 const subtitulo=obra.author+' · '+(lugar?lugar.rotulo:'Leer sin conexión');
 return filaConEnlace(obra.title,subtitulo,'book-open',()=>abrirRecurso(obra.id,lugar?{lecturaGuiada:lugar.n}:{}),'','obra-asociada');
}
function trozoActual(d){
 return Math.min(d.partesLibro-1,Math.max(0,Number(S.reading[d.id])||0));
}
function textoDeLectura(d,n){
 const obra=leccionCompleta(d);
 if(!obra.segmentos)return obra.hojas[n];
 let [inicio,bloque]=obra.segmentos[0];
 for(let seg of obra.segmentos){if(n<seg[0])break;[inicio,bloque]=seg;}
 return leccionCompleta({kind:'readings',id:d.id,_pack:bloque}).hojas[n-inicio];
}
function tituloDeLectura(d,n){
 const indice=d.indiceLibro;
 let i=0;
 while(i+1<indice.length&&indice[i+1][0]<=n)i++;
 return indice[i];
}
function duracionObra(d){
 const min=Math.max(1,Math.round(d.palabras/(d.genero==='Poesía'?95:170)));
 return min<60?min+' min':Math.floor(min/60)+' h'+(min%60?' '+min%60+' min':'');
}
function avanceObra(d){
 if(S.librosLeidos?.[d.id])return 'Leído';
 return trozoActual(d)?'Parte '+(trozoActual(d)+1)+' de '+d.partesLibro:duracionObra(d);
}
function portadaPeru(d){
 const elegidos={lecpaco:0,lecaves:1,lechipocampo:2,leclampara:3,lectrilce:4,lecvaldelomar:5,lecvuelocondores:6,leccomentarios:7,lechijossol:7,lecheraldos:4,lectungsteno:7,lecrobles:1};
 const n=elegidos[d.id]??(d.genero==='Poesía'?4:codigoCadena(d.id)%8);
 const paleta=[['#074c56','#f4ce80','#f37f55'],['#964026','#ffe6ae','#e88a58'],['#144e89','#c4f0d5','#2db5a1'],['#22316c','#ffe7ac','#54a1ed'],['#513875','#f9dc95','#e18c7a'],['#86223c','#fbd88b','#d86044'],['#244c76','#ffdf98','#c95935'],['#19584e','#f7cf7f','#41a483']];
 const [fondo,crema,medio]=paleta[n];
 const formas=[
  `<path d="M20 59 Q39 52 55 63 Q71 52 90 59 V105 Q72 98 55 109 Q37 98 20 105Z" fill="${crema}"/><path d="M55 65V108M26 74l22 4m-22 6 22 4m-22 6 19 3M62 79l21-5m-21 15 21-5" stroke="${fondo}" stroke-width="2.3" fill="none"/><path d="M49 89l17-53 9 3-18 52-8 8Z" fill="${medio}"/>`,
  `<circle cx="54" cy="71" r="32" fill="${medio}"/><path d="M12 87Q30 66 52 83Q53 62 93 51Q73 67 76 81Q63 86 50 99Q32 77 12 87M32 40Q44 34 54 43Q61 29 81 31Q65 37 55 54Q40 40 32 40" fill="${crema}"/>`,
  `<path d="M0 84Q24 68 48 84T98 84V135H0" fill="${medio}"/><path d="M45 29Q72 30 72 53Q71 65 57 72Q43 80 59 89Q77 96 66 110Q53 127 39 112Q35 107 41 100Q41 112 53 108Q61 104 50 97Q22 81 42 60L24 61L21 54L36 48L41 38L34 27L47 34Z" fill="${crema}"/><circle cx="47" cy="48" r="3" fill="${fondo}"/><path d="M63 59L85 67L65 78Z" fill="${crema}"/>`,
  `<path d="M33 67Q33 48 53 37Q73 48 73 67M53 29V46M29 64H77M32 100H74" fill="none" stroke="${crema}" stroke-width="4"/><path d="M33 69H73L67 95H39Z" fill="${medio}"/><circle cx="53" cy="82" r="7" fill="${crema}"/><path d="M16 62L26 67M80 52L90 45M19 95L26 90M81 86L91 90" stroke="${medio}" stroke-width="3"/>`,
  `<circle cx="66" cy="86" r="24" fill="${medio}"/><path d="M28 106Q25 55 82 25L68 55L57 59L67 60Q56 82 36 95M28 114Q43 73 63 49" fill="${crema}" stroke="${crema}" stroke-width="3"/>`,
  `<path d="M8 93Q24 49 57 67Q31 48 30 57Q4 45 20 106L26 91L28 110L35 97Q55 119 79 96L78 57L95 52L80 46Q65 28 56 55L53 77Q26 51 8 93" fill="${crema}"/><path d="M60 49Q48 35 57 32L66 39Q65 23 73 27L77 37Q90 28 83 45L70 43ZM81 58Q99 80 77 70" fill="${medio}"/><circle cx="72" cy="50" r="3" fill="${fondo}"/>`,
  `<path d="M0 101L18 56L52 25L80 56L100 111Z" fill="${crema}"/><path d="M18 56L32 54L22 100H6ZM52 25L61 101H40ZM75 55L85 56L95 101H85Z" fill="${medio}"/><path d="M10 29Q25 19 47 49T91 48" fill="none" stroke="${fondo}" stroke-width="3"/><path d="M15 101H93" stroke="${crema}" stroke-width="5"/>`,
  `<circle cx="52" cy="60" r="30" fill="${crema}"/><path d="M0 97L32 57L50 75L75 40L100 78V140H0Z" fill="${medio}"/><path d="M0 115H26V101H45V89H65V74H100V140H0Z" fill="${fondo}"/><path d="M25 122H48V110H67V97H85V84H100" stroke="${crema}" stroke-width="3" fill="none"/>`
 ];
 return `<svg class="cubierta" aria-hidden="true" viewBox="0 0 100 140"><rect width="100" height="140" fill="${fondo}"/>${formas[n]}<path d="M0 10H100M0 130H100" stroke="${crema}" stroke-width="2" opacity=".7"/><path d="M7 0V140" stroke="#000" stroke-width="7" opacity=".13"/></svg>`;
}
function filaObra(d){
 return crearBoton(`${portadaPeru(d)}<span class="grow"><small>${escapar(d.genero)} · ${avanceObra(d)}</small><b>${escapar(d.title)}</b><small class="autor-peru">${escapar(d.author)}</small></span>${crearIcono(S.marked.includes(d.id)?'bookmark-check':'chevron-right',19,'dim')}`,()=>abrirRecurso(d.id),'list-row fila-libro');
}
function vistaBibliotecas(){
 const locales=D.shelf.filter(d=>d.group==='Lectura y escritura');
 const incluidas=locales.filter(d=>d.pdf);
 const estante=filtro=>mostrar('shelf',{zone:'C',group:'Lectura y escritura',filter:filtro});
 return {bar:barraInterior('Más bibliotecas'),cls:'article rutas-lectura',body:`
 <h1 class="title">Bibliotecas y repositorios</h1>
 <p class="muted small">Empieza por las publicaciones que ya tienes en Kantu o busca otras obras en los catálogos de internet.</p>
 ${encabezado('En Kantu')}
 <div class="lines">
 ${filaConEnlace('Lectura y escritura',contar(incluidas.length,'publicación','publicaciones')+' sin conexión','book-open',()=>estante('local'))}
 ${filaConEnlace('Colección completa',contar(locales.length,'título')+' entre textos incluidos y descargas','library',()=>estante(''))}
 </div>
 <p class="fine">Los siguientes enlaces se abren en tu navegador y usan internet. Cada institución establece las condiciones de lectura, préstamo y descarga.</p>
 ${D.bibliotecas.map(grupo=>encabezado(grupo.nombre)+'<div class="lines">'+grupo.portales.map(([nombre,detalle,enlace])=>enlaceExterno(nombre,enlace,detalle)).join('')+'</div>').join('')}
 ${encabezado('Para citar lo que encuentres')}
 <p class="small">Anota quién escribió el texto, el año de la edición consultada, el título, la institución y el enlace. Si copias una frase, usa comillas y registra la página. Separa las palabras del autor de tus propios comentarios.</p>`};
}
function vistaLecturas(){
 const g=vistaActual.genero||'',r=vistaActual.recorrido||'',a=vistaActual.autor||'';
 const cambiar=(k,v)=>{vistaActual[k]=v;vistaActual.take=28;actualizarVista(0)};
 const favoritos=S.marked||[],vistos=S.seen||[];
 const autores=sinRepetidos(D.readings.map(d=>d.author)).sort(porNombre);
 const familia=d=>d.genero==='Cuento'?'Cuentos':d.genero;
 const generos=sinRepetidos(D.readings.map(familia)).sort(porNombre);
 const ultimo=vistos.map(id=>db.get(id)).find(d=>d?.kind==='readings'&&!S.librosLeidos?.[d.id]);
 const muestra=ultimo||db.get('lecpaco');
 return {bar:barraInterior('Lecturas peruanas'),cls:'biblioteca-letras',body:`
 <div class="coleccion-literaria">
 <div class="resumen-obras">${crearIcono('book-open',18)} ${contar(D.readings.length,'lectura')} · ${contar(autores.length,'autor','autores')} · Sin conexión</div>
 ${crearBoton(`${portadaPeru(muestra)}<span><small>${ultimo?'Vuelve a tu lectura':'Para empezar'}</small><b>${escapar(muestra.title)}</b>${escapar(muestra.author)}<em>${ultimo?'Continuar · '+avanceObra(muestra):'Leer ahora'} ${crearIcono('arrow-right',17)}</em></span>`,()=>abrirRecurso(muestra.id),'libro-elegido')}
 </div>
 <div class="mas-bibliotecas">${filaConEnlace('Bibliotecas y repositorios','Más libros y estudios sobre el Perú','library',()=>mostrar('bibliotecas',{zone:'C'}))}
 ${filaConEnlace('Autores del Perú',contar(retratosDeLecturas.size,'retrato')+' y sus obras en la biblioteca','images',()=>mostrar('autores',{zone:'C'}))}</div>
 ${botonObras()}
 ${campoBusqueda('Título, autor o género')}
 ${grupoFiltros([['','Todas'],['cortas','Hasta 10 min'],['pendientes','En curso'],['favoritas','Guardadas'],['leidas','Leídas']],r,v=>cambiar('recorrido',v))}
 <div class="criterios-libro"><div>${selector('Género',[['','Todos'],...generos.map(n=>[n,n])],g,v=>cambiar('genero',v),'genero-libro')}</div><div>${selector('Autoría',[['','Todas'],...autores.map(n=>[n,n])],a,v=>cambiar('autor',v),'autor-libro')}</div></div>
 ${zonaFiltrada(()=>{
   let libros=filtrarPor(D.readings,vistaActual.query,d=>[d.title,d.author,d.genero,d.orientacion,d.intro].join(' ')).filter(d=>(!g||familia(d)===g)&&(!a||d.author===a));
   if(r==='cortas')libros=libros.filter(d=>d.palabras<=(d.genero==='Poesía'?950:1700));
   if(r==='pendientes')libros=libros.filter(d=>!S.librosLeidos?.[d.id]&&(trozoActual(d)||vistos.includes(d.id)));
   if(r==='leidas')libros=libros.filter(d=>S.librosLeidos?.[d.id]);
   if(r==='favoritas')libros=libros.filter(d=>favoritos.includes(d.id));
   return encabezado(contar(libros.length,'obra'),crearBoton('Limpiar',()=>{Object.assign(vistaActual,{genero:'',recorrido:'',autor:'',query:'',take:28});actualizarVista(0)},'plain'))+paginar(libros,filaObra,'lines lista-libros',28)
 })}
 <p class="fine">Las duraciones son aproximadas. Cada lectura conserva expresiones y formas de escritura de su época. Las fuentes y las licencias están al final de cada parte.</p>`};
}

function irAParte(d,numero){
 if(!Number.isInteger(numero)||numero<0||numero>=d.partesLibro)return;
 // La consulta desde una solución o un tema nunca desplaza el marcador personal.
 const consulta=vistaActual.lecturaGuiada!==undefined;
 if(consulta){
  vistaActual.lecturaGuiada=numero;
  if(vistaActual.name==='indiceObra'){
   const anterior=historialVistas[historialVistas.length-1];
   if(anterior?.name==='reading'&&anterior.id===d.id){
    anterior.lecturaGuiada=numero;anterior.scroll=0;volver();return;
   }
   mostrar('reading',{id:d.id,zone:vistaActual.zone,lecturaGuiada:numero},true);return;
  }
  actualizarVista(0,true);return;
 }
 S.reading[d.id]=numero;
 guardarProgreso();
 if(vistaActual.name==='indiceObra'){
  const anterior=historialVistas[historialVistas.length-1];
  if(anterior?.name==='reading'&&anterior.id===d.id){anterior.scroll=0;volver();return;}
  mostrar('reading',{id:d.id,zone:vistaActual.zone},true);
 }else actualizarVista(0,true);
}
function indiceObra(){
 const d=db.get(vistaActual.id),n=vistaActual.lecturaGuiada??trozoActual(d);
 const lista=d.indiceLibro;
 const saltar=e=>{
  e.preventDefault();
  const numero=Number($('#ir-parte').value);
  if(!Number.isInteger(numero)||numero<1||numero>d.partesLibro){mensajeCorto('Elige una parte del 1 al '+d.partesLibro+'.');return;}
  irAParte(d,numero-1);
 };
 return {bar:barraInterior('Índice'),cls:'article',body:`
  <h1 class="title">${escapar(d.title)}</h1>
  <p class="small muted">${escapar(d.author)} · ${contar(d.partesLibro,'parte')}</p>
  <form class="ir-parte" ${accion(saltar,'submit')}><label for="ir-parte">Ir a la parte</label><input id="ir-parte" inputmode="numeric" value="${n+1}" type="number" min="1" max="${d.partesLibro}" required><button type="submit" class="solid">Ir</button></form>
  ${lista.length>1?campoBusqueda('Buscar en el índice'):''}
  ${zonaFiltrada(()=>{
    const titulos=lista.length>1?lista:Array.from({length:d.partesLibro},(_,i)=>[i,'Parte '+(i+1)]);
    return paginar(filtrarPor(titulos,vistaActual.query,par=>par[1]),([parte,t])=>filaConEnlace(t,'Parte '+(parte+1)+(parte===n?' · Actual':''),parte===n?'bookmark-check':'book-open',()=>irAParte(d,parte)),'lines indice-obra');
  })}`};
}
function vistaLectura(){
 const d=db.get(vistaActual.id),n=vistaActual.lecturaGuiada??trozoActual(d),cantidad=d.partesLibro;
 const texto=textoDeLectura(d,n);
 const referenciaDePregunta=preguntas.get(vistaActual.ejercicioObra);
 const parrafoDeApoyo=referenciaDePregunta?.readingId===d.id&&referenciaDePregunta.parteObra===n+1?referenciaDePregunta.parrafoObra:-1;
 const enfocar=()=>{
  if(!vistaActual.enfocarPasaje)return;
  delete vistaActual.enfocarPasaje;
  const pasaje=$('.evidencia-literaria');
  if(pasaje){
   const zona=pasaje.getBoundingClientRect();
   if(zona.bottom>innerHeight-84)pasaje.scrollIntoView({block:zona.height>innerHeight*.55?'start':'center'});
  }
 };
 const [comienzo,titulo]=tituloDeLectura(d,n);
 const posicion=d.indiceLibro.findIndex(par=>par[0]===comienzo);
 const referencia=d.referencias?.[posicion];
 const paginaSeccion=posicion>0?d.toc?.[posicion+2]?.[2]:0;
 const terminado=!!S.librosLeidos?.[d.id];
 const final=n+1===cantidad;
 const resuelta=()=>{
  S.librosLeidos=S.librosLeidos||{};
  if(terminado)delete S.librosLeidos[d.id];else S.librosLeidos[d.id]=Date.now();
  guardarProgreso();actualizarVista();mensajeCorto(terminado?'La lectura vuelve a estar en curso.':'Lectura terminada y registrada.');
 };
 const cambiarFuente=()=>{
  S.tipoLector=S.tipoLector==='palo'?'libro':'palo';
  guardarProgreso();actualizarVista();
 };
 const cambio=()=>crearBoton(crearIcono('type',18)+(S.tipoLector==='palo'?'Letra clásica':'Letra simple'),cambiarFuente,'plain');
 const navegador=`<div class="navega-libro">${cantidad>1?crearBoton(crearIcono('list-ordered',18)+'Índice',()=>mostrar('indiceObra',{id:d.id,zone:vistaActual.zone,lecturaGuiada:vistaActual.lecturaGuiada}),'plain'):cambio()}${controlLectura(texto)}</div>`;
 const unico=d.indiceLibro.length===1;
 const muestraProgreso=`<div class="avance-lector"><span style="width:${100*(n+1)/cantidad}%"></span></div>`;
 const botones=`<div class="row-buttons pasa-hoja">
   ${n?crearBoton(crearIcono('chevron-left',18)+'Anterior',()=>irAParte(d,n-1),'outline wide'):''}
   ${!final?crearBoton('Siguiente'+crearIcono('chevron-right',18),()=>irAParte(d,n+1),'solid wide'):crearBoton(terminado?'Marcar en curso':'Marcar como leído',resuelta,'solid wide')}
  </div>`;
 return {bar:barraInterior(d.author,botonGuardar(d.id)),cls:'article lector-peru',after:enfocar,body:`
  ${navegador}
  ${vistaActual.lecturaGuiada!==undefined?`<div class="consulta-de-obra">${crearBoton(crearIcono('arrow-left',17)+'Volver',volver,'plain')}<small>Lectura de consulta. Se conserva tu marcador.</small></div>`:''}
  <div class="mini-libro">${!n?portadaPeru(d):''}<div><span class="rotulo-obra">${escapar(d.genero)} · ${escapar(d.orientacion)}</span><h1 class="title">${escapar(d.title)}</h1><small>${cantidad>1?'Parte '+(n+1)+' de '+cantidad+' · ':''}${duracionObra(d)} de lectura${terminado?' · Leído':''}</small></div></div>
  ${cantidad>1?muestraProgreso:''}
  ${!n?`<p class="muted small introduccion-obra">${escapar(d.intro)}</p>`:''}
  ${!unico?`<h2 class="rotulo-capitulo">${escapar(titulo)}${n>comienzo?' <small>· Continuación</small>':''}</h2>`:''}
  <div class="book-reading ${S.tipoLector==='palo'?'letra-simple':''} ${d.genero==='Poesía'||d.genero==='Fábula'?'verso':''}" lang="es-PE">${texto.split('\n\n').filter(Boolean).map((p,i)=>i===parrafoDeApoyo?`<p class="evidencia-literaria"><span>${crearIcono('search',16)} Pasaje de la solución</span>${escapar(p)}</p>`:`<p>${escapar(p)}</p>`).join('')}</div>
  ${botones}
  ${cantidad>1?`<div class="navega-libro">${cambio()}${n?crearBoton('Volver al inicio',()=>irAParte(d,0),'plain'):''}</div>`:''}
  ${d.pdf?`<div class="edicion-pdf"><p class="fine">Obra completa en PDF · ${d.paginasLibro} páginas · Sin conexión</p>
  ${accionesPdf(d.pdf,d.title,0,d.toc||[])}
  ${paginaSeccion?crearBoton('Abrir esta sección en la página '+paginaSeccion,()=>leerPdf(d.pdf,d.title,paginaSeccion,d.toc),'plain'):''}</div>`:''}
  ${encabezado('Después de leer')}
  ${aviso(escapar(d.challenge),'feather','idea')}
  ${d.guide?`<details class="details"><summary>Guía de lectura${crearIcono('chevron-down',18)}</summary><p>${escapar(d.guide)}</p></details>`:''}
  ${practicaDeObra(d)}
  ${bloqueApuntes(d)}
  ${bloqueIA(d,'Acompáñame a leer «'+d.title+'», de '+d.author+'. '+(!unico?'Estoy en la sección «'+titulo+'». ':'')+'Trabaja solo con el fragmento que te compartiré. Hazme una pregunta literal, una de inferencia y una crítica. Espera mi respuesta cada vez y pide que señale qué parte del texto me sirve de evidencia. Evita adelantarme el desenlace o inventar citas.')}
  ${accesoAutor(d.author)}
  ${encabezado('Edición y procedencia')}
  <p class="fine">${escapar(d.credits)}</p>${enlaceExterno('Ver fuente del texto',d.url)}
  ${referencia&&referencia!==d.url?enlaceExterno('Ver fuente de esta sección',referencia):''}
  ${d.licencia?enlaceExterno('Licencia de la transcripción',d.licencia):''}
  ${siguienteRecurso(d,D.readings)}`};
}
