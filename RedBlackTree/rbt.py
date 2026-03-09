RED = True
BLACK = False


class Node:
    def __init__(self, value):
        self.value = value
        self.color = RED
        self.left = None
        self.right = None
        self.parent = None


class RedBlackTree:
    def __init__(self):
        self.NIL = Node(None)
        self.NIL.color = BLACK
        self.root = self.NIL

    def _is_red(self, node):
        return node.color == RED

    def _rotate_left(self, x):
        y = x.right
        x.right = y.left
        if y.left != self.NIL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def _rotate_right(self, x):
        y = x.left
        x.left = y.right
        if y.right != self.NIL:
            y.right.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

    def insert(self, value):
        node = Node(value)
        node.left = self.NIL
        node.right = self.NIL

        parent = None
        current = self.root

        while current != self.NIL:
            parent = current
            if node.value < current.value:
                current = current.left
            elif node.value > current.value:
                current = current.right
            else:
                return 

        node.parent = parent
        if parent is None:
            self.root = node
        elif node.value < parent.value:
            parent.left = node
        else:
            parent.right = node

        if node.parent is None:
            node.color = BLACK
            return
        if node.parent.parent is None:
            return

        self._fix_insert(node)

    def _fix_insert(self, node):
        while node.parent and self._is_red(node.parent):
            if node.parent == node.parent.parent.left:
                uncle = node.parent.parent.right
                if self._is_red(uncle):
                    node.parent.color = BLACK
                    uncle.color = BLACK
                    node.parent.parent.color = RED
                    node = node.parent.parent
                else:
                    if node == node.parent.right:
                        node = node.parent
                        self._rotate_left(node)
                    node.parent.color = BLACK
                    node.parent.parent.color = RED
                    self._rotate_right(node.parent.parent)
            else:
                uncle = node.parent.parent.left
                if self._is_red(uncle):
                    node.parent.color = BLACK
                    uncle.color = BLACK
                    node.parent.parent.color = RED
                    node = node.parent.parent
                else:
                    if node == node.parent.left:
                        node = node.parent
                        self._rotate_right(node)
                    node.parent.color = BLACK
                    node.parent.parent.color = RED
                    self._rotate_left(node.parent.parent)
            if node == self.root:
                break
        self.root.color = BLACK

    def search(self, value) -> bool:
        return self._search_node(value) != self.NIL

    def _search_node(self, value):
        current = self.root
        while current != self.NIL:
            if value == current.value:
                return current
            elif value < current.value:
                current = current.left
            else:
                current = current.right
        return self.NIL

    def minimum(self):
        if self.root == self.NIL:
            raise ValueError("Tree is empty")
        return self._min_node(self.root).value

    def maximum(self):
        if self.root == self.NIL:
            raise ValueError("Tree is empty")
        node = self.root
        while node.right != self.NIL:
            node = node.right
        return node.value

    def _min_node(self, node):
        while node.left != self.NIL:
            node = node.left
        return node

    def delete(self, value):
        node = self._search_node(value)
        if node == self.NIL:
            return  
        self._delete_node(node)

    def _transplant(self, u, v):
        if u.parent is None:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    def _delete_node(self, z):
        y = z
        y_original_color = y.color
        if z.left == self.NIL:
            x = z.right
            self._transplant(z, z.right)
        elif z.right == self.NIL:
            x = z.left
            self._transplant(z, z.left)
        else:
            y = self._min_node(z.right)
            y_original_color = y.color
            x = y.right
            if y.parent == z:
                x.parent = y
            else:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        if y_original_color == BLACK:
            self._fix_delete(x)

    def _fix_delete(self, x):
        while x != self.root and x.color == BLACK:
            if x == x.parent.left:
                w = x.parent.right
                if self._is_red(w):
                    w.color = BLACK
                    x.parent.color = RED
                    self._rotate_left(x.parent)
                    w = x.parent.right
                if w.left.color == BLACK and w.right.color == BLACK:
                    w.color = RED
                    x = x.parent
                else:
                    if w.right.color == BLACK:
                        w.left.color = BLACK
                        w.color = RED
                        self._rotate_right(w)
                        w = x.parent.right
                    w.color = x.parent.color
                    x.parent.color = BLACK
                    w.right.color = BLACK
                    self._rotate_left(x.parent)
                    x = self.root
            else:
                w = x.parent.left
                if self._is_red(w):
                    w.color = BLACK
                    x.parent.color = RED
                    self._rotate_right(x.parent)
                    w = x.parent.left
                if w.right.color == BLACK and w.left.color == BLACK:
                    w.color = RED
                    x = x.parent
                else:
                    if w.left.color == BLACK:
                        w.right.color = BLACK
                        w.color = RED
                        self._rotate_left(w)
                        w = x.parent.left
                    
                    w.color = x.parent.color
                    x.parent.color = BLACK
                    w.left.color = BLACK
                    self._rotate_right(x.parent)
                    x = self.root
        x.color = BLACK

    def print_tree(self):
        if self.root == self.NIL:
            print("(empty tree)")
            return
        self._print_recursive(self.root, prefix="", is_left=None)

    def _print_recursive(self, node, prefix, is_left):
        if node == self.NIL:
            return
        color_tag = "(R)" if self._is_red(node) else "(B)"
        if is_left is None:
            connector = ""
        elif is_left:
            connector = "├── "
        else:
            connector = "└── "

        print(prefix + connector + str(node.value) + " " + color_tag)

        if node.left != self.NIL or node.right != self.NIL:
            if is_left is None:
                child_prefix = prefix
            elif is_left:
                child_prefix = prefix + "│   "
            else:
                child_prefix = prefix + "    "
            self._print_recursive(node.left,  child_prefix, is_left=True)
            self._print_recursive(node.right, child_prefix, is_left=False)


if __name__ == "__main__":
    rbt = RedBlackTree()

    #Demo values for testing
    print("Insertign: 50, 30, 70, 20, 40, 60, 80, 10, 5, 3, 2")
    for val in [50, 30, 70, 20, 40, 60, 80, 10, 5, 3, 2]:
        rbt.insert(val)
    rbt.print_tree()
    print(f"Min: {rbt.minimum()}  |  Max: {rbt.maximum()}")

    print("\nSearch")
    for val in [40, 99]:
        found = rbt.search(val)
        print(f"  search({val}) -> {'Found' if found else 'Not found'}")

    print("\n Delete leaf (20)")
    rbt.delete(20)
    rbt.print_tree()

    print("\n Delete node with one child (30) ")
    rbt.delete(30)
    rbt.print_tree()

    print("\nDelete node with two children (50) ")
    rbt.delete(50)
    rbt.print_tree()
    print(f"Min: {rbt.minimum()}  |  Max: {rbt.maximum()}")