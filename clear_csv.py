import pandas as pd

df = pd.read_csv("static/amazon.csv")

if "product_name" in df.columns:
    products = df["product_name"].dropna().astype(str).tolist()

    with open("products.txt", "w", encoding="utf-8") as f:
        for product in products:
            f.write(product.strip() + "\n")

    print("Archivo products.txt creado correctamente.")
else:
    print("La columna 'product_name' no existe en amazon.csv")