import streamlit as st
import json
from collections import deque

# Algoritmo de busqueda de amplitud (BFS)

def bfs(network, start, objective):
    visited = set([start])
    queue = deque([[start]])

    while queue:
        route = queue.popleft()
        node = route[-1]

        if node == objective:
            return route
        
        for neighbor in network.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)

                queue.append(route + [neighbor])
    return None


st.title("Busqueda BFS en Red Social")

archivo = st.file_uploader("Sube tu grafo en JSON", type="json")

if archivo:
    network = json.load(archivo)

    nodes = list(network.keys())
    start = st.selectbox("Nodo inicio", nodes)
    objective = st.selectbox("Nodo objetivo", nodes)

    if st.button("Buscar ruta"):
        route = bfs(network, start, objective)
        if route:
            st.success(f"Ruta encontrada: {' → '.join(route)}")

            st.info(f"Pasos: {len(route) - 1}")
        else:
            st.error("No se encontro ninguna ruta")