from collections import deque

def bfs_laberinto(laberinto, inicio, objetivo):
    visitados = set([inicio])
    queue = deque([[inicio]])

    while queue:
        camino = queue.popleft()
        nodo = camino[-1]

        if nodo == objetivo:
            return camino

        for vecino in laberinto.get(nodo, []):
            if vecino not in visitados:
                visitados.add(vecino)
                queue.append(camino + [vecino])
    return None

laberinto = {
    (0,0): [(0,1), (1,0)],
    (0,1): [(0,0), (1,1)],
    (0,2): [(1,2), (0,3)],
    (0,3): [(0,2), (0,4)],
    (0,4): [(0,3)],
    (0,5): [(1,5)],
    (1,0): [(0,0)],
    (1,1): [(0,1), (1,2)],
    (1,2): [(1,1), (1,3), (0,2)],
    (1,3): [(1,2), (1,4), (2,3)],
    (1,4): [(1,3)],
    (1,5): [(0,5), (2,5)],
    (2,0): [(3,0)],
    (2,1): [(2,2), (3,1)],
    (2,2): [(2,1), (2,3), (3,2)],
    (2,3): [(1,3), (2,2)],
    (2,4): [(2,5), (3,4)],
    (2,5): [(1,5), (3,5)],
    (3,0): [(2,0), (3,1)],
    (3,1): [(3,0), (2,1)],
    (3,2): [(2,2), (3,3), (4,2)],
    (3,3): [(3,2)],
    (3,4): [(2,4), (4,4)],
    (3,5): [(2,5), (4,5)],
    (4,0): [(4,1)],
    (4,1): [(4,0), (4,2)],
    (4,2): [(4,1), (4,3)],
    (4,3): [(4,2), (4,4)],
    (4,4): [(3,4), (4,3)],
    (4,5): [(3,5)],
}

print(bfs_laberinto(laberinto, (4,0), (4,5)))
