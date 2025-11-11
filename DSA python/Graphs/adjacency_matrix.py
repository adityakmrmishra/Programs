class Graph:
    def __init__(self,no_of_nodes,directed=True ):
        self.no_of_nodes= n
        self.m_directed = directed

        self.adj_matrix = [[0 for column in range(n)] 
                            for row in range(n)]

    def add_edge(self,u ,v,w):
        self.adj_matrix[u][v]=weight
        if not self.m_directed:
           self.adj_matrix[v][u]=weight

    
    def print_adj_matrix(self):
        print(self.adj_matrix)


n=int(input("Enter number of vertices: ")) 
d=bool(input("graph is directed"))
graph=Graph(n) 

e=int(input("Enter number of edges: "))  
for i in range(e):
    print("enter vertice:",i)
    u=int(input())
    print("enter vertice:",i+1)
    v=int(input())
    weight=int(input("enter weight b/w edges:"))
    graph.add_edge(u,v,weight)

graph.print_adj_matrix()
 
