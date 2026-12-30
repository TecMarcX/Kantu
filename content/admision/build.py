"""Ejecuta python3 build.py para reproducir questions.json."""
import sys
sys.dont_write_bytecode=True
from bank import ROOT,read_set,save
import runpy

for section in ('razonamiento','aritmetica','algebra','geometria','trigonometria','fisica','quimica','avanzado'):
    path=ROOT/(section+'.py')
    if path.exists(): runpy.run_path(str(path))
for source in sorted(ROOT.glob('*.banco')):
    read_set(source.name)
save()
