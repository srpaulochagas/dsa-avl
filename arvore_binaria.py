class BSTNode:
    __slots__ = ("key", "value", "left", "right")
    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.left = None
        self.right = None

class BST:
    """
    Operações e complexidades (n nós, h altura):
    - insert/search/remove: O(h) (≈ O(n) no pior caso)
    - percursos (inorder/preorder/postorder): O(n)
    """
    def __init__(self):
        self.root = None

    def search(self, key):
        n = self.root
        while n:
            if key == n.key: return n.value
            n = n.left if key < n.key else n.right
        return None

    def insert(self, key, value=None):
        if not self.root:
            self.root = BSTNode(key, value); return
        p, n = None, self.root
        while n:
            p = n
            if key == n.key:
                n.value = value; return
            n = n.left if key < n.key else n.right
        if key < p.key: p.left = BSTNode(key, value)
        else: p.right = BSTNode(key, value)

    def _min_node(self, n):
        while n.left: n = n.left
        return n

    def remove(self, key):
        self.root = self._remove(self.root, key)

    def _remove(self, n, key):
        if not n: return None
        if key < n.key: n.left = self._remove(n.left, key)
        elif key > n.key: n.right = self._remove(n.right, key)
        else:
            if not n.left: return n.right
            if not n.right: return n.left
            s = self._min_node(n.right)
            n.key, n.value = s.key, s.value
            n.right = self._remove(n.right, s.key)
        return n

    # Percursos
    def inorder(self):
        res, st, n = [], [], self.root
        while st or n:
            while n: st.append(n); n = n.left
            n = st.pop(); res.append((n.key, n.value)); n = n.right
        return res

    def preorder(self):
        res, st = [], []
        if self.root: st.append(self.root)
        while st:
            n = st.pop(); res.append((n.key, n.value))
            if n.right: st.append(n.right)
            if n.left: st.append(n.left)
        return res

    def postorder(self):
        res, st, last = [], [], None
        n = self.root
        while st or n:
            if n: st.append(n); n = n.left
            else:
                peek = st[-1]
                if peek.right and last is not peek.right:
                    n = peek.right
                else:
                    res.append((peek.key, peek.value)); last = st.pop()
        return res

    # ---------- DSW (Day–Stout–Warren) balance ----------
    # Transforma em "vinha" (lista) e depois comprime em árvore quase completa.
    def dsw_balance(self):
        if not self.root: return
        pseudo = BSTNode(None); pseudo.right = self.root
        # fase 1: para-vinha (rotações à direita)
        tail = pseudo; rest = tail.right
        while rest:
            if rest.left:
                rest = self._rotate_right(rest, parent=tail, link="right")
            else:
                tail = rest; rest = rest.right
        # fase 2: compressões (rotações à esquerda)
        n = 0; tmp = pseudo.right
        while tmp: n += 1; tmp = tmp.right
        m = (1 << (n.bit_length()-1)) - 1
        self._compress(pseudo, n - m)
        while m > 1:
            m //= 2
            self._compress(pseudo, m)
        self.root = pseudo.right

    def _rotate_right(self, x, parent, link):
        y = x.left
        x.left = y.right
        y.right = x
        setattr(parent, link, y)
        return y

    def _rotate_left(self, x, parent, link):
        y = x.right
        x.right = y.left
        y.left = x
        setattr(parent, link, y)
        return y

    def _compress(self, pseudo, count):
        scanner = pseudo
        for _ in range(count):
            if not scanner.right: break
            scanner.right = self._rotate_left(scanner.right, parent=scanner, link="right")
            scanner = scanner.right
