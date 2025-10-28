from arvore_avl import AVL
from grafo import Graph

class City:
    def __init__(self, cid, name):
        self.id = cid
        self.name = name
        self.graph = Graph()
    def __repr__(self):
        return f"City(id={self.id}, name='{self.name}')"

def show_complexity(msg):
    print(msg)

def menu():
    print("\n=== Sistema de Cidades e Rotas ===")
    print("1) Cadastrar cidade (AVL)")
    print("2) Remover cidade (AVL)")
    print("3) Buscar cidade por ID (AVL)")
    print("4) Percursos da AVL (in/pre/post)")
    print("5) Gerir grafo de uma cidade")
    print("0) Sair")

def sub_menu_graph():
    print("\n--- Grafo da Cidade ---")
    print("a) Adicionar bairro (vértice)")
    print("b) Adicionar via (aresta) [peso]")
    print("c) BFS")
    print("d) DFS")
    print("e) Dijkstra (caminho mínimo)")
    print("x) Voltar")

def main():
    avl = AVL()
    while True:
        menu()
        op = input("> ").strip()
        if op == "1":
            cid = int(input("ID: "))
            name = input("Nome: ").strip()
            c = City(cid, name)
            avl.insert(cid, c)
            show_complexity("Inserção AVL: O(log n)")
        elif op == "2":
            cid = int(input("ID a remover: "))
            avl.remove(cid)
            show_complexity("Remoção AVL: O(log n)")
        elif op == "3":
            cid = int(input("ID a buscar: "))
            c = avl.search(cid)
            print("Resultado:", c)
            show_complexity("Busca AVL: O(log n)")
        elif op == "4":
            print("In-ordem :", [v for _,v in avl.inorder()])
            print("Pré-ordem:", [v for _,v in avl.preorder()])
            print("Pós-ordem:", [v for _,v in avl.postorder()])
            show_complexity("Percursos: O(n)")
        elif op == "5":
            cid = int(input("ID da cidade: "))
            c = avl.search(cid)
            if not c:
                print("Cidade não encontrada."); continue
            while True:
                sub_menu_graph()
                s = input("> ").strip().lower()
                if s == "a":
                    v = input("Bairro: ").strip()
                    c.graph.add_vertex(v)
                    print("OK. (O(1) amortizado)")
                elif s == "b":
                    u = input("Origem: ").strip()
                    v = input("Destino: ").strip()
                    w = float(input("Peso (distância): "))
                    und = input("Duas vias? (s/n) ").strip().lower() != "n"
                    c.graph.add_edge(u, v, w, undirected=und)
                    print("OK. (O(1) por inserção)")
                elif s == "c":
                    s0 = input("Origem: ").strip()
                    print("BFS:", c.graph.bfs(s0))
                    show_complexity("BFS: O(V + E)")
                elif s == "d":
                    s0 = input("Origem: ").strip()
                    print("DFS:", c.graph.dfs(s0))
                    show_complexity("DFS: O(V + E)")
                elif s == "e":
                    s0 = input("Origem: ").strip()
                    t0 = input("Destino: ").strip()
                    dist, path = c.graph.shortest_path(s0, t0)
                    print("Distância:", dist, "| Caminho:", path)
                    show_complexity("Dijkstra: O(E log V)")
                elif s == "x":
                    break
                else:
                    print("Opção inválida.")
        elif op == "0":
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
