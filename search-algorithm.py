class TrieNode:
    def __init__(self):
        self.children = {}
        self.associated_products = set()

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, product_name):
        words = product_name.lower().split()

        for word in words:
            for i in range(len(word)):
                suffix = word[i:]
                node = self.root

                for char in suffix:
                    if char not in node.children:
                        node.children[char] = TrieNode()
                    node = node.children[char]

                    node.associated_products.add(product_name)

    def search(self, query):
        terms = query.lower().strip().split()
        if not terms:
            return []

        results_per_term = []

        for term in terms:
            node = self.root
            found = True

            for char in term:
                if char not in node.children:
                    found = False
                    break
                node = node.children[char]

            if found:
                results_per_term.append(node.associated_products)
            else:
                return []

        final_result = set.intersection(*results_per_term)

        return list(final_result)

    def load_from_txt(self, file):
        try:
            counter = 0
            with open(file, 'r', encoding='utf-8') as f:
                for line in f:
                    product = line.strip()
                    if product:
                        self.insert(product)
                        counter += 1
            print(f"{counter} products successfully loaded from '{file}'!")
        except FileNotFoundError:
            print(f"Error: File '{file}' was not found.")


if __name__ == "__main__":
    searcher = Trie()
    searcher.load_from_txt('products.txt')

    print("\n--- Super Fast Search Engine v3 (Full-Text) ---")
    while True:
        search_query = input("\nEnter fragments to search: ")

        if search_query.lower() == 'exit':
            break

        results = searcher.search(search_query)

        if results:
            print(f"Found ({len(results)}):")
            for res in results:
                print(f" -> {res}")
        else:
            print("No products found.")