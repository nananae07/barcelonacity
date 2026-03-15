from flask import Flask, render_template, request
from collections import deque
import time

app = Flask(__name__)

# Data Barcelona
barcelona_data = {
    "populasi": "1.6 juta penduduk",
    "bahasa": "Catalan dan Spanyol",
    "mata_uang": "Euro",
    "negara": "Spanyol",
    "benua": "Eropa",
    "stadion": "Camp Nou",
    "klub_sepakbola": "FC Barcelona",
    "makanan_khas": "Paella",
    "iklim": "Mediterania",
    "transportasi": "Metro Barcelona",
    "tempat_wisata": "Sagrada Familia",
    "bandara": "Barcelona El Prat",
    "pelabuhan": "Port of Barcelona",
    "luas_kota": "101 km2",
    "universitas": "University of Barcelona"
}

graph = {"Barcelona": list(barcelona_data.keys())}

def normalize(text):
    return text.lower().replace(" ", "_")

# BFS dengan statistik
def bfs_search(start, keyword):
    keyword = normalize(keyword)
    visited = set()
    queue = deque([start])
    order = []
    nodes_checked = 0
    start_time = time.time()

    while queue:
        node = queue.popleft()
        order.append(node)
        nodes_checked += 1
        if node != "Barcelona" and normalize(node) == keyword:
            duration = time.time() - start_time
            return barcelona_data.get(node), order, duration, nodes_checked
        if node not in visited:
            visited.add(node)
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    queue.append(neighbor)
    duration = time.time() - start_time
    return "Informasi tidak ditemukan", order, duration, nodes_checked

# DFS dengan statistik
def dfs_search(start, keyword, visited=None, order=None, nodes_checked=0, start_time=None):
    if visited is None:
        visited = set()
    if order is None:
        order = []
    if start_time is None:
        start_time = time.time()

    keyword = normalize(keyword)
    order.append(start)
    nodes_checked += 1

    if start != "Barcelona" and normalize(start) == keyword:
        duration = time.time() - start_time
        return barcelona_data.get(start), order, duration, nodes_checked

    visited.add(start)
    for node in graph.get(start, []):
        if node not in visited:
            result, order, duration, nodes_checked = dfs_search(node, keyword, visited, order, nodes_checked, start_time)
            if result != "Informasi tidak ditemukan":
                return result, order, duration, nodes_checked

    duration = time.time() - start_time
    return "Informasi tidak ditemukan", order, duration, nodes_checked

@app.route("/", methods=["GET","POST"])
def home():
    keyword = ""
    bfs_data = None
    dfs_data = None
    if request.method == "POST":
        keyword = request.form.get("keyword", "").strip()
        if keyword:
            bfs_data = bfs_search("Barcelona", keyword)
            dfs_data = dfs_search("Barcelona", keyword)
    return render_template("index.html",
                           keyword=keyword,
                           bfs_data=bfs_data,
                           dfs_data=dfs_data)

if __name__ == "__main__":
    app.run(debug=True)