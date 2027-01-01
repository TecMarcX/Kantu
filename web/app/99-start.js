const paginas={
 graficador:tallerCurvas,
 prototipo:tallerPrototipo,
 alimentos:alimentosDelPeru,buscarAlimento,
 indiceObra,autores:vistaAutores,autor:vistaAutor,
 cronologia:elegirCronologia,sucesos:rondaCronologica,
 glosario:listaGlosario,termino:detalleTermino,practicarPalabras:retoGlosario,
 metaSemanal:vistaMetaSemanal,informe:vistaInforme,
 dictado:tallerDictado,ordenarFrases:tallerOrdenFrases,
 escritura:tallerEscrito,escritos:misEscritos,
 afiche:tallerAfiche,hoja:tallerHoja,datos:tallerDeDatos,
 chasqui:tallerChasqui,ahorro:tallerAhorro,porcentajes:tallerPorcentajes,puesto:tallerPuesto,
 comparePhotos:compararFotos,recall:vistaRepaso,
 paper:pruebaEnHoja,paperResult:resultadoEnHoja,becas:vistaBecas,guiaBeca:guiaPostulacion27,puntajeBeca:simuladorBeca27,
 strips:tallerFracciones,abacus:tallerCanjes,shelf:estantePeru,volume:vistaPublicacion,patterns:tallerPatrones,words:vistaPalabras,printed:vistaLaminas,singlePrint:vistaLamina,mathPlay:vistaFeria,home:vistaInicio,library:vistaBiblioteca,practice:vistaPractica,progress:vistaAvance,schools:listaUniversidades,majors:listaCarreras,allCourses:listaCursos,school:detalleUniversidad,major:detalleCarrera,course:vistaCurso,schoolGallery:galeriaCurso,lesson:vistaLeccion,question:vistaPregunta,related:vistaRelacionados,bank:vistaBanco,comprension:vistaTextosAdmision,literatura:vistaLiteratura,questions:preguntasDelTema,
 search:busquedaGeneral,saved:vistaGuardados,official:vistaDocumentoOficial,exams:vistaExamenes,book:vistaLibro,books:vistaLibros,guide:vistaCuaderno,guides:vistaCuadernos,photos:vistaFotos,photo:vistaFoto,videos:vistaVideos,video:vistaVideo,readings:vistaLecturas,bibliotecas:vistaBibliotecas,reading:vistaLectura,peru:catalogoInvestigaciones,research:vistaInvestigacion,links:vistaEnlaces,
 config:vistaConfiguracion,test:vistaPrueba,result:vistaResultado,review:vistaRevision,ai:vistaIA,history:vistaIntentos,mistakes:vistaErrores,completed:vistaEstudiados,notes:vistaApuntes,settings:vistaAjustes,about:vistaCreditos
};
function iniciarAplicacion(){
 let prueba=document.createElement('div');
 prueba.style.cssText='display:flex;flex-direction:column;row-gap:1px;position:absolute;left:-10px;top:0';
 prueba.appendChild(document.createElement('i'));prueba.appendChild(document.createElement('i'));
 document.body.appendChild(prueba);if(prueba.scrollHeight!==1)document.documentElement.classList.add('no-flex-gap');prueba.remove();
 if(S.current&&S.current.ids.some(id=>!preguntas.has(id)))S.current=null;
 registrarEventos();
 actualizarVista(0);
 revisarReloj();
}
iniciarAplicacion();

