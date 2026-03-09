class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert_recursive(node.left, value)
        elif value > node.value:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert_recursive(node.right, value)


    def search(self, value) -> bool:
        return self._search_recursive(self.root, value)

    def _search_recursive(self, node, value) -> bool:
        if node is None:
            return False
        if value == node.value:
            return True
        if value < node.value:
            return self._search_recursive(node.left, value)
        return self._search_recursive(node.right, value)

    def delete(self, value):
        self.root = self._delete_recursive(self.root, value)

    def _delete_recursive(self, node, value):
        if node is None:
            return None       

        if value < node.value:
            node.left = self._delete_recursive(node.left, value)
        elif value > node.value:
            node.right = self._delete_recursive(node.right, value)
        else:
            if node.left is None and node.right is None:
                return None

            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            successor = self._find_min_node(node.right)
            node.value = successor.value
            node.right = self._delete_recursive(node.right, successor.value)

        return node

    def minimum(self):
        if self.root is None:
            raise ValueError("Tree is empty")
        return self._find_min_node(self.root).value

    def maximum(self):
        if self.root is None:
            raise ValueError("Tree is empty")
        node = self.root
        while node.right is not None:
            node = node.right
        return node.value

    def _find_min_node(self, node):
        while node.left is not None:
            node = node.left
        return node

    def inorder(self) -> list:
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)

    def __repr__(self):
        return f"BST(inorder={self.inorder()})"

    def print_tree(self):
        if self.root is None:
            print("(empty tree)")
            return
        self._print_recursive(self.root, prefix="", is_left=None)

    def _print_recursive(self, node, prefix, is_left):
        if node is None:
            return
        if is_left is None:
            connector = ""
        elif is_left:
            connector = "├── "
        else:
            connector = "└── "

        print(prefix + connector + str(node.value))

        if node.left is not None or node.right is not None:
            if is_left is None:
                child_prefix = prefix
            elif is_left:
                child_prefix = prefix + "│   "
            else:
                child_prefix = prefix + "    "

            self._print_recursive(node.left,  child_prefix, is_left=True)
            self._print_recursive(node.right, child_prefix, is_left=False)


if __name__ == "__main__":
    bst = BinarySearchTree()

    #Valori de inceput pentru test
    print("Adding: 50, 30, 70, 20, 40, 60, 80, 10, 15, 5, 45")
    for val in [50, 30, 70, 20, 40, 60, 80, 10, 15, 5, 45]:
        bst.insert(val)
    bst.print_tree()
    print(f"Min: {bst.minimum()}  |  Max: {bst.maximum()}")

    print("\nSearching for values:")
    for val in [40, 99]:
        found = bst.search(val)
        print(f"  search({val}) -> {'Found ' if found else 'Not found '}")

    print("\nDelete leaf (20)")
    bst.delete(20)
    bst.print_tree()

    print("\nDelete node with one child (30) ")
    bst.delete(30)
    bst.print_tree()

    print("\n Delete node with two children (50, root) ")
    bst.delete(50)
    bst.print_tree()
    print(f"Min: {bst.minimum()}  |  Max: {bst.maximum()}")