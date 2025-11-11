from queue import Queue

class Graph:
    
    def __init__(self, num_of_nodes, directed=True):
        self.m_num_of_nodes = n
        self.m_nodes = range(self.m_num_of_nodes)
		
        self.m_directed = directed
		
        
        self.m_adj_list = {node: set() for node in self.m_nodes}      
	
    
    def add_edge(self, u, v, weight):
        self.m_adj_list[u].add((v, weight))

        if not self.m_directed:
            self.m_adj_list[v].add((u, weight))
    
    # Print the graph representation
    def print_adj_list(self):
        for key in self.m_adj_list.keys():
            print("node", key, ": ", self.m_adj_list[key])
    
    def bfs(self, source, target):
        # Set of visited nodes to prevent loops
        visited = set()
        queue = Queue()

        # Add the source to the queue and visited list
        queue.put(source)
        visited.add(source)
        
        # source has not parents
        parent = dict()
        parent[source] = None

        # Perform step 3
        path_found = False
        while not queue.empty():
            current_node = queue.get()
            if current_node == target:
                path_found = True
                break

            for (next_node, weight) in self.m_adj_list[current_node]:
                if next_node not in visited:
                    queue.put(next_node)
                    parent[next_node] = current_node
                    visited.add(next_node)
                    
    
        path = []
        if path_found:
            path.append(target)
            while parent[target] is not None:
                path.append(parent[target]) 
                target = parent[target]
            path.reverse()
        return path 

    def bfs_traversal(self, source):
        visited = set()
        queue = Queue()
        queue.put(source)
        visited.add(source)

        while not queue.empty():
            current_node = queue.get()
            print(current_node, end = " ")
            for (next_node, weight) in self.m_adj_list[current_node]:
                if next_node not in visited:
                    queue.put(next_node)
                    visited.add(next_node)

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
source=int(input("Enter source"))
target=int(input("Enter target")) 


path = []
path = graph.bfs(source, target)
print(path)
graph.bfs_traversal(0)
# node 0 :  {(3, 1), (1, 1), (4, 1), (2, 1)}
# node 1 :  {(0, 1), (2, 1)}
# node 2 :  {(0, 1), (1, 1), (5, 1), (3, 1)}
# node 3 :  {(0, 1), (5, 1), (4, 1), (2, 1)}
# node 4 :  {(0, 1), (5, 1), (3, 1)}
# node 5 :  {(3, 1), (4, 1), (2, 1)}
# [0, 3, 5]
# 0 1 2 4 3