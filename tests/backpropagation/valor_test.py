import math
from src.backpropagation.valor import Valor

def derivada_numerica(f, x, eps=1e-6):
    """Calcula derivada numérica usando diferencias centrales."""
    return (f(x + eps) - f(x - eps)) / (2 * eps)

def desactivado_test_suma():
    a = Valor(2.0)
    b = Valor(3.0)
    z = a + b
    z.grad = 1.0
    z.retropropagar()

    assert math.isclose(a.grad, 1.0, rel_tol=1e-6)
    assert math.isclose(b.grad, 1.0, rel_tol=1e-6)

def desactivado_test_multiplicacion():
    a = Valor(2.0)
    b = Valor(3.0)
    z = a * b
    z.grad = 1.0
    z.retropropagar()

    # y = a * b → dy/da = b, dy/db = a
    assert math.isclose(a.grad, b.valor, rel_tol=1e-6)
    assert math.isclose(b.grad, a.valor, rel_tol=1e-6)


def test_division():
    a = Valor(2.0)
    b = Valor(4.0)
    z = a / b
    z.grad = 1.0
    z.retropropagar()

    # y = a/b → dy/da = 1/b, dy/db = -a/b^2
    assert math.isclose(a.grad, 1/b.valor, rel_tol=1e-6)
    assert math.isclose(b.grad, -a.valor/(b.valor**2), rel_tol=1e-6)


def test_potencia():
    a = Valor(2.0)
    b = Valor(3.0)
    z = a ** b
    z.grad = 1.0
    z.retropropagar()

    # y = a^b → dy/da = b*a^(b-1), dy/db = a^b * ln(a)
    dy_da = b.valor * (a.valor ** (b.valor - 1))
    dy_db = (a.valor ** b.valor) * math.log(a.valor)

    assert math.isclose(a.grad, dy_da, rel_tol=1e-6)
    assert math.isclose(b.grad, dy_db, rel_tol=1e-6)


def test_combinacion_operaciones():
    a = Valor(2.0)
    b = Valor(3.0)
    c = Valor(4.0)
    #  Construimos la siguiente expresión:
    #  y = (a*b + c) / (a ** b)
    d = a * b
    e = d + c
    f = a ** b
    y = e / f
    y.grad = 1.0
    y.retropropagar()
    e.retropropagar()
    f.retropropagar()
    d.retropropagar()    
    

    # comprobación de consistencia numérica
    def f_a(x): return ((x * b.valor + c.valor) / (x ** b.valor))
    def f_b(x): return ((a.valor * x + c.valor) / (a.valor ** x))
    def f_c(x): return ((a.valor * b.valor + x) / (a.valor ** b.valor))

    # derivadas numéricas
    da_num = derivada_numerica(f_a, a.valor)
    db_num = derivada_numerica(f_b, b.valor)
    dc_num = derivada_numerica(f_c, c.valor)

    assert math.isclose(a.grad, da_num, rel_tol=1e-4)
    assert math.isclose(b.grad, db_num, rel_tol=1e-4)
    assert math.isclose(c.grad, dc_num, rel_tol=1e-4)
