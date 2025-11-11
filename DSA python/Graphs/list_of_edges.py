class Graph:
    def __init__(self,no_of_nodes,directed=True ):
        self.no_of_nodes= n
        self.m_directed = directed

        self.list_of_edges=[]

    def add_edge(self,u ,v,w):
        self.list_of_edges.append([u,v,w])
        if not self.m_directed:
            self.list_of_edges.append([v,u,w])

    def print_list_of_edges(self):
        num_of_edges = len(self.list_of_edges)
        for i in range(num_of_edges):
            print("edge ", i+1, ": ", self.list_of_edges[i])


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

graph.print_list_of_edges()
 
