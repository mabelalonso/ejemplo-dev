import math               # Funciones matemáticas básicas (sin vectores)
import numpy as np        # Arrays, operaciones vectoriales y matriciales
import matplotlib.pyplot as plt  # Graficar
from src.backpropagation.valor import Valor
from src.digraficas.utileria import digrafica


v = Valor(2.0, etiqueta='v')
b = Valor(3.0, etiqueta='b')
u = v+b
u.etiqueta = 'u'
a = Valor(4.0, etiqueta='a')
w = a*u
w.etiqueta = 'w'

print(w)
w.grad = 1 #dz/w, como z=w dw/dw=1
w.retropropagar()
u.retropropagar()
g = digrafica(w)

print(w.grad)
print(u.grad)

if g is not None:
  print("Generando imagen de la digráfica en el archivo 'digrafica_computo.svg'...")
  g.render(filename='digrafica_computo', format='svg', cleanup=True)  # genera mi_grafo.svg  
