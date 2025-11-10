# --- 1. Graph Input ---

v = int(input("Enter the number of vertices (locations) in the graph: "))
print("\n----------------------------------------------------\n")

# Initialize the graph (Adjacency Matrix)
# Location 0 ('A') is the starting Pizza Shop
graph = [[0 for _ in range(v)] for _ in range(v)]

for i in range(v):
    for j in range(v):
        if i == j:
            graph[i][j] = 0
            continue
        
        # Taking input for time/weight
        weight = int(input(f"Enter the time (weight) from {chr(i + 65)} to {chr(j + 65)}: "))
        graph[i][j] = weight

print("\n----------------------------------------------------\n")

# --- 2. Nearest Neighbor Algorithm (TSP Heuristic) ---

# Define a large number to substitute for sys.maxsize
# 2^63 - 1 (the max value for a 64-bit integer) is a safe substitute
MAX_TIME = 9223372036854775807 

def nearest_neighbor_tsp(graph, v, start_node=0):
    """
    Finds a minimum time delivery route using the Nearest Neighbor Heuristic.
    
    Args:
        graph (list[list[int]]): The adjacency matrix of travel times.
        v (int): The number of vertices.
        start_node (int): The starting location (Pizza Shop, assumed 0).
        
    Returns:
        tuple: (list of route nodes, total time of the route)
    """
    
    # 1. Initialization
    current_node = start_node
    
    # List to track the route (starts and ends at the shop)
    route = [current_node] 
    
    # Set to track unvisited customers 
    unvisited = set(range(v)) 
    unvisited.remove(start_node)
    
    total_time = 0
    
    # 2. Find the Route
    while unvisited:
        # Replaced sys.maxsize with the MAX_TIME constant
        min_time = MAX_TIME 
        nearest_neighbor = -1
        
        # Iterate through all unvisited nodes to find the minimum time path
        for next_node in unvisited:
            time_to_next = graph[current_node][next_node]
            
            if time_to_next < min_time:
                min_time = time_to_next
                nearest_neighbor = next_node
                
        # Move to the Nearest Neighbor
        if nearest_neighbor != -1:
            total_time += min_time
            current_node = nearest_neighbor
            route.append(current_node)
            unvisited.remove(current_node)
        else:
            # Should only break if the graph is disconnected
            break

    # 3. Return to the Starting Pizza Shop
    # Calculate the time from the last customer back to the shop (node 0)
    time_back_to_shop = graph[current_node][start_node]
    total_time += time_back_to_shop
    route.append(start_node)
    
    return route, total_time

# --- 3. Execution and Output ---

route, min_time = nearest_neighbor_tsp(graph, v, start_node=0)

# Convert node indices (0, 1, 2...) to labels ('A', 'B', 'C'...) for readability
route_labels = [chr(node + 65) for node in route]
route_str = " -> ".join(route_labels)

print("\n====================================================\n")
print("✅ **SOLUTION: Minimum Time Delivery Route (Nearest Neighbor)**")
print(f"**Starting Shop:** {route_labels[0]}")
print(f"**Delivery Route:** {route_str}")
print(f"**Minimum Total Delivery Time:** {min_time} units of time")
print("\n====================================================\n")