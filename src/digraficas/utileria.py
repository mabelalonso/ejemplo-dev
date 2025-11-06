from graphviz import Digraph

def rastrear(raiz):
    # Construye una lista (que luego convertiremos a tupla) de todos los nodos y aristas
    nodos, aristas = [], []

    def construir(nodo):
        if nodo not in nodos:  # evitamos repetir nodos
            nodos.append(nodo)
            for padre in nodo.x_entradas:          # entradas son los nodos padres
                aristas.append((padre, nodo))      # guardamos la arista de padre → nodo
                construir(padre)

    construir(raiz)
    return tuple(nodos), tuple(aristas)

def digrafica(raiz):
    # Crear un grafo de Graphviz en formato SVG, de izquierda a derecha
    try:
        grafo = Digraph(format='svg', graph_attr={'rankdir': 'LR'})
    except Exception:
        print("Advertencia: Asegúrate de tener Graphviz instalado y configurado correctamente.")
        return None


    nodos, aristas = rastrear(raiz)

    for nodo in nodos:
        id_unico = str(id(nodo))  # identificador único
        grafo.node(
            name=id_unico,
            label="{ %s | valor %.4f | gradiente %.4f }" % (nodo.etiqueta, nodo.valor, nodo.grad),
            shape='record'
        )

        if nodo.operacion:
            grafo.node(name=id_unico + nodo.operacion, label=nodo.operacion)
            grafo.edge(id_unico + nodo.operacion, id_unico)

    for padre, hijo in aristas:
        grafo.edge(str(id(padre)), str(id(hijo)) + hijo.operacion)

    return grafo

