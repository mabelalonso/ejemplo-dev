import math

class Valor:

    def __init__(self, valor, x_entradas=(), operacion='', etiqueta=''):
        self.valor = valor                 # valor numérico de este nodo
        self.grad = 0.0 # dz/dvariable                   # derivada asociada
        self.retropropagar = lambda: None  # función para propagar gradiente hacia atrás
        self.x_entradas = x_entradas       # entradas que definen a este valor
        self.operacion = operacion         # operación que generó este nodo
        self.etiqueta = etiqueta           # nombre opcional

    def __repr__(self):
        return f"Valor(dato={self.valor})"

    # x1 + x2
    def __add__(self, x2):
      x1 = self
      res_suma = x1.valor + x2.valor
      x_entradas = (x1,x2)
      operacion = "+"
      etiqueta = ''
      y = Valor(res_suma,x_entradas,operacion,etiqueta)

      def retro():
        # z = f(y)
        # y = x1 + x2
        # dz/dx1 = (dz/dy)(dy/dx1)
        #
        dz_dy = y.grad # dz/dy
        dy_dx1 = 1
        dz_dx1 = dz_dy * dy_dx1
        x1.grad += dz_dx1 #dz/dx1

        # y = x1+x2
        #dz/dx2 = (dz/dy)(dy/dx2)
        #dz_dy = y.grad
        dy_dx2 = 1
        dz_dx2 = dz_dy * dy_dx2
        x2.grad += dz_dx2

      y.retropropagar = retro

      return y

    # x1*x2
    def __mul__(self, x2):
      x1 = self
      res_mult = x1.valor * x2.valor
      x_entradas = (x1,x2)
      operacion = "*"
      etiqueta = ''
      y = Valor(res_mult,x_entradas,operacion,etiqueta)

      def retro():
          # y = x1*x2
          # dz/dx1 = (dz/dy)(dy/dx1)
          dz_dy = y.grad
          dy_dx1 = x2.valor
          dz_dx1 = dz_dy * dy_dx1          
          x1.grad += dz_dx1

          # dz/dx2 = (dz/dy)(dy/dx2)
          #dz_dy = y.grad
          dy_dx2 = x1.valor
          dz_dx2 = dz_dy * dy_dx2          
          x2.grad += dz_dx2

      y.retropropagar = retro

      return y 
    
    # x1 / x2
    def __truediv__(self, x2):
        x1 = self
        y = Valor(x1.valor / x2.valor, (x1, x2), '/')

        def retro():
            # Requiere calcular dz/dx1 y dz/dx2, dichos valores los tiene que
            # asignar a x1.grad y x2.grad respectivamente.
            # 
            # Recuerde que la convención es que para cualquier variable v
            #        v.grad es lo mismo que dz/dv.
            # 
            # En general, para cualquier variable de entrada xi, por la 
            # regla de la cadena se cumple que:
            #    dz/dxi = (dz/dy)(dy/dxi) ...(1)
            #          
            # Por la convención se tiene lo siguiente:                                      
            #    xi.grad = dz/dxi
            #    y.grad  = dz/dy
            #
            # Por otra parte, para calcular dy/dxi, considere que:
            #    y = f(x1, x2 ,... ,xi ,... ,xn)
            # Luego:
            #    dy/dxi = ∂(y)/∂xi 
            #       
            # Es decir:
            #    dz_dxi = (y.grad) * (∂(y)/∂xi)
            # Luego:
            #    xi.grad += dz_dxi <- IMPORTANTE: se debe acumular con += en operaciones más complejas
            #
            # Por lo que sólo requiere calcular ∂(y)/∂xi para obtener xi.grad.

            # Ahora para x1:
            # y = x1 / x2            
            #@TODO Implementar dz_dx1
            dz_dx1 = 0 # Reemplazar por la expresión correcta
            x1.grad += dz_dx1

            # Ahora para x2:
            # y = x1 / x2
            #@TODO Implementar dz_dx2
            dz_dx2 = 0 # Reemplazar por la expresión correcta
            x2.grad += dz_dx2
                      
        y.retropropagar = retro

        return y

    # x1 ** x2  (potencia)
    def __pow__(self, x2):
        x1 = self
        y = Valor(x1.valor ** x2.valor, (x1, x2), '**')

        def retro():
            # Requiere calcular dz/dx1 y dz/dx2, dichos valores los tiene que
            # asignar a x1.grad y x2.grad respectivamente.
            # 
            # Recuerde que la convención es que para cualquier variable v
            #        v.grad es lo mismo que dz/dv.
            # 
            # En general, para cualquier variable de entrada xi, por la 
            # regla de la cadena se cumple que:
            #    dz/dxi = (dz/dy)(dy/dxi) ...(1)
            #          
            # Por la convención se tiene lo siguiente:                                      
            #    xi.grad = dz/dxi
            #    y.grad  = dz/dy
            #
            # Por otra parte, para calcular dy/dxi, considere que:
            #    y = f(x1, x2 ,... ,xi ,... ,xn)
            # Luego:
            #    dy/dxi = ∂(y)/∂xi 
            #       
            # Es decir:
            #    dz_dxi = (y.grad) * (∂(y)/∂xi)
            # Luego:
            #    xi.grad += dz/dxi <- IMPORTANTE: se debe acumular con += en operaciones más complejas
            #
            # Por lo que sólo requiere calcular dz_dxi para obtener xi.grad.

            # Ahora para x1:
            # y = x1 ** x2            
            #@TODO Implementar dz_dx1
            dz_dx1 = 0 # Reemplazar por la expresión correcta
            x1.grad += dz_dx1

            # Ahora para x2:
            # y = x1 ** x2            
            #@TODO Implementar dz_dx2
            dz_dx2 = 0 # Reemplazar por la expresión correcta
            x2.grad += dz_dx2

        y.retropropagar = retro

        return y
  

