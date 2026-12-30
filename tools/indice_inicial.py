"""Reduce el peso del catálogo que Android lee antes de presentar el inicio."""
def compactar(datos):
 # El índice guarda una sola copia de las unidades, áreas y tipos de ejercicios.
 # Cada ficha conserva el número que apunta al bloque de contenido detallado.
 grupos={}
 evaluaciones={}
 asignaturas={}
 resultado=dict(datos)
 for clave in ('school','college'):
  filas=[]
  for tema in datos[clave]:
   grupo=(tema['subject'],tema.get('unit'))
   grupo_id=grupos.setdefault(grupo,len(grupos))
   tipos=tuple(tema['_tests'])
   tipo_id=evaluaciones.setdefault(tipos,len(evaluaciones))
   fila=[tema['id'],tema['title'],tema['grade'],grupo_id,tipo_id,tema['_pack']]
   if 'plus' in tema:fila.append(tema['plus'])
   filas.append(fila)
  resultado[clave]=filas
 filas=[]
 for pregunta in datos['bank']:
  materia=pregunta['subject']
  indice=asignaturas.setdefault(materia,len(asignaturas))
  filas.append([pregunta['id'],pregunta['topic'],pregunta['q'],pregunta['level'],indice,pregunta['_pack']])
 resultado['bank']=filas
 resultado['tablas']=dict(grupos=list(map(list,grupos)),evaluaciones=list(map(list,evaluaciones)),asignaturas=list(asignaturas))
 return resultado

def desplegar(datos):
 if 'tablas' not in datos:return datos
 salida=dict(datos);tablas=salida.pop('tablas')
 for clave in ('school','college'):
  temas=[]
  for codigo,titulo,grado,grupo,tipo,paquete,*extra in datos[clave]:
   materia,unidad=tablas['grupos'][grupo]
   tema=dict(id=codigo,title=titulo,grade=grado,subject=materia,_tests=tablas['evaluaciones'][tipo],_pack=paquete)
   if unidad is not None:tema['unit']=unidad
   if extra:tema['plus']=extra[0]
   temas.append(tema)
  salida[clave]=temas
 salida['bank']=[dict(id=codigo,topic=tema,q=enunciado,level=nivel,subject=tablas['asignaturas'][materia],_pack=paquete)
                 for codigo,tema,enunciado,nivel,materia,paquete in datos['bank']]
 return salida
