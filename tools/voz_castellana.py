"""Edición de las lecturas y los dictados de Colegio. Los audios viajan en el APK."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

from catalog import DEST, PERU, ROOT, rd, savej
from locuciones import clave, VERSION

INDICE = PERU/'narraciones.json'
ORIGEN = {k:v for k,v in VERSION.items() if k != 'af_heart.bin'}
ORIGEN['ef_dora.bin'] = 'f66ec66bd295acb18372e37008533a9a3228483ccd294e7538d5d9294ac9a532'


def adjuntar(temas):
    """Si se modifica un texto, la edición previa no se usará con el texto nuevo."""
    pistas = rd(INDICE, {})
    for tema in temas:
        entrada = pistas.get(tema['id'])
        if entrada and clave(tema.get('audioText', '')) == entrada['texto']:
            tema['escuchaLocal'] = entrada['escucha']
            tema['dictadoLocal'] = entrada['dictado']


def dictados(textos):
    # Se ejecutan exactamente los mismos dos selectores de oraciones que en Android.
    js = ROOT/'web/app'
    codigo = ''
    for ruta, inicio, fin in [('23-escritura.js', 'palabrasEscrito', 'sugerenciasTexto'),
                              ('24-escucha.js', 'oracionesDictado', 'frasesDeDictado')]:
        archivo = (js/ruta).read_text()
        codigo += archivo[archivo.index('function '+inicio+'('):archivo.index('function '+fin+'(')]+'\n'
    codigo += """const textos=JSON.parse(require('fs').readFileSync(0,'utf8'));
process.stdout.write(JSON.stringify(textos.map(oracionesDictado)));"""
    return json.loads(subprocess.check_output(['node','-e',codigo], input=json.dumps(textos).encode()))


def trocear(texto):
    texto = re.sub(r'\s+', ' ', texto).strip()
    texto = re.sub(r'[«»“”"]','', texto)
    texto = re.sub(r'\s*[–—]\s*', ' ', texto).strip()
    for frase in re.split(r'(?<=[.!?…]) (?=[A-ZÁÉÍÓÚÑÜ¿¡])',texto):
        if frase:
            yield frase


def armar(temas):
    lecturas = [(d['id'],d['audioText']) for d in temas if d.get('audioText') and d['subject'] != 'Inglés']
    seleccion = dictados([v for _,v in lecturas])
    catalogo, frases = {}, {}
    def registrar(t):
        huella = clave(t)
        assert frases.setdefault(huella,t) == t
        return huella
    for (tema,texto),elegidas in zip(lecturas,seleccion,strict=True):
        escucha = [registrar(s) for s in trocear(texto)]
        dictado = [registrar(s) for s in elegidas]
        assert 1 <= len(escucha) <= 30
        catalogo[tema] = dict(texto=clave(texto),escucha=escucha,dictado=dictado)
    return catalogo, frases


def fonemas(lector,texto):
    # Solo cambia la pronunciación de las siglas. El texto se muestra intacto.
    para_leer = re.sub(r'\bMINEDU\b','Minedu',texto)
    para_leer = re.sub(r'\bCOAR\b','Coar',para_leer).replace('…', '.')
    if para_leer[-1] not in '.?!':para_leer += '.'
    resultado = ' '.join(''.join(parte) for parte in lector.phonemize('es-419',para_leer))
    for origen,fin in [('tʃ','ʧ'),('dʒ','ʤ'),('ʲ',''),('̩','')]:
        resultado = resultado.replace(origen,fin)
    return resultado


def sintetizar(frases,modelo,carpeta,parte,partes):
    import numpy as np
    import onnxruntime as ort
    import soundfile as sonido
    from piper.phonemize_espeak import EspeakPhonemizer
    from piper.voice import ESPEAK_DATA_DIR
    for nombre,esperada in ORIGEN.items():
        if hashlib.sha256((modelo/nombre).read_bytes()).hexdigest()!=esperada:
            raise ValueError('Revisa la versión del archivo de voz '+nombre)
    lector = EspeakPhonemizer(ESPEAK_DATA_DIR)
    alfabeto = rd(modelo/'voz.json')['vocab']
    tonos = np.fromfile(modelo/'ef_dora.bin',dtype=np.float32).reshape((-1,1,256))
    ajustes = ort.SessionOptions()
    ajustes.intra_op_num_threads=1
    ajustes.inter_op_num_threads=1
    ort.set_seed(88129)
    motor = ort.InferenceSession(str(modelo/'model_quantized.onnx'),sess_options=ajustes,providers=['CPUExecutionProvider'])
    carpeta.mkdir(parents=True,exist_ok=True)
    nuevas = 0
    for codigo,texto in sorted(frases.items())[parte::partes]:
        ruta = carpeta/(codigo+'.ogg')
        if ruta.exists():continue
        assert clave(texto)==codigo
        cadena = fonemas(lector,texto)
        lista = [alfabeto[i] for i in cadena if i in alfabeto]
        if not 1<=len(lista)<len(tonos):raise ValueError('Fuera de rango '+texto)
        solicitud = {'input_ids':np.array([[0]+lista+[0]],dtype=np.int64),
                     'style':tonos[len(lista)],'speed':np.array([.91],dtype=np.float32)}
        pista = motor.run(None,solicitud)[0].ravel()
        pico = np.max(np.abs(pista))
        if not np.all(np.isfinite(pista)) or pico<.025:raise ValueError('Señal inválida para '+texto)
        pista = pista*(.83/pico)
        indices = np.where(abs(pista)>.003)[0]
        recorte = pista[max(0,indices[0]-2250):indices[-1]+4800]
        if not 4800 < len(recorte) < 41*24000:raise ValueError('Verificar duración de '+texto)
        aux = ruta.with_suffix('.enproceso')
        sonido.write(aux,recorte,24000,format='OGG',subtype='VORBIS',compression_level=.85)
        with sonido.SoundFile(aux)as archivo:
            assert archivo.samplerate==24000 and archivo.channels==1 and len(archivo)==len(recorte)
        aux.replace(ruta)
        nuevas+=1
        if nuevas%50==0:print('Grabadas',nuevas,flush=True)
    print('Terminadas',nuevas,'en el grupo',parte+1,'de',partes)


def preparar():
    from catalog import datas
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--modelo',type=Path)
    cli.add_argument('--carpeta',type=Path,default=DEST/'escucha')
    cli.add_argument('--guion',type=Path)
    cli.add_argument('--desde',type=Path)
    cli.add_argument('--parte',type=int,default=0)
    cli.add_argument('--partes',type=int,default=1)
    cli.add_argument('--publicar',action='store_true')
    args = cli.parse_args()
    if not 0<=args.parte<args.partes:cli.error('Las partes empiezan en cero.')
    if args.desde:
        if not args.modelo or args.publicar:cli.error('El guion previo se emplea solo para sintetizar.')
        frases=rd(args.desde)
    else:
        lecturas,frases=armar(datas())
        print(len(lecturas),'lecturas',len(frases),'audios distintos',sum(len(a['dictado']) for a in lecturas.values()),'frases de dictado')
    if args.guion:savej(args.guion,frases)
    if args.modelo:sintetizar(frases,args.modelo,args.carpeta,args.parte,args.partes)
    if args.publicar:
        archivos={p.stem for p in (DEST/'escucha').glob('*.ogg')}
        if archivos != set(frases):
            raise ValueError('Faltan %s audios y sobran %s'%(len(set(frases)-archivos),len(archivos-set(frases))))
        savej(INDICE,lecturas)


if __name__=='__main__':
    preparar()
