class Edge:
    def __init__(self, target):
        self.target= target

class Vertex:
    def __init__(self, label):
        self.label= label
        self.edges= []

class Graph:
    def __init__(self):
        self.vertices=[]
    
    def has_cycle(self):
        visited=set() # create a list that holds all unique vertices in it after they get visited
        repeated= set() # create a list that hold all unique vertices to keep track of the current vertex we're at

        def dfs(vertex):
            if vertex in repeated: # if the current vertex is already in the repeated list, this means a cycle has been detected
                return True
            if vertex in visited:  # if the current vertex is already in the visited list, do not do anything
                return False
            # else:
            visited.add(vertex) # if the current vertex is not in the visited set, add it to it
            repeated.add(vertex) # if the current vertex is not in the repeated set, add it to it

            for neighbor in vertex.edges: # loop through the list of edges
                if dfs(neighbor.target): # recusively call the dfs method again to check if there's an edge that leads to the target
                    return True

            repeated.remove(vertex)  # remove the current vertex from which we started exploring the graph
            return False

        for vertex in self.vertices: # for every vertex in vertices list
            if vertex not in visited: # if the vertex is not in visited
                if dfs(vertex): # call this method to explore the path of the next vertex
                    return True
        return False
    

# Create vertices
v1 = Vertex("A")
v2 = Vertex("B")
v3 = Vertex("C")

# Connect edges
v1.edges.append(Edge(v2))
v2.edges.append(Edge(v3))
v3.edges.append(Edge(v1))  # This creates a cycle

# Build the graph
graph = Graph()
graph.vertices.extend([v1, v2, v3])

# Check for cycle
print(graph.has_cycle())  # Output: True

