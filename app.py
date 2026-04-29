from flask import Flask, render_template, request, jsonify
import importlib, os

app = Flask(__name__)

Trie = importlib.import_module("search-algorithm").Trie

searcher = Trie()
products_path = os.path.join(os.path.dirname(__file__), "products.txt")

if os.path.exists(products_path):
    searcher.load_from_txt(products_path)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/product/<product_name>")
def product_detail(product_name):
    return f"<h1>Product Details: {product_name}</h1>"

@app.route("/api/search")
def search():
    query = request.args.get("q", "").strip()
    if not query:
        return jsonify([])

    results = searcher.search(query)[:24]
    return jsonify([{"name": r} for r in results])

if __name__ == "__main__":
    app.run(debug=True)