# Sistema de Navegação de Rotas e Dados Hierárquicos

**Disciplina:** Algoritmos e Complexidade
**Tema:** BST + AVL + Grafos (BFS/DFS/Dijkstra) + Balanceamento DSW
**Linguagem:** Python 3.10+

---

## 🎯 Objetivo

Simular uma plataforma simples de **gestão de cidades e rotas**:

* As **cidades** são armazenadas em uma **Árvore AVL** (acesso balanceado).
* Cada cidade possui um **grafo interno** com seus **bairros** (vértices) e **vias** (arestas, com peso = distância).
* CLI para inserir/remover/buscar cidades, percorrer a árvore e executar **BFS**, **DFS** e **Dijkstra** no grafo local.

---

## 🗂️ Estrutura

```
.
├─ arvore_binaria.py   # BST com inserção/busca/remoção/percursos + balanceamento DSW
├─ arvore_avl.py       # AVL com rotações simples/duplas e rebalanceamento automático
├─ grafo.py            # Grafo (lista de adjacência) com BFS/DFS/Dijkstra
├─ main.py             # CLI: gerencia cidades (AVL) e grafos locais (bairros/rotas)
└─ README.md
```

---

## ▶️ Como executar

Requisitos: **Python 3.10+** (sem dependências externas)

```bash
python3 main.py
```

---

## 🧭 Fluxo rápido (exemplo)

1. **Cadastrar cidade** (AVL)
2. **Gerir grafo** da cidade: criar bairros, arestas e rodar buscas/caminhos.

Exemplo de sessão (entrada do usuário após os prompts do menu):

```
1           # Cadastrar cidade
ID: 1
Nome: Santa Cruz

5           # Gerir grafo da cidade
ID da cidade: 1
a           # Adicionar bairro
Centro
a           # Adicionar bairro
Santo Antônio
b           # Adicionar via (aresta)
Origem: Centro
Destino: Santo Antônio
Peso (distância): 2.5
Duas vias? (s/n) s
c           # BFS
Origem: Centro
e           # Dijkstra
Origem: Centro
Destino: Santo Antônio
x           # Voltar ao menu principal
0           # Sair
```

A CLI imprime, após cada operação, a **complexidade teórica** da estrutura/algoritmo utilizado.

---

## 🧩 Módulos

### `arvore_binaria.py` (BST + DSW)

* **BST**: `insert`, `search`, `remove`, `inorder`, `preorder`, `postorder`.
* **DSW (Day–Stout–Warren)**: `dsw_balance()` para balancear a BST transformando-a em uma árvore quase completa (via “vinha” + compressões).
* Complexidade:

  * `insert/search/remove`: `O(h)` (≈ `O(n)` no pior caso)
  * percursos: `O(n)`

### `arvore_avl.py` (AVL)

* Extensão balanceada da BST:

  * Fator de balanceamento, **rotações** simples/duplas, **rebalanceamento automático**.
* Operações: `insert`, `search`, `remove`, percursos iterativos.
* **Complexidade:** `O(log n)` para inserção/remoção/busca; percursos `O(n)`.

### `grafo.py` (Grafos)

* **Lista de adjacência**
* Algoritmos:

  * **BFS** (Busca em Largura) — `O(V + E)`
  * **DFS** (Busca em Profundidade) — `O(V + E)`
  * **Dijkstra** (menor caminho com pesos não-negativos; heap) — `O(E log V)`
* Funções:

  * `add_vertex`, `add_edge(u, v, w=1, undirected=True)`
  * `bfs(s)`, `dfs(s)`
  * `dijkstra(s, t=None)` → retorna `dist, prev`
  * `shortest_path(s, t)` → retorna `(distância, caminho)`

### `main.py` (CLI)

* **AVL de Cidades** (`id`, `nome`, `graph`)
* Menus:

  * Cadastrar/Remover/Buscar cidade
  * Percursos **in/pre/post** da AVL
  * Submenu de **Grafo**: adicionar bairros/arestas, **BFS/DFS**, **Dijkstra**
* Mostra a **complexidade** teórica após cada operação.

---

## 📊 Tabela de Complexidades (resumo)

| Operação                        | Estrutura/Algoritmo | Complexidade |
| ------------------------------- | ------------------- | ------------ |
| Inserção (pior caso)            | Árvore Binária      | `O(n)`       |
| Inserção                        | AVL                 | `O(log n)`   |
| Busca                           | AVL                 | `O(log n)`   |
| Remoção                         | AVL                 | `O(log n)`   |
| Percursos (in/pre/post)         | BST/AVL             | `O(n)`       |
| Busca em Largura (BFS)          | Grafo               | `O(V + E)`   |
| Busca em Profundidade (DFS)     | Grafo               | `O(V + E)`   |
| Caminho mínimo (Dijkstra, heap) | Grafo ponderado     | `O(E log V)` |

---

## 📚 Referências

* Cormen, Leiserson, Rivest, Stein – **Algoritmos: Teoria e Prática**
* Szwarcfiter & Markezon – **Estruturas de Dados e Seus Algoritmos**
* Ziviane – **Projeto de Algoritmos**

---

## 📦 Licença

Uso acadêmico/educacional.
