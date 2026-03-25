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

network = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

route = bfs(network, 'A', 'F')
print(f"Ruta encontrada: {route}")