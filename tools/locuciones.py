"""Audios originales para escuchar, ordenar y escribir en el curso de Inglés.

La compilación normal repone el audio del inventario de la edición. Solo la
preparación editorial usa Kokoro y el fonetizador de Piper. No se incluye el modelo ni el motor en el APK.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re

RAIZ = Path(__file__).resolve().parents[1]
ACTIVOS = RAIZ/'out/assets'
VERSION = {
    'model_quantized.onnx':'fbae9257e1e05ffc727e951ef9b9c98418e6d79f1c9b6b13bd59f5c9028a1478',
    'af_heart.bin':'d583ccff3cdca2f7fae535cb998ac07e9fcb90f09737b9a41fa2734ec44a8f0b',
    'voz.json':'5abb01e2403b072bf03d04fde160443e209d7a0dad49a423be15196b9b43c17f'
}


def entradas(catalogo):
    frases = {f for textos in catalogo['phrases'].values() for f in textos}
    expresiones = {t['en'] for g in catalogo['vocab'] for t in g['items']}
    return sorted(frases | expresiones)


def clave(texto):
    return hashlib.sha256(texto.encode('utf-8')).hexdigest()[:20]


def indice(catalogo, carpeta=ACTIVOS/'voces'):
    return {t:clave(t) for t in entradas(catalogo) if (carpeta/(clave(t)+'.ogg')).is_file()}


def preparar_fonemas(texto,lector):
    # Las ayudas de pronunciación solo afectan al audio. La pantalla y el
    # dictado conservan siempre el enunciado de la fuente editorial.
    nombres = {
        'Cusco':'kˈuːskO', 'Cuzco':'kˈuːskO', 'Tacna':'tˈæknə', 'Moche':'mˈOʧɛ',
        'Piura':'pjˈʊɹə', 'Trujillo':'tɹuːhˈiːjO', 'Huancayo':'wɑːŋkˈIjO',
        'Arequipa':'ɑːɹɛkˈiːpə', 'Ayacucho':'ɑːjɑːkˈuːʧO', 'Chaclacayo':'ʧɑːklɑːkˈIjO',
        'Iquitos':'iːkˈiːtOs', 'Chiclayo':'ʧɪklˈIjO', 'Cajamarca':'kɑːhəmˈɑːɹkə',
        'Lima':'lˈiːmə','Puno':'pˈuːnO','Luz':'lˈuːs','Pancho':'pˈɑːnʧO',
        'Caral':'kɑːɹˈɑːl', 'Supe':'sˈuːpɛ', 'Nasca':'nˈɑːskə', 'Pachacamac':'pɑːʧɑːkˈɑːmɑːk',
        'Chan':'ʧˈɑːn', 'Cruz':'kɹˈuːs', 'Fierro':'fjˈɛɹO', 'Luis':'lwˈiːs',
        'Peru':'pəɹˈuː', 'soles':'sˈOlɛs', 'sol':'sˈOl', 'ceviche':'sɛvˈiːʧɛ',
    }
    frase=texto.strip().replace('’',"'").replace('‘',"'")
    frase=frase.replace('July 28 and July 29','July twenty-eighth and July twenty-ninth')
    if frase[-1] not in '.?!':frase+='.'
    def leer(t):
        return ' '.join(''.join(f) for f in lector.phonemize('en-us',t))
    hablado=leer(frase)
    for termino in re.findall(r'\b[A-Za-z]+\b',frase):
        if termino in nombres:
            anterior=leer(termino)
            hablado=re.sub(r'(?<![^\s.,!?;:])'+re.escape(anterior)+r'(?=[\s.,!?;:]|$)',nombres[termino],hablado)
    for origen,destino in [('ɚɹ','ɚ'),('oʊ','O'),('əʊ','O'),('aʊ','W'),('eɪ','A'),('aɪ','I'),
                           ('ɔɪ','Y'),('tʃ','ʧ'),('dʒ','ʤ'),('ʲ',''),('̩','')]:
        hablado=hablado.replace(origen,destino)
    # Forma completa del verbo para distinguirla de su contracción en los dictados.
    if re.search(r"\bI am\b",texto):
        hablado=re.sub(r'(?<!\w)Iɐm\b','ˈI ˈæm',hablado)
    if 'sat down and read it' in texto:
        hablado=hablado.replace('ɹˈiːd','ɹˈɛd')
    # En estas oraciones «live» es el verbo vivir. En una entrevista
    # «live» significa en vivo y conserva el diptongo.
    if re.search(r'\b(artist lives|bird lives|crabs live|alpacas live|dolphin live|some live)\b',texto,re.I):
        hablado=hablado.replace('lˈIv','lˈɪv')
    if re.search(r'\b(doors close|close your book|close the door)\b',texto,re.I):
        hablado=hablado.replace('klˈOs','klˈOz')
    if re.search(r"\b(often use|let's use|please use|scientists use|sometimes use|excuse me)\b",texto,re.I):
        hablado=hablado.replace('jˈuːs','jˈuːz')
    # «Used to» como hábito pasado o familiaridad lleva /s/. En la
    # pasiva de «use» («a tool is used to…») se conserva la /z/.
    if re.search(r"\b(I|we|they|you|he|she|room|cousins|boat|am|I was|getting) used to\b",texto,re.I):
        hablado=re.sub(r'jˈuːzd(?= t[əʊ])','jˈuːs',hablado)
    if 'school club read about the exhibition' in texto:
        hablado=hablado.replace('ɹˈiːd','ɹˈɛd')
    if 'Please record the date' in texto:
        hablado=hablado.replace('ɹˈɛkɚd','ɹᵻkˈɔːɹd')
    if re.search(r'\b(Teams use open spaces|Use an imaginary street|figures also use)\b',texto):
        hablado=hablado.replace('jˈuːs','jˈuːz')
    # Distinguir el pronombre, la contracción y la consonante final del pasado.
    if texto.startswith('I remember saving'):
        hablado=hablado.replace('I ɹᵻm','ˈI ɹᵻm')
    if "so we'll still" in texto:
        hablado=hablado.replace('wiːl stˈ','wˈiːl stˈ')
    if texto=='The two teams compared their plans.':
        hablado=hablado.replace('ɛɹd ðɛ','ɛɹd, ðɛ')
    return hablado


def preparar(catalogo, carpeta, modelo, parte, partes):
    import numpy as np
    import onnxruntime as ort
    import soundfile as sonido
    from piper.phonemize_espeak import EspeakPhonemizer
    from piper.voice import ESPEAK_DATA_DIR
    for nombre,esperada in VERSION.items():
        if hashlib.sha256((modelo/nombre).read_bytes()).hexdigest()!=esperada:
            raise ValueError('Revisa la versión del archivo de voz '+nombre)
    lector=EspeakPhonemizer(ESPEAK_DATA_DIR)
    alfabeto=json.loads((modelo/'voz.json').read_text())['vocab']
    tonos=np.fromfile(modelo/'af_heart.bin',dtype=np.float32).reshape((-1,1,256))
    opciones=ort.SessionOptions()
    opciones.intra_op_num_threads=1
    opciones.inter_op_num_threads=1
    ort.set_seed(45566)
    sesion=ort.InferenceSession(str(modelo/'model_quantized.onnx'),sess_options=opciones,providers=['CPUExecutionProvider'])
    carpeta.mkdir(parents=True,exist_ok=True)
    conjunto=entradas(catalogo)
    registros={clave(t):t for t in conjunto}
    assert len(conjunto)==len(registros)
    cantidad=0
    for k,texto in sorted(registros.items())[parte::partes]:
        destino=carpeta/(k+'.ogg')
        if destino.exists():continue
        fonemas=preparar_fonemas(texto,lector)
        simbolos=[alfabeto[c]for c in fonemas if c in alfabeto]
        if not 1<=len(simbolos)<len(tonos):
            raise ValueError('Largo inesperado en '+texto)
        ritmo=.87 if len(texto.split())>2 else .8
        if texto=='It contained stories written by local children.':
            ritmo=.81
        solicitud={'input_ids':np.array([[0]+simbolos+[0]],dtype=np.int64),
                   'style':tonos[len(simbolos)],'speed':np.array([ritmo],dtype=np.float32)}
        senal=sesion.run(None,solicitud)[0].ravel()
        pico=np.max(np.abs(senal))
        if not np.all(np.isfinite(senal)) or pico<.025:
            raise ValueError('Señal defectuosa en '+texto)
        senal=senal*(.82/pico)
        audibles=np.where(abs(senal)>.003)[0]
        pieza=senal[max(0,audibles[0]-2800):audibles[-1]+5000]
        if len(pieza)<6000 or len(pieza)>24*24000:
            raise ValueError('Verificar duración de '+texto)
        provisional=destino.with_suffix('.enproceso')
        sonido.write(provisional,pieza,24000,format='OGG',subtype='VORBIS',compression_level=.76)
        with sonido.SoundFile(provisional) as audio:
            if audio.channels!=1 or audio.samplerate!=24000 or len(audio)!=len(pieza):
                raise ValueError('Duración inesperada de '+texto)
        provisional.replace(destino)
        cantidad+=1
        if cantidad%100==0:print('Generados',cantidad,flush=True)
    print('Total nuevo',cantidad,'en el grupo',parte+1,'de',partes)



if __name__=='__main__':
    opciones=argparse.ArgumentParser(description=__doc__)
    opciones.add_argument('--modelo',type=Path,required=True)
    opciones.add_argument('--destino',type=Path,default=ACTIVOS/'voces')
    opciones.add_argument('--parte',type=int,default=0)
    opciones.add_argument('--partes',type=int,default=1)
    args=opciones.parse_args()
    if not 0<=args.parte<args.partes:opciones.error('La primera parte se identifica con 0.')
    catalogo=json.loads((ACTIVOS/'data.js').read_text().removeprefix('window.KD=').rstrip('; \n'))
    preparar(catalogo,args.destino,args.modelo,args.parte,args.partes)
