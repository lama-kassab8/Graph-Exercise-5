#  Cycle Detection in a Directed Graph (Python)

This Python program checks whether a **directed graph** contains a **cycle** using a depth-first search (DFS) approach.

##  How It Works

The algorithm uses two sets:

- **`visited`**: Stores all vertices that have been fully explored.
- **`repeated`**: Keeps track of the current DFS path to detect cycles.

If during DFS we encounter a node that's already in `repeated`, a cycle exists.

---

##  Classes Overview

### Edge
Represents a directed connection between vertices.

### Vertex
Represents a node in the graph, identified by a label and holding a list of outgoing edges.

### Graph
Holds a list of vertices and contains the has_cycle method for cycle detection.
