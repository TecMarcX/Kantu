// Cada escrito se guarda por separado. Las autoevaluaciones no alteran las notas.
const prefijoEscrito='kantu.escrito.1.';
const tiposEscritos=[
 ['explica','Explicación','Explícale la idea a alguien que recién conoce el tema. Incluye un ejemplo y explica qué demuestra.',
 'El sonido cambia cuando cambia la vibración. Por ejemplo, al pulsar una cuerda corta y tensa se oye un sonido más agudo que al pulsar una más larga del mismo material, grosor y tensión. La cuerda corta vibra con más rapidez.',
 ['Presenté una idea central con mis palabras.','Puse un ejemplo concreto del tema.','Expliqué la relación entre el ejemplo y la idea.']],
 ['relato','Relato','Crea una historia breve en la que un personaje use algo de este tema para superar una dificultad.',
 'Al bajar de la combi, Pilar descubrió que su chompa tenía un huequito. Pensó en botarla. En el taller del colegio encontró unos retazos y aprendió a coser un parche. Al salir, todos querían saber cómo se hacía aquella mariposa de tela.',
 ['Se entiende quién participa y dónde ocurre.','Conté qué dificultad encontró el personaje.','El desenlace se relaciona con el tema que estudié.']],
 ['pasos','Procedimiento','Escribe una guía para que otra persona pueda seguir tu solución y comprobarla.',
 'Para repartir S/ 36 en partes iguales entre tres personas, separa primero S/ 30. Entrega S/ 10 a cada una. Luego divide los seis soles que quedan y añade S/ 2 a cada parte. Comprueba que tres veces S/ 12 dan S/ 36.',
 ['Dije qué se quiere conseguir y qué datos se tienen.','Cada paso se puede hacer en el orden indicado.','Incluí una forma de comprobar el resultado.']],
 ['opina','Opinión','Elige una decisión o una propuesta relacionada con el tema. Defiéndela con una razón y un ejemplo. Piensa en alguien que opina distinto.',
 'Propongo que el aula tenga un estante de intercambio, porque un mismo libro puede llegar a varias familias. Por ejemplo, un cuento que terminé ayer podría interesarle a mi compañero. A quien tema perder su libro le propondría usar una ficha de préstamo.',
 ['Expresé una posición que se entiende.','La sostuve con una razón y un ejemplo pertinente.','Consideré otra opinión y le di una respuesta respetuosa.']],
 ['compara','Comparación','Elige dos elementos del tema. Compáralos con un mismo criterio. Señala algo que compartan y una diferencia que importe.',
 'Tanto la vicuña como la alpaca son camélidos andinos que producen fibra. La alpaca es doméstica, mientras que la vicuña vive en estado silvestre. Esta diferencia importa al pensar en cómo se cuida a cada animal.',
 ['Nombré lo que comparo y el criterio de comparación.','Expliqué una semejanza y una diferencia.','Dije para qué sirve conocer esa diferencia.']],
 ['noticia','Noticia','Imagina un hecho en un colegio ficticio. Escribe un titular y cuenta qué pasó, cuándo, dónde y quiénes participaron. Indica de dónde sale cada cifra.',
 'Los estudiantes de quinto inauguraron una biblioteca de aula. Este viernes, en la escuela ficticia Valle Claro, el grupo presentó su colección. Según el inventario del salón, la biblioteca tiene 48 libros de cuentos y 12 historietas.',
 ['Mi titular coincide con el hecho que cuento.','Se entiende qué ocurrió, cuándo, dónde y quién participó.','Identifiqué el origen de las cifras y evité exagerarlas.']],
 ['informe','Informe de observación','Describe qué buscaste averiguar, cómo observaste y qué registraste. Termina con una conclusión que se sostenga en los datos. Aclara si el caso es inventado.',
 'Quise saber si todas las hojas del dibujo tenían igual forma. Comparé el borde de cinco hojas del mismo recuadro. Tres tenían el borde liso y dos, dentado. En ese dibujo hay al menos dos formas de borde. Esta muestra no representa a todo el bosque.',
 ['Se entiende la pregunta y cómo la investigué.','Separé lo que observé de lo que deduje.','Mi conclusión indica a qué situaciones se aplica.']],
 ['fuente','Comentario de una fuente','Elige una fuente de la ficha. Registra su título o entidad, explica un dato con tus palabras y plantea una pregunta que el dato deje abierta.',
 'El mapa de museos del Ministerio de Cultura sitúa al Museo Nacional Chavín en Áncash. Así puedo ubicarlo dentro de una región del país. Para saber qué piezas se exhiben esta semana tendría que consultar al propio museo.',
 ['Identifiqué la fuente que sí consulté.','Separé el dato de mi interpretación.','Expliqué qué me falta averiguar o qué límite tiene la fuente.']]
];
function tipoSugerido(ficha){
 const titulo=normalizar(ficha.title);
 if(/noticia|titular|periodistico/.test(titulo))return 'noticia';
 if(/registro de datos|indago|observaciones|muestra de|informe|indagacion/.test(titulo))return 'informe';
 if(ficha.subject==='Matemática'||/procedimiento|instrucciones|paso a paso|algoritmo|instructivo|receta/.test(titulo))return 'pasos';
 if(/cuento|anecdota|personaje|historieta|narracion|relato/.test(titulo))return 'relato';
 if(/compar|contraste|semejanza|diferencias|similitud/.test(titulo))return 'compara';
 if(/debate|opinion|argument|propuesta|acuerdo|postura|discrep/.test(titulo))return 'opina';
 if(ficha.grade>=5&&/fuente|noticia|testimonio|documento|reportaje|evidencia/.test(titulo))return 'fuente';
 return 'explica';
}
function permiteEscribir(ficha){
 return ficha.kind==='college'||ficha.kind==='school'&&ficha.grade>=3&&ficha.subject!=='Inglés';
}
function recuperarEscrito(id){
 try{
  const escrito=JSON.parse(localStorage.getItem(prefijoEscrito+id));
  if(escrito&&typeof escrito.texto==='string'&&Array.isArray(escrito.marcas)&&tiposEscritos.some(tipo=>tipo[0]===escrito.tipo))return escrito;
 }catch(e){}
 return null;
}
function listaEscritos(){
 let lista=[];
 try{
  for(const clave of Object.keys(localStorage)){
   if(!clave.startsWith(prefijoEscrito))continue;
   const id=clave.slice(prefijoEscrito.length),ficha=db.get(id);
   if(!ficha||!permiteEscribir(ficha))continue;
   const escrito=recuperarEscrito(id);
   if(escrito&&(escrito.texto||escrito.antes))lista.push({ficha,escrito});
  }
 }catch(e){}
 return lista.sort((a,b)=>b.escrito.fecha-a.escrito.fecha);
}
function palabrasEscrito(texto){
 return texto.match(/[a-záéíóúüñ0-9]+(?:[’'-][a-záéíóúüñ0-9]+|[.,][0-9]+)*/gi)||[];
}
function sugerenciasTexto(texto){
 const limpio=texto.trim(),resultados=[];
 if(!limpio)return [];
 if(/^[¿¡«(“"—\s]*[a-záéíóúüñ]/.test(limpio))resultados.push('Revisa si la primera palabra debe empezar con mayúscula.');
 if(/[a-záéíóúüñ0-9]$/i.test(limpio))resultados.push('Revisa el signo que cierra la última oración.');
 if(/[ \t]+[.,!?…]/.test(limpio))resultados.push('Busca un espacio antes de un signo de puntuación. ¿Lo necesitas?');
 for(const par of ['¿?','¡!','()','«»']){
  if(limpio.split(par[0]).length!==limpio.split(par[1]).length)resultados.push('Cuenta los signos '+par[0]+' y '+par[1]+'. Revisa si falta alguno.');
 }
 const repetida=limpio.toLowerCase().match(/(?:^|[^a-záéíóúüñ])([a-záéíóúüñ]+)\s+\1(?![a-záéíóúüñ])/);
 if(repetida)resultados.push('Aparece «'+repetida[1]+'» dos veces seguidas. ¿Era tu intención?');
 if(limpio.split(/[.!?…\n]/).some(t=>palabrasEscrito(t).length>36))resultados.push('Hay una frase larga. Prueba leerla en voz alta y decide si conviene dividirla.');
 return resultados;
}
function enlaceEscritura(ficha){
 if(!permiteEscribir(ficha))return '';
 const existe=recuperarEscrito(ficha.id);
 return filaConEnlace(existe?'Continuar mi escrito':'Escribe sobre el tema',existe?'Abre tu texto y revisa tus cambios':'Redacta, mejora y guarda una segunda versión','notebook-pen',()=>mostrar('escritura',{zone:ficha.zone,id:ficha.id}));
}
function formatoEscrito(ficha,escrito){
 const tipo=tiposEscritos.find(t=>t[0]===escrito.tipo);
 return [ficha.title,nivelDelTema(ficha)+' · '+ficha.subject,tipo[1],escrito.antes?'Mi primera versión\n'+escrito.antes:'',escrito.antes?'Mi revisión\n'+escrito.texto:escrito.texto,'Mi autoevaluación\n'+tipo[4].map((t,i)=>(escrito.marcas.includes(i)?'✓ ':'□ ')+t).join('\n')].filter(Boolean).join('\n\n');
}
function exportarEscrito(ficha,escrito){
 const texto=formatoEscrito(ficha,escrito);
 if(esAndroid)window.Kantu.notes(texto);else copiarTexto(texto);
}
function misEscritos(){
 const lista=listaEscritos();
 let cuerpo=lista.length?campoBusqueda('Buscar en mis escritos')+zonaFiltrada(()=>paginar(filtrarPor(lista,vistaActual.query,a=>a.ficha.title+' '+a.ficha.subject+' '+a.escrito.texto),({ficha,escrito})=>filaConEnlace(ficha.title,nivelDelTema(ficha)+' · '+fechaCorta(escrito.fecha)+' · '+(escrito.antes?'Revisión':'Borrador'),escrito.antes?'book-copy':'pen-line',()=>mostrar('escritura',{zone:ficha.zone,id:ficha.id})))):sinContenido('notebook-pen','Aquí guardarás tus escritos','Desde 3.º de primaria, abre un tema en español o un curso de universidad. Elige «Escribe sobre el tema» para empezar.');
 return {bar:barraInterior('Mis escritos'),body:cuerpo+'<p class="fine">Tus textos se guardan en este dispositivo. Puedes exportar cada uno desde su página. Las autoevaluaciones quedan separadas de tus resultados en las pruebas.</p>',cls:'article'};
}
function tallerEscrito(){
 const ficha=db.get(vistaActual.id);
 const escrito=(vistaActual.errorGuardado&&vistaActual.escrito)||(vistaActual.escrito=recuperarEscrito(ficha.id)||vistaActual.escrito||{tipo:tipoSugerido(ficha),texto:'',antes:'',marcas:[]});
 const tipo=tiposEscritos.find(t=>t[0]===escrito.tipo);
 const revision=!!escrito.antes,hayTexto=()=>!!palabrasEscrito(escrito.texto).length;
 const guardar=()=>{
  escrito.fecha=Date.now();
  try{
   if(!escrito.texto.trim()&&!revision)localStorage.removeItem(prefijoEscrito+ficha.id);
   else localStorage.setItem(prefijoEscrito+ficha.id,JSON.stringify(escrito));
   vistaActual.errorGuardado=false;
  }catch(e){vistaActual.errorGuardado=true}
  estadoGuardado();
 };
 function estadoGuardado(){
  const zona=$('#estado-escrito');
  if(!zona)return;
  zona.textContent=vistaActual.errorGuardado?'No se pudo guardar. Exporta el texto antes de salir.':(escrito.texto.trim()||revision)?'Guardado en el dispositivo':'Guardado automático';
  zona.classList.toggle('warn',!!vistaActual.errorGuardado);
 }
 function comprobar(){
  if(!hayTexto()){mensajeCorto('Escribe tu primera idea para continuar.');$('#mi-escrito').focus();return}
  if(!revision){
   escrito.antes=escrito.texto;
   guardar();
  }
  vistaActual.ver=true;actualizarVista(0,true);
 }
 function marcar(i){
  if(escrito.marcas.includes(i))escrito.marcas=escrito.marcas.filter(n=>n!==i);
  else escrito.marcas.push(i);
  guardar();
  actualizarVista();
 }
 function borrar(){
  confirmarAccion('¿Borrar este escrito?',revision?'Se borrarán las dos versiones y las marcas de revisión de este tema.':'Se borrará el borrador de este tema.','Borrar escrito',()=>{
   try{localStorage.removeItem(prefijoEscrito+ficha.id)}catch(e){mensajeCorto('No se pudo borrar el escrito.');return}
   for(const pagina of historialVistas.concat([vistaActual]))if(pagina.name==='escritura'&&pagina.id===ficha.id){pagina.escrito=null;pagina.ver=false;pagina.errorGuardado=false}actualizarVista(0,true);
  });
 }
 const revisar=!!vistaActual.ver;
 const fases=['Escribe','Revisa','Compara'];
 const paso=revisar&&escrito.antes!==escrito.texto?2:revision?1:0;
 const titulo=revision?'Mi segunda versión':'Mi primer borrador';
 const numero=()=>contar(palabrasEscrito(escrito.texto).length,'palabra');
 const eliminar=()=>crearBoton('Borrar escrito',borrar,'plain wide','id="borrar-escrito"'+(!escrito.texto&&!revision?' hidden':''));
 const editar=()=>{vistaActual.ver=false;actualizarVista(0,true)};
 const sugerencias=revisar?sugerenciasTexto(escrito.texto):[];
 const consejo=ficha.kind==='college'||ficha.grade>6?'Relaciona una idea del tema con un caso peruano y menciona la fuente de los datos que uses.':ficha.grade<5?'Empieza con una oración. Luego agrega un detalle que ayude a entenderla.':'Imagina que otra sección de tu colegio leerá el texto. Piensa qué información necesitará.';
 const consigna=`<section class="esc-consigna">
 <span class="fine">${escapar(nivelDelTema(ficha))} · ${escapar(ficha.subject===cursoCastellano?'Castellano de apoyo':ficha.subject)}</span>
 <h1 class="title">${escapar(ficha.title)}</h1>
 ${revision?crearEtiqueta(tipo[1],'pen-line'):selector('Tipo de texto',tiposEscritos.map(t=>[t[0],t[1]]),escrito.tipo,v=>{escrito.tipo=v;escrito.marcas=[];guardar();actualizarVista()},'esc-tip')}
 <p>${escapar(tipo[2])}</p></section>`;
 const ayuda=`<details class="details esc-ayuda"><summary>${crearIcono('book-open-text',19)} Un ejemplo con otro tema ${crearIcono('chevron-down',18)}</summary>
 <p>${escapar(tipo[3])}</p><p class="fine">${escapar(consejo)}</p></details>
 <details class="details esc-ayuda"><summary>${crearIcono('notebook-text',19)} Recordar la lección ${crearIcono('chevron-down',18)}</summary>
 <p>${escapar(ficha.intro)}</p><p>${escapar(ficha.research)}</p>${mostrarFuentes(ficha.sources||[])}</details>`;
 const texto=(etiqueta,contenido)=>`<div class="esc-version"><div class="line"><b>${escapar(etiqueta)}</b><span class="fine">${contar(palabrasEscrito(contenido).length,'palabra')}</span></div><div class="esc-parrafos">${escapar(contenido)}</div></div>`;
 const criterios=`<div class="line esc-autoeval"><h2>Mi autoevaluación</h2>${crearEtiqueta(escrito.marcas.length+' de 3','list-checks')}</div>
 <p class="fine">Marca lo que lograste. Tú decides qué hace falta mejorar.</p>
 <div class="esc-revision">${tipo[4].map((p,i)=>{const ok=escrito.marcas.includes(i);return crearBoton(crearIcono(ok?'square-check-big':'square',20)+escapar(p),()=>marcar(i),ok?'esc-listo':'',`aria-pressed="${ok}"`)}).join('')}</div>`;
 const herramientas=`<div class="esc-pie">${crearBoton(crearIcono('file-down',18)+(esAndroid?'Exportar texto':'Copiar texto'),()=>{if(hayTexto()||revision)exportarEscrito(ficha,escrito);else mensajeCorto('Primero escribe una idea.')},'outline wide')}${eliminar()}</div>`;
 const redactor=`${ayuda}
 ${revision?`<details class="details"><summary>${crearIcono('history',18)} Ver mi primera versión ${crearIcono('chevron-down',18)}</summary><div class="esc-parrafos">${escapar(escrito.antes)}</div></details>`:''}
 <div class="line esc-label"><label for="mi-escrito">${titulo}</label><span id="num-escrito" class="fine">${numero()}</span></div>
 <textarea id="mi-escrito" rows="6" maxlength="4000" spellcheck="true" lang="es-PE" placeholder="${revision?'Reescribe las partes que quieras mejorar…':'Escribe con tus palabras…'}" aria-describedby="datos-escrito" ${accion(e=>{
  escrito.texto=e.target.value;
  escrito.marcas=[];
  guardar();
  $('#num-escrito').textContent=numero();
  $('#borrar-escrito').hidden=!escrito.texto&&!revision;
  if($('#sonido-escrito'))$('#sonido-escrito').hidden=!hayTexto();
  if(vozActiva)detenerVoz();
 },'input')}>${escapar(escrito.texto)}</textarea>
 <div class="esc-estado"><span class="fine" id="estado-escrito" role="status"></span>${esAndroid?crearBoton(crearIcono('volume-2',18)+' Escuchar',()=>leerEnVozAlta(escrito.texto),'plain tts','id="sonido-escrito"'):''}</div>
 <p class="fine" id="datos-escrito">${revision?'Al editar se reinician las tres marcas de revisión. Tu primera versión se conserva.':'Usa nombres inventados y evita datos personales. Al revisar, guardaremos esta primera versión.'}</p>
 ${crearBoton(crearIcono(revision?'book-copy':'clipboard-check',19)+(revision?'Comparar versiones':'Revisar mi borrador'),comprobar,'solid wide')}`;
 const tutor=`Quiero revisar un texto de tipo «${tipo[1].toLowerCase()}» sobre «${ficha.title}». Estudio en ${nivelDelTema(ficha).toLowerCase()} en el Perú. Pregúntame por mi borrador sin datos personales. Mis criterios son los siguientes. ${tipo[4].join(' ')} Revisa un criterio a la vez, menciona una frase que lo cumpla, formula una pregunta concreta para mejorar otra parte y espera mis cambios. Deja que yo redacte.`;
 const comparacion=revisar?`<div class="esc-compara">${texto(escrito.antes===escrito.texto?'Mi borrador':'Primera versión',escrito.antes)}${escrito.antes===escrito.texto?'':texto('Segunda versión',escrito.texto)}</div>
 ${escrito.antes===escrito.texto?'<p class="fine">Aún no has cambiado el texto. Al editar una copia podrás comparar las dos versiones.</p>':''}
 ${encabezado('Pistas de escritura')}
 ${sugerencias.length?`<ul class="esc-pistas">${sugerencias.map(p=>'<li>'+escapar(p)+'</li>').join('')}</ul>`:'<p>Lee tu texto en voz alta. ¿Queda clara la idea que querías comunicar?</p>'}
 <p class="fine">Kantu busca algunas señales de puntuación, uso de mayúsculas y repetición. El sentido y las fuentes se revisan aparte.</p>
 ${criterios}
 ${crearBoton(crearIcono('pencil-line',18)+(escrito.antes===escrito.texto?'Editar una copia':'Seguir mejorando'),editar,'solid wide')}
 ${bloqueIA(ficha,tutor)}`:'';
 return {bar:barraInterior('Taller de escritura',botonIcono('notebook-tabs','Mis escritos',()=>mostrar('escritos'))),cls:'article esc-taller',body:`
 <ol class="esc-fases">${fases.map((f,i)=>`<li ${i===paso?'aria-current="step"':''}><b>${i+1}</b>${f}</li>`).join('')}</ol>
 ${consigna}
 ${revisar?comparacion:redactor}
 ${revisar?'<p class="fine" id="estado-escrito" role="status"></p>':''}
 ${herramientas}`,after:()=>{estadoGuardado();const oir=$('#sonido-escrito');if(oir)oir.hidden=!hayTexto()}};
}
