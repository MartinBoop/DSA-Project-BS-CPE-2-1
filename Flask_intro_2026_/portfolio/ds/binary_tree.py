from collections import deque


def _key(value):
    
    try:
        return (0, float(value))
    except (TypeError, ValueError):
        return (1, str(value))


class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        """Insert value. Returns False if it is already in the tree."""
        node = TreeNode(value)
        if self.root is None:
            self.root = node
            return True
        cur = self.root
        while True:
            if _key(value) == _key(cur.value):
                return False
            side = 'left' if _key(value) < _key(cur.value) else 'right'
            nxt = getattr(cur, side)
            if nxt is None:
                setattr(cur, side, node)
                return True
            cur = nxt

    def search(self, value):
        cur = self.root
        while cur:
            if _key(value) == _key(cur.value):
                return True
            cur = cur.left if _key(value) < _key(cur.value) else cur.right
        return False

    def delete(self, value):
        found = self.search(value)
        if found:
            self.root = self._delete(self.root, value)
        return found

    def _delete(self, node, value):
        if node is None:
            return None
        if _key(value) < _key(node.value):
            node.left = self._delete(node.left, value)
        elif _key(value) > _key(node.value):
            node.right = self._delete(node.right, value)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            succ = node.right
            while succ.left:
                succ = succ.left
            node.value = succ.value
            node.right = self._delete(node.right, succ.value)
        return node

    def inorder(self):
        out = []
        def walk(n):
            if n:
                walk(n.left); out.append(n.value); walk(n.right)
        walk(self.root)
        return out

    def preorder(self):
        out = []
        def walk(n):
            if n:
                out.append(n.value); walk(n.left); walk(n.right)
        walk(self.root)
        return out

    def postorder(self):
        out = []
        def walk(n):
            if n:
                walk(n.left); walk(n.right); out.append(n.value)
        walk(self.root)
        return out

    def level_order(self):
        out, q = [], deque([self.root] if self.root else [])
        while q:
            n = q.popleft()
            out.append(n.value)
            if n.left:
                q.append(n.left)
            if n.right:
                q.append(n.right)
        return out

    def height(self):
        def h(n):
            return 0 if n is None else 1 + max(h(n.left), h(n.right))
        return h(self.root)

    def to_dict(self, node="root"):
        """Nested dict for templates: {'value', 'left', 'right'}."""
        if node == "root":
            node = self.root
        if node is None:
            return None
        return {'value': node.value,
                'left': self.to_dict(node.left),
                'right': self.to_dict(node.right)}
