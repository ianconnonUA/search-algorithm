import sys

sys.setrecursionlimit(10000)

# TRIE IMPLEMENTATION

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


# AVL TREE IMPLEMENTATION
class AVLTreeNode:
    def __init__(self, key, product_name):
        self.key = key
        self.associated_products = {product_name}
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    def __init__(self):
        self.root = None

    def insert(self, product_name):
        words = product_name.lower().split()
        for word in words:
            self.root = self._insert(self.root, word, product_name)

    def _insert(self, node, key, product_name):
        if not node:
            return AVLTreeNode(key, product_name)
        elif key < node.key:
            node.left = self._insert(node.left, key, product_name)
        elif key > node.key:
            node.right = self._insert(node.right, key, product_name)
        else:
            node.associated_products.add(product_name)
            return node

        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        balance = self._get_balance(node)

        if balance > 1 and key < node.left.key:
            return self._right_rotate(node)
        if balance < -1 and key > node.right.key:
            return self._left_rotate(node)
        if balance > 1 and key > node.left.key:
            node.left = self._left_rotate(node.left)
            return self._right_rotate(node)
        if balance < -1 and key < node.right.key:
            node.right = self._right_rotate(node.right)
            return self._left_rotate(node)
        return node

    def _left_rotate(self, z):
        y = z.right
        T2 = y.left
        y.left = z
        z.right = T2
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        return y

    def _right_rotate(self, z):
        y = z.left
        T3 = y.right
        y.right = z
        z.left = T3
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        return y

    def _get_height(self, node):
        if not node:
            return 0
        return node.height

    def _get_balance(self, node):
        if not node:
            return 0
        return self._get_height(node.left) - self._get_height(node.right)

    def search(self, query):
        terms = query.lower().strip().split()
        if not terms:
            return []
        results_per_term = []
        for term in terms:
            term_results = set()
            self._search_fragment_recursive(self.root, term, term_results)
            if not term_results:
                return []
            results_per_term.append(term_results)
        return list(set.intersection(*results_per_term))

    def _search_fragment_recursive(self, node, term, results):
        if not node:
            return
        self._search_fragment_recursive(node.left, term, results)
        # if term in node.key: # Esta línea es para búsqueda de fragmentos en cualquier parte de la palabra
        if node.key.startswith(term):
            results.update(node.associated_products)
        self._search_fragment_recursive(node.right, term, results)


# MAIN INTERACTIVE INTERFACE
if __name__ == "__main__":
    trie_model = Trie()
    avl_model = AVLTree()

    file_name = 'products.txt'
    try:
        counter = 0
        with open(file_name, 'r', encoding='utf-8') as f:
            for line in f:
                product = line.strip()
                if product:
                    trie_model.insert(product)
                    avl_model.insert(product)
                    counter += 1
        print(f"{counter} products successfully loaded from '{file_name}' into both models!")
    except FileNotFoundError:
        print(f"Error: File '{file_name}' was not found.")
        sys.exit()

    while True:
        print("\n--- Model Selection ---")
        print("1. Suffix Trie")
        print("2. AVL Tree")
        print("3. Exit")
        choice = input("Select model (1/2/3): ").strip()

        if choice == '3':
            break
        elif choice not in ['1', '2']:
            print("Invalid choice.")
            continue

        model_name = "Trie" if choice == '1' else "AVL"
        active_model = trie_model if choice == '1' else avl_model

        while True:
            search_query = input(f"\n[{model_name}] Enter fragments to search (or 'back' to select model): ").strip()

            if search_query.lower() == 'back':
                break

            results = active_model.search(search_query)

            if results:
                print(f"Found ({len(results)}):")
                for res in results:
                    print(f" -> {res}")
            else:
                print("No products found.")