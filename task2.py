import networkx as nx
from collections import deque

# define routes with their stops
ROUTES = {
    1: ["Вокзал", "Чернівецька", "Бандери", "Коперника", "Дорошенка", "Ринок", 
        "Руська", "Підвальна", "Винниченка", "Франка", "Вітовського", 
        "Котляревського", "Київська", "Бандери", "Чернівецька", "Вокзал"],
    
    2: ["Коновальця", "Чупринки", "Коперника", "Дорошенка", "Ринок", 
        "Руська", "Підвальна", "Личаківська", "Пасічна"],
    
    3: ["Аквапарк", "Сахарова", "Вітовського", "Франка", "Соборна"],
    
    4: ["Академія Мистецтв", "Свєнціцького", "Франка", "Винниченка", 
        "Підвальна", "Гонти", "Замарстинівська", "Торф'яна"],
    
    5: ["Торф'яна", "Замарстинівська", "Гонти", "Підвальна", "Винниченка", 
        "Франка", "Вітовського", "Сахарова", "Аквапарк"],
    
    6: ["Вокзал", "Чернівецька", "Городоцька", "Осмомисла", "Замарстинівська", 
        "Гайдамацька", "Хмельницького", "Промислова", "Миколайчука"],
    
    7: ["Татарбунарська", "Шевченка", "Городоцька", "Осмомисла", "Гонти", 
        "Підвальна", "Личаківська", "Мечникова", "Левицького", "Вахнянина", "Погулянка"],
    
    8: ["Соборна", "Франка", "Свєнціцького", "Стуса", "Червоної Калини", 
        "Довженка", "Санта-Барбара"],
    
    9: ["Вокзал", "Чернівецька", "Бандери", "Київська", "Котляревського", 
        "Вітовського", "Франка", "Винниченка", "Підвальна", "Руська", 
        "Ринок", "Дорошенка", "Коперника", "Бандери", "Чернівецька", "Вокзал"],
    
    10: ["Вокзал", "Чернівецька", "Бандери", "Коперника", "Дорошенка", 
         "Ринок", "Руська", "Підвальна", "Личаківська", "Пасічна"],
}


def create_lviv_tram_graph():
    """
    Creates a graph of Lviv tram network.

    Returns:
        nx.Graph: Graph of tram network
    """
    G = nx.Graph()
    
    for route_num, stops in ROUTES.items():
        for i in range(len(stops) - 1):
            G.add_edge(stops[i], stops[i + 1])
    
    return G


def dfs_path(graph, start, goal):
    """
    Finds path using Depth-First Search algorithm.

    Parameters:
        graph(nx.Graph): Graph to search in
        start(str): Starting node
        goal(str): Target node

    Returns:
        list: Path from start to goal, or None if not found
    """
    stack = [(start, [start])]
    visited = set()
    
    while stack:
        vertex, path = stack.pop()
        
        if vertex == goal:
            return path
        
        if vertex not in visited:
            visited.add(vertex)
            
            for neighbor in graph.neighbors(vertex):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    
    return None


def bfs_path(graph, start, goal):
    """
    Finds path using Breadth-First Search algorithm.

    Parameters:
        graph(nx.Graph): Graph to search in
        start(str): Starting node
        goal(str): Target node

    Returns:
        list: Path from start to goal, or None if not found
    """
    queue = deque([(start, [start])])
    visited = set([start])
    
    while queue:
        vertex, path = queue.popleft()
        
        if vertex == goal:
            return path
        
        for neighbor in graph.neighbors(vertex):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    
    return None


def compare_algorithms(graph, start, goal):
    """
    Compares DFS and BFS algorithms for finding path.

    Parameters:
        graph(nx.Graph): Graph to search in
        start(str): Starting node
        goal(str): Target node
    """
    print(f"\nШлях від '{start}' до '{goal}':")
    print("-" * 50)
    
    # DFS
    dfs_result = dfs_path(graph, start, goal)
    print(f"\nDFS (пошук у глибину):")
    if dfs_result:
        print(f"  Шлях: {' → '.join(dfs_result)}")
        print(f"  Довжина: {len(dfs_result) - 1} ребер")
    else:
        print("  Шлях не знайдено")
    
    # BFS
    bfs_result = bfs_path(graph, start, goal)
    print(f"\nBFS (пошук у ширину):")
    if bfs_result:
        print(f"  Шлях: {' → '.join(bfs_result)}")
        print(f"  Довжина: {len(bfs_result) - 1} ребер")
    else:
        print("  Шлях не знайдено")
    
    return dfs_result, bfs_result


def main():
    """
    Main function to demonstrate DFS and BFS algorithms.
    """
    G = create_lviv_tram_graph()
    
    print("=" * 60)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ DFS ТА BFS")
    print("Львівська трамвайна мережа")
    print("=" * 60)
    
    # test cases
    test_pairs = [
        ("Вокзал", "Погулянка"),
        ("Аквапарк", "Пасічна"),
        ("Санта-Барбара", "Татарбунарська"),
        ("Коновальця", "Миколайчука"),
    ]
    
    for start, goal in test_pairs:
        compare_algorithms(G, start, goal)
    
    print("\n" + "=" * 60)
 


if __name__ == "__main__":
    main()