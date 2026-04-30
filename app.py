from flask import Flask, render_template, request, jsonify
import os
import time
import search_algorithm

app = Flask(__name__)

trie_searcher = search_algorithm.Trie()
avl_searcher = search_algorithm.AVLTree()

products_path = os.path.join(os.path.dirname(__file__), "products.txt")

if os.path.exists(products_path):
    with open(products_path, 'r', encoding='utf-8') as f:
        for line in f:
            product = line.strip()
            if product:
                trie_searcher.insert(product)
                avl_searcher.insert(product)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/product/<product_name>")
def product_detail(product_name):
    return f"<h1>Product Details: {product_name}</h1>"

@app.route("/api/search")
def search():
    query = request.args.get("q", "").strip()
    model_type = request.args.get("model_type", "trie").strip().lower()

    if not query:
        return jsonify({"results": [], "time_ms": 0})

    active_searcher = avl_searcher if model_type == "avl" else trie_searcher

    start_time = time.perf_counter()
    results = active_searcher.search(query)[:24]
    end_time = time.perf_counter()

    time_ms = (end_time - start_time) * 1000

    return jsonify({
        "results": [{"name": r} for r in results],
        "time_ms": round(time_ms, 3)
    })

if __name__ == "__main__":
    app.run(debug=True)