from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
base=next(x for x in json.loads((root/'content/colegio/lessons.json').read_text()) if x['id']=='c0127')
refs={
  "write": {
    "name": "British Council · Level 1 writing",
    "url": "https://learnenglishkids.britishcouncil.org/read-write/writing-practice/level-1-writing"
  },
  "articles": {
    "name": "British Council · Articles",
    "url": "https://learnenglishkids.britishcouncil.org/grammar-vocabulary/grammar-practice/articles"
  },
  "adjectives": {
    "name": "British Council · Adjectives",
    "url": "https://learnenglishkids.britishcouncil.org/grammar-vocabulary/grammar-practice/adjectives"
  },
  "pronouns": {
    "name": "British Council · Pronouns",
    "url": "https://learnenglishkids.britishcouncil.org/grammar-vocabulary/grammar-practice/pronouns"
  },
  "modals-can-cant": {
    "name": "British Council · Can and can’t",
    "url": "https://learnenglishkids.britishcouncil.org/grammar-vocabulary/grammar-practice/modals-can-cant"
  },
  "prepositions-place": {
    "name": "British Council · Prepositions of place",
    "url": "https://learnenglishkids.britishcouncil.org/grammar-vocabulary/grammar-practice/prepositions-place"
  },
  "present-simple-verb-be": {
    "name": "British Council · Present simple, verb to be",
    "url": "https://learnenglishkids.britishcouncil.org/grammar-vocabulary/grammar-practice/present-simple-verb-be"
  }
}
def sources(code):
    src=[s for s in base['sources'] if s['name'].startswith('MINEDU')]
    src.append(dict(name='MINEDU · Ciclo III, base oral del inglés (PDF, pág. 227)',url='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf#page=227'))
    return src+[refs[code]]
items=[]
def choice(line,idx,extra=False):
    q,a,b,d,exp,*hint=line.split('|')
    options=[b,d];options.insert(idx,a)
    r=dict(q=q,options=options,correct=idx,explanation=exp)
    assert len(set(options))==3
    if extra:r.update(type='choice',hint=hint[0])
    return r
def block(unit,txt):
    for raw in txt.strip().split('\n\n'):
        i=len(items)+1
        hdr,intro,s1,s2,problem,steps,answer,research,prompt,quiz,word,choice2,diag=raw.splitlines()
        comp,title,icons=hdr.split('|')
        secs=[dict(zip(['title','text'],s.split('|'),strict=True)) for s in [s1,s2]]
        q,a,h,e=word.split('|')
        extra1=dict(type='word',q=q,answers=a.split('/'),hint=h,explanation=e)
        head,*parts=diag.split('|')
        assert len(parts)==3 and len(steps.split('|'))==3 and len(icons.split())==3
        diag=dict(title=head,items=[dict(zip(['label','detail'],p.split('~'),strict=True)) for p in parts])
        items.append(dict(id=f'g01ine{i:02}',grade=1,subject='Inglés',competency=base['competency'],unit=unit,title=title,intro=intro,sections=secs,problem=problem,steps=steps.split('|'),answer=answer,research=research,prompt='Guía a una familia del Perú con un estudiante de 1.º de primaria. '+prompt+' Pide a un adulto leer el modelo en voz alta. Invita a repetirlo y después a copiar solo una parte si quiere. Espera su intento.',quiz=choice(quiz,[2,1,0,2,0,1,1,2,0,1,2,0,2,0,1][i-1]),extras=[extra1,choice(choice2,[1,2,2,0,1,2,0,1,1,0,1,2,0,2,0][i-1],True)],diagram=diag,iconos=icons.split(),sources=sources(comp)))
block('Mis primeras tarjetas en inglés',"""
write|Una etiqueta con My|📖 ✏️ 🎒
«My» quiere decir «mi». Escucha «my book», mi libro. Di las dos palabras y prueba copiarlas junto a un dibujo.
La palabra que acompaña|En «my pencil», mi lápiz, primero aparece «my» y luego el nombre del objeto. Conserva ese orden al hacer una etiqueta.
Un espacio pequeño|Si el rótulo empieza con «My», usa M grande al inicio. Deja un espacio antes de «book». Una etiqueta corta puede ir sin punto.
Dani dibujó una mochila. Si «bag» significa mochila en este ejemplo, ¿cómo rotula su dibujo para decir «Mi mochila»?
Di «my» para indicar que la mochila es tuya.|Añade «bag» y pronuncia «my bag» con ayuda.|Copia «My», deja un espacio y añade «bag».
«My bag» significa «Mi mochila».
Dibuja un lápiz y un libro. Pide que te lean «My pencil» y «My book». Pon cada etiqueta junto a su dibujo.
Prepara dos etiquetas sencillas con My para útiles del colegio. Traduce cada una y pide elegir la que corresponde a una mochila.
¿Qué etiqueta significa «Mi libro»?|My book|My bag|My pencil|«Book» es libro y «my» indica que es mío.
Completa «___ pencil», mi lápiz. Elige «My» o «Bag».|my|Busca la palabra que significa «mi».|«My pencil» identifica mi lápiz.
¿Qué etiqueta separa bien las dos palabras?|My bag|Mybag|M ybag|El espacio va entre «My» y «bag».|Di las dos partes lentamente.
Etiquetas para mis útiles|My book~Mi libro|My pencil~Mi lápiz|My bag~Mi mochila

present-simple-verb-be|Escribo I am con un personaje|👧 📛 👦
«I am» puede significar «yo soy». Usa nombres inventados para presentar a los personajes de un cuento.
Una letra especial|En inglés, «I» significa «yo». Se escribe siempre con mayúscula cuando es una palabra por sí sola. Escucha y repite «I am Ana», soy Ana.
El nombre del personaje|Deja espacios entre «I», «am» y el nombre. El nombre empieza con mayúscula y la oración termina con punto.
Un títere de Cusco se llama Leo. Completa su tarjeta «I ___ Leo.» para decir «Soy Leo».
Habla como si fueras el títere. Di «I am Leo».|Después de «I» coloca «am».|Revisa la I grande, la L del nombre y el punto final.
«I am Leo.» significa «Soy Leo».
Inventa dos títeres y presenta a cada uno. Copia solo su nombre en una tarjeta que ya tenga «I am».
Crea un personaje que use I am y un nombre ficticio. Pide completar la palabra am y revisar las letras mayúsculas.
¿Cuál dice «Soy Mila»?|I am Mila.|I Mila am.|Mila am I.|El modelo para presentarse es «I am» seguido del nombre.
Completa «I ___ Sol.» con «am» o «is».|am|Escucha «I am».|Con «I» se usa «am» en esta presentación.
¿Qué palabra significa «yo» y siempre va en mayúscula?|I|am|Leo|«I» se escribe con mayúscula cuando significa «yo».|Es una sola letra.
Tarjetas de personajes|I am Ana.~Soy Ana.|I am Sol.~Soy Sol.|I am Leo.~Soy Leo.

articles|Una pista para a y an|🐱 🍎 🥚
En inglés, «a» y «an» pueden significar «un» o «una». Escucha qué sonido empieza la palabra siguiente.
Un gato|«Cat» significa gato. Empieza con un sonido de consonante. Para escribir «un gato» usa «a cat». Repite ambas palabras con una persona adulta.
Una manzana|«Apple» significa manzana. Empieza con sonido de vocal y usamos «an apple». «Egg», huevo, también empieza con sonido de vocal. Decimos «an egg».
En una tarjeta de frutas falta una palabra. «___ apple» significa «una manzana». ¿Eliges «a» o «an»?
Escucha cómo empieza «apple».|Reconoce el sonido inicial de vocal y recuerda «an apple».|Copia «an» delante de «apple» con un espacio entre ambas.
«An apple» significa «Una manzana».
Dibuja una manzana y un gato. Copia «an» o «a» delante de la palabra que una persona adulta escriba bajo cada dibujo.
Modela a cat, an apple y an egg con sus traducciones. Pide escuchar el sonido inicial de cada nombre antes de elegir a o an.
¿Cómo se escribe «un huevo»?|An egg|A egg|An cat|«Egg» comienza con sonido de vocal y lleva «an» en este ejemplo.
Completa «___ cat», un gato. Elige «a» o «an».|a|«Cat» empieza con sonido de consonante.|Se dice y se escribe «a cat».
¿Qué palabra acompaña a «an» en los ejemplos?|Apple|Cat|Book|«Apple» comienza con sonido de vocal. «Cat» y «book» empiezan con sonido de consonante.|Recuerda la fruta.
Un objeto por tarjeta|A cat~Un gato|An apple~Una manzana|An egg~Un huevo

write|Uno y varios con la letra s|🐶 📚 🐱
Escucha «one dog», un perro, y «two dogs», dos perros. En muchos nombres en inglés, una s al final indica que hay varios.
El nombre cambia|«Book» significa libro. Si escribes dos libros, usa «two books». Mira la última letra del nombre. La s se une a «book».
Otros dibujos|«One cat» es un gato y «three cats» son tres gatos. Practica este cambio con «cat», «dog» y «book». Hay otras palabras que forman el plural de manera diferente.
En un dibujo aparecen dos perros. Copia la opción correcta para el rótulo «Two dog» o «Two dogs».
Cuenta los perros y di «two», dos.|Para varios perros añade s a «dog».|Junta «Two» y «dogs» dejando un espacio.
«Two dogs» quiere decir «Dos perros».
Dibuja primero un libro y luego tres. Pide que te lean «One book» y «Three books». Encierra la s que aparece en el segundo rótulo.
Da tres modelos de cantidad con one y two usando cat, dog y book. Pide identificar dónde añadir s. Traduce al español.
¿Qué rótulo dice «Tres gatos»?|Three cats|One cat|Two cats|«Three» significa tres y «cats» indica que hay varios gatos.
Completa «Two ___» para dos libros. Elige «book» o «books».|books|Hay más de un libro.|«Books» es el plural de «book».
¿Qué letra aparece al final de «dogs» para mostrar varios perros?|s|a|m|En este nombre, añadir s forma el plural.|Mira la última letra.
Cuento y escribo|One dog~Un perro|Two books~Dos libros|Three cats~Tres gatos
""")
block('Frases para mis dibujos',"""
present-simple-verb-be|Presento un dibujo con This is|🦙 🏠 🚲
«This is» sirve para presentar algo cercano. Señala una llama de papel y escucha «This is a llama», esta es una llama.
Primero señalo|Empieza con «This is». Para nombrar una casa, añade «a house», una casa. Repite con ayuda «This is a house».
Completo la tarjeta|Escribe una letra grande al empezar «This» y deja un espacio antes de «is». Copia el nombre con su acompañante y añade un punto al final.
Ana dibujó una bicicleta en la plaza. «A bike» significa una bicicleta. Ordena «a bike», «This» e «is» para presentarla.
Empieza por «This», la palabra con letra inicial grande.|Coloca «is» para completar el modelo «This is».|Añade «a bike» y termina con punto.
«This is a bike.» significa «Esta es una bicicleta».
Elige una bicicleta o una casa de juguete. Señálala y completa en papel «This is a ___» con «bike» o «house».
Muestra modelos de This is a con una llama, una casa y una bicicleta. Traduce cada oración y propone ordenar tres tarjetas.
¿Cuál presenta una casa?|This is a house.|This is a bike.|This is a llama.|«A house» significa una casa.
Completa «This ___ a llama.» con «is» o «am».|is|Las primeras palabras son «This is».|«This is» presenta lo que señalamos.
¿Qué palabra va al inicio del modelo para presentar un objeto?|This|house|bike|En «This is a house», la palabra inicial es «This».|Busca la primera palabra de la frase.
Muestro un dibujo|This is a llama.~Esta es una llama.|This is a house.~Esta es una casa.|This is a bike.~Esta es una bicicleta.

adjectives|Una pista de tamaño|🐘 🐜 🐕
«Big» significa grande y «small» significa pequeño o pequeña. En una etiqueta de inglés estas palabras pueden ir delante del nombre.
Grande o pequeño|Escucha «a big dog», un perro grande. «Big» aparece antes de «dog». En «a small dog», un perro pequeño, solo cambia la palabra que cuenta el tamaño.
Ordenar tres partes|Para una etiqueta deja primero «a», después el tamaño y al final el nombre. Practica con tres papelitos y repite la frase antes de copiarla.
En el dibujo hay una hormiga pequeña. Si «ant» es hormiga, ordena «small», «ant» y «a».
Elige «small» para decir pequeña.|Pon «small» antes del nombre «ant».|Coloca «a» delante del sonido de «small». Lee la etiqueta con ayuda.
«A small ant» quiere decir «Una hormiga pequeña».
Dibuja dos perros de distinto tamaño. Copia «A big dog» y «A small dog». Une cada rótulo con su dibujo.
Ayuda a formar etiquetas de tres palabras con big y small delante de dog. Cambia solo el tamaño y traduce el resultado.
¿Qué etiqueta indica un perro grande?|A big dog|A small dog|A small ant|«Big» indica que el perro es grande.
Completa «A ___ dog» para un perro pequeño. Elige «big» o «small».|small|Busca la palabra que significa pequeño.|«A small dog» presenta a un perro pequeño.
¿Cuál es el orden del modelo para una hormiga pequeña?|A small ant|A ant small|Small a ant|El tamaño «small» se coloca delante del nombre «ant».|El nombre va al final.
El tamaño en inglés|Big~Grande|A small ant~Una hormiga pequeña|A big dog~Un perro grande

write|Digo qué me gusta con I like|🍌 🍎 🎶
«I like» quiere decir «me gusta» o «me gustan». Prueba la frase en voz alta antes de completar la tarjeta de un personaje.
Una fruta que me gusta|«I like bananas» significa «Me gustan los plátanos». El nombre de la fruta aparece en plural porque hablamos de los plátanos en general.
También con música|«I like music» significa «Me gusta la música». El inicio «I like» se mantiene. Aquí «music» se escribe sin una s al final.
A Luz le gustan las manzanas. «Apples» significa manzanas. Completa su tarjeta «I ___ apples.».
Imagina que eres Luz y di «Me gustan las manzanas».|Empieza la frase en inglés con «I like».|Copia «apples» al final y agrega el punto.
«I like apples.» significa «Me gustan las manzanas».
Elige entre «bananas», «apples» y «music» para un personaje imaginario. Dibuja su gusto y completa «I like ___» con ayuda.
Propón una tarjeta con I like y tres opciones traducidas de frutas o música. Pide expresar el gusto de un personaje y revisar el espacio entre palabras.
¿Cómo escribe Luz «Me gusta la música»?|I like music.|I like apples.|I like bananas.|«Music» quiere decir música y «I like» expresa un gusto.
Completa «I ___ bananas.» con «like» o «am» para expresar un gusto.|like|Recuerda cómo empieza «Me gustan».|«I like bananas» expresa gusto por los plátanos.
¿Qué palabra se refiere a manzanas?|Apples|Music|Bananas|«Apples» significa manzanas. «Bananas» se refiere a plátanos.|Recuerda el dibujo de Luz.
Los gustos de Luz|I like bananas.~Me gustan los plátanos.|I like apples.~Me gustan las manzanas.|I like music.~Me gusta la música.

modals-can-cant|Mis habilidades con I can|🏃 🎨 🏊
«I can» significa «puedo». Escucha una acción y trata de representarla con un gesto o un dibujo.
La acción al final|En «I can run», puedo correr, la palabra «run» cuenta lo que puedes hacer. Cambia «run» por «draw» y tendrás «I can draw», puedo dibujar.
Una tarjeta de habilidades|Elige para un personaje una habilidad conocida. Escribe «I can» y completa la acción siguiendo el modelo. Puedes dejar que una persona adulta escriba las primeras palabras.
El personaje de una historieta puede nadar. Si «swim» quiere decir nadar, ¿cómo completa «I can ___»?
Recuerda que «I can» significa puedo.|Busca el verbo que nombra la acción del personaje. Es «swim».|Añade la palabra al final y cierra la oración con punto.
«I can swim.» significa «Puedo nadar».
Dibuja a un personaje que puede correr o dibujar. Completa la frase con «run» o «draw». Cuenta qué muestra tu tarjeta.
Presenta las acciones run, draw y swim con traducción. Pide completar I can para un personaje a partir de una descripción, sin practicar físicamente las acciones.
¿Qué significa «I can draw»?|Puedo dibujar.|Puedo correr.|Puedo nadar.|La palabra «draw» significa dibujar.
Elige «can» o «is». Para decir «Puedo correr» completo «I ___ run.».|can|Busca la palabra que indica una habilidad.|El modelo «I can» permite decir lo que puedo hacer.
¿Cómo dice el personaje que puede nadar?|I can swim.|I swim can.|Can swim I.|La frase empieza con «I can» y termina con la acción «swim».|La acción va al final.
Puedo hacerlo|I can run.~Puedo correr.|I can draw.~Puedo dibujar.|I can swim.~Puedo nadar.
""")
block('Mensajes con ayuda',"""
prepositions-place|Una pelota en su lugar|📦 ⚽ ⬇️
«In» significa dentro de. «On» puede significar sobre. «Under» significa debajo de. Señala una caja y repite las palabras.
En la caja|Escucha «in the box», dentro de la caja. Si la pelota descansa encima de la caja cerrada, puedes decir «on the box», sobre la caja.
Cambio una pista|En «under the box», debajo de la caja, cambia la primera palabra. «The box» sigue significando la caja.
Dibujaste una pelota dentro de una caja abierta. Completa el rótulo «___ the box» con «in» u «on».
Mira si la pelota está en el interior o en la tapa.|Para el interior elige «in».|Añade «the box» con un espacio entre las palabras.
«In the box» significa «Dentro de la caja».
Dibuja una caja y una pelota en dos posiciones. Copia la primera palabra de cada etiqueta con ayuda de una persona adulta.
Describe la posición de una pelota de papel y una caja. Traduce in, on y under. Pide completar una etiqueta breve para cada dibujo.
¿Qué significa «under the box»?|Debajo de la caja|Encima de la caja|Dentro de la caja|«Under» indica una posición inferior.
Elige «in» u «on». Encima de la caja se escribe «___ the box».|on|Piensa en una pelota sobre la tapa.|«On the box» señala que está sobre la caja.
¿Qué parte significa «la caja»?|The box|Under|On|«The box» nombra la caja y las otras palabras indican posición.|Son dos palabras que se repiten.
Busco la pelota|In the box~Dentro de la caja|On the box~Sobre la caja|Under the box~Debajo de la caja

write|Junto dos ideas con and|🍎 🍌 🧺
La palabra «and» significa «y». Ayuda a juntar dos cosas en un mensaje breve para un dibujo.
Dos frutas|«Apples» son manzanas y «bananas» son plátanos. Para nombrarlas juntas escucha «apples and bananas», manzanas y plátanos.
La palabra del medio|Copia el primer nombre, deja un espacio y escribe «and». Vuelve a dejar un espacio antes del segundo nombre. Comprueba que aparecen ambas frutas.
En una canasta hay peras y manzanas. «Pears» significa peras. Completa «Pears ___ apples».
Di el primer nombre, «pears».|Añade «and» para unirlo con otro.|Termina con «apples», manzanas.
«Pears and apples» significa «Peras y manzanas».
Dibuja dos frutas de una feria del Perú. Pide a un adulto sus nombres en inglés y únelos escribiendo «and».
Ofrece tres nombres de frutas en inglés y español. Invita a escoger dos y escribir and entre ellos para rotular una canasta.
¿Qué palabra une dos nombres con el sentido de «y»?|and|on|my|«And» une dos palabras o ideas.
Completa «Apples ___ bananas» con «and» o «under».|and|Quieres mencionar las dos frutas juntas.|La frase significa «Manzanas y plátanos».
¿Qué rótulo dice «Peras y manzanas» en ese orden?|Pears and apples|Apples and pears|Pears and bananas|Primero se nombran las peras y después las manzanas.|«Pears» debe ir al inicio.
En mi canasta|Apples~Manzanas|Bananas~Plátanos|Apples and bananas~Manzanas y plátanos

write|Una tarjeta de agradecimiento|🎁 💌 ✍️
«Thank you» significa «gracias». Escucha esas palabras, repítelas y úsalas para preparar una tarjeta de agradecimiento.
Un mensaje corto|Cuando alguien te ayuda, puedes escribir «Thank you!». En inglés el signo de admiración va al final. Deja un espacio entre las dos palabras.
Una firma de juego|Imagina que un personaje envía la tarjeta. Puede hacer un dibujo y escribir su nombre en la línea de abajo. Empieza el nombre con mayúscula.
Mila quiere agradecer a alguien que le prestó un libro. Tiene «Thank ___!» y una línea para firmar. ¿Cómo completa la tarjeta?
Di «Thank you!» con apoyo.|Después de «Thank» copia «you».|En otra línea escribe «Mila» con M grande.
La tarjeta dice «Thank you!» y lleva la firma «Mila». El mensaje significa «¡Gracias!».
Haz una tarjeta para un personaje que te ayudó en un cuento. Añade un dibujo y copia las dos palabras de agradecimiento.
Simula un préstamo de libros en una escuela del Perú. Pide preparar una tarjeta con Thank you y la firma de un personaje ficticio. Traduce el mensaje.
¿Qué quiere decir «Thank you!»?|¡Gracias!|¡Hasta luego!|¡Buenos días!|Estas dos palabras sirven para agradecer en inglés.
Completa «Thank ___!» con «you» o «book».|you|Escucha la segunda palabra de «Thank you».|«Thank you» es la expresión completa de agradecimiento.
¿Qué tarjeta deja un espacio entre las palabras?|Thank you!|Thankyou!|Th ankyou!|El espacio separa «Thank» de «you».|Busca dónde termina «Thank».
Gracias por el regalo|Motivo~Un regalo|Thank you!~¡Gracias!|Firma~Mila

present-simple-verb-be|Completo una pregunta con Is it|🐱 🐶 ❓
«Is it a cat?» significa «¿Es un gato?». Sirve para jugar a descubrir qué dibujo esconde una tarjeta.
El comienzo cambia|Escucha «It is a cat», es un gato. Si quieres preguntar, usa «Is it a cat?». Las dos primeras palabras cambian de lugar.
Un signo al final|Al escribir una pregunta en inglés, coloca el signo de pregunta solo al final. Empieza con la I mayúscula de «Is». Practica copiando las dos palabras iniciales.
Milo cree que el dibujo oculto es un perro. «A dog» significa un perro. ¿Cómo escribe «¿Es un perro?»?
Comienza la pregunta con «Is it».|Añade «a dog», un perro.|Pon un signo de pregunta al final.
«Is it a dog?» significa «¿Es un perro?».
Crea dos dibujos secretos de animales. Con un adulto, completa «Is it a ___?» con «cat» o «dog» y luego descubre el dibujo.
Juega a las tarjetas ocultas con un gato y un perro inventados. Muestra la diferencia entre It is e Is it y pide completar una sola pregunta.
¿Cuál pregunta «¿Es un gato?»?|Is it a cat?|It is a cat.|Is it a dog?|«Is it» abre la pregunta y «a cat» nombra al gato.
Elige «Is» o «My». Completa «___ it a dog?» para preguntar si es un perro.|is|Las dos primeras palabras son «Is it».|En el modelo de pregunta, «Is» va delante de «it».
¿Dónde colocas el signo de pregunta en inglés?|Solo al final|Solo al inicio|En mitad de «cat»|El modelo inglés cierra la pregunta con un solo signo al final.|Mira el modelo «Is it a cat?».
¿Quién se esconde?|A cat~Un gato|A dog~Un perro|Is it a dog?~¿Es un perro?
""")
assert len(items)==12 and len({r['id'] for r in items})==12
for row in items:
    assert row['extras'][0]['answers'][0].lower() in row['extras'][0]['q'].lower()
    assert row['competency']==base['competency']
    for pic in row['iconos']:
        nm='-'.join(f'{ord(c):x}' for c in pic if ord(c)!=0xfe0f)
        if (root/'node_modules/@twemoji/svg').is_dir():assert (root/'node_modules/@twemoji/svg'/(nm+'.svg')).is_file(),(pic,nm)
p=root/'content/peru/series/g01in_escribir.json'
p.with_suffix('.new').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p.with_suffix('.new').replace(p)
print(len(items),'fichas de Inglés',len(items)*3,'ejercicios',len(items)*3,'pictogramas',base['subject'])
