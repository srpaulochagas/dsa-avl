class AVLNode:
    __slots__ = ("key","value","left","right","height")
    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.height = 1

def _h(n): return n.height if n else 0
def _bf(n): return _h(n.left) - _h(n.right) if n else 0
def _upd(n): n.height = 1 + max(_h(n.left), _h(n.right)); return n

class AVL:
    """
    Complexidades: busca/insere/remove O(log n). Percursos O(n).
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
        self.root = self._insert(self.root, key, value)

    def _insert(self, n, key, value):
        if not n: return AVLNode(key, value)
        if key < n.key: n.left = self._insert(n.left, key, value)
        elif key > n.key: n.right = self._insert(n.right, key, value)
        else: n.value = value; return n
        _upd(n); return self._rebalance(n)

    def remove(self, key):
        self.root = self._remove(self.root, key)

    def _remove(self, n, key):
        if not n: return None
        if key < n.key: n.left = self._remove(n.left, key)
        elif key > n.key: n.right = self._remove(n.right, key)
        else:
            if not n.left: return n.right
            if not n.right: return n.left
            s = n.right
            while s.left: s = s.left
            n.key, n.value = s.key, s.value
            n.right = self._remove(n.right, s.key)
        _upd(n); return self._rebalance(n)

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

    # rotações
    def _rot_right(self, y):
        x = y.left; T2 = x.right
        x.right = y; y.left = T2
        _upd(y); _upd(x); return x

    def _rot_left(self, x):
        y = x.right; T2 = y.left
        y.left = x; x.right = T2
        _upd(x); _upd(y); return y

    def _rebalance(self, n):
        b = _bf(n)
        if b > 1:
            if _bf(n.left) < 0: n.left = self._rot_left(n.left)
            return self._rot_right(n)
        if b < -1:
            if _bf(n.right) > 0: n.right = self._rot_right(n.right)
            return self._rot_left(n)
        return n
