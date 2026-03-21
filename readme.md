# BFS en Red Social

Aplicacion web que implementa el algoritmo de Busqueda en Amplitud (BFS)
sobre un grafo de red social. Permite cargar un archivo JSON con la
estructura del grafo y encontrar la ruta mas corta entre dos nodos.

## Requisitos

- Python 3.8 o superior
- Streamlit 1.0 o superior

## Instalacion
```bash
git clone https://github.com/victornfws/bfs-algorithm
cd bfs-algorithm
pip install -r requirements.txt
```

## Uso
```bash
streamlit run app.py
```

1. Subir un archivo `.json` con la estructura del grafo
2. Seleccionar el nodo de inicio y el nodo objetivo
3. Presionar "Buscar ruta"

Alternativa Web:
[StreamLit App](https://bfs-algorithm-4hcujux4kroyr7ltzpbft5.streamlit.app/)

## Formato del archivo JSON
```json
{
    "Tu": ["Ana", "Beto"],
    "Ana": ["Tu", "Carlos", "Diana"],
    "Beto": ["Tu", "Elena"],
    "Carlos": ["Ana"],
    "Diana": ["Ana", "Facundo"],
    "Elena": ["Beto"],
    "Facundo": ["Diana"]
}
```

## Algoritmo

BFS explora el grafo nivel por nivel usando una cola FIFO, garantizando
que la primera ruta encontrada al nodo objetivo es siempre la mas corta.