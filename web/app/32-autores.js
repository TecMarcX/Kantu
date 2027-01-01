// Los retratos remiten a su archivo y su licencia original en el atlas.
const retratosDeLecturas=new Map(D.photos.filter(v=>v.area==='Personajes'&&D.readings.some(t=>t.author===v.title)).map(v=>[v.title,v]));
function abrirAutor(autor){
 const retrato=retratosDeLecturas.get(autor);
 if(retrato)mostrar('autor',{id:retrato.id,zone:'C'});
}
function accesoAutor(nombre){
 const d=retratosDeLecturas.get(nombre);
 if(!d)return '';
 const total=D.readings.filter(t=>t.author===nombre).length;
 return crearBoton(`<img src="${escapar(d.image)}" alt="" loading="lazy"><span class="grow"><b>${escapar(nombre)}</b><small>Conoce su historia · ${contar(total,'lectura')}</small></span>${crearIcono('chevron-right',18)}`,()=>abrirAutor(nombre),'list-row relato-autor');
}
function vistaAutores(){
 const coleccion=Array.from(retratosDeLecturas.values()).sort((a,b)=>porNombre(a.title,b.title));
 const cantidad=d=>D.readings.filter(t=>t.author===d.title).length;
 return {bar:barraInterior('Autores del Perú'),cls:'biblioteca-letras',body:`
  <h1 class="title">Voces del Perú</h1>
  <p class="muted small">Elige un retrato para conocer la trayectoria de cada autor y leer sus obras.</p>
  ${campoBusqueda('Buscar por nombre o título')}
  ${zonaFiltrada(()=>{
   const lista=filtrarPor(coleccion,vistaActual.query,v=>[v.title,...D.readings.filter(t=>t.author===v.title).map(t=>t.title)].join(' '));
   return lista.length?`<div class="galeria-autores">${lista.map(d=>crearBoton(`<img alt="" src="${escapar(d.image)}" loading="lazy"><b>${escapar(d.title)}</b><small>${contar(cantidad(d),'lectura')}</small>`,()=>abrirAutor(d.title),'autor-ficha')).join('')}</div>`:sinContenido('search','Sin coincidencias','Prueba con un apellido o parte del título.');
  })}`};
}
function vistaAutor(){
 const d=db.get(vistaActual.id),obras=D.readings.filter(t=>t.author===d.title);
 const leidas=obras.filter(t=>S.librosLeidos?.[t.id]).length;
 return {bar:barraInterior('Autoría',botonGuardar(d.id)),cls:'article biblioteca-letras autor-libros',body:`
  <div class="bio-retrato">
  ${crearBoton(`<img src="${escapar(d.image)}" alt="Retrato de ${escapar(d.title)}">${crearIcono('expand',17)}`,()=>abrirRecurso(d.id),'retrato-atlas','aria-label="Ver la imagen y sus créditos"')}
  <div><span>Literatura peruana</span><h1>${escapar(d.title)}</h1><small>${escapar(d.location)}</small></div></div>
  <p class="fine">Imagen de ${escapar(d.attribution||d.author)} · ${escapar(d.license==='Public domain'?'Dominio público':d.license)}</p>
  <p>${escapar(d.intro)}</p>
  <div class="line acciones-autor">${controlLectura(d.title+'. '+d.intro)}${crearBoton('Ficha y créditos'+crearIcono('arrow-up-right',17),()=>abrirRecurso(d.id),'plain')}</div>
  ${encabezado('Para leer en Kantu',`<small class="muted">${leidas} de ${obras.length} leídas</small>`)}
  ${barraAvance(leidas,obras.length,'Obras leídas')}
  <div class="lines lista-libros">${obras.map(filaObra).join('')}</div>
  ${crearBoton('Explorar otros autores'+crearIcono('arrow-right',18),()=>mostrar('autores',{zone:'C'}),'outline wide')}
 `};
}
