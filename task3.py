import networkx as nx
import heapq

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

# weights for edges
EDGE_WEIGHTS = {
    ("Ринок", "Руська"): 2,
    ("Руська", "Підвальна"): 2,
    ("Дорошенка", "Ринок"): 2,
    ("Підвальна", "Винниченка"): 2,
    ("Винниченка", "Франка"): 3,
    ("Франка", "Соборна"): 2,
    ("Коперника", "Дорошенка"): 2,
    
    ("Вокзал", "Чернівецька"): 3,
    ("Чернівецька", "Бандери"): 3,
    ("Бандери", "Коперника"): 2,
    ("Бандери", "Київська"): 2,
    ("Київська", "Котляревського"): 3,
    ("Котляревського", "Вітовського"): 3,
    ("Вітовського", "Франка"): 3,
    
    ("Аквапарк", "Сахарова"): 4,
    ("Сахарова", "Вітовського"): 3,
    
    ("Франка", "Свєнціцького"): 2,
    ("Свєнціцького", "Стуса"): 4,
    ("Стуса", "Червоної Калини"): 5,
    ("Червоної Калини", "Довженка"): 4,
    ("Довженка", "Санта-Барбара"): 5,
    ("Академія Мистецтв", "Свєнціцького"): 3,
    
    ("Підвальна", "Личаківська"): 3,
    ("Личаківська", "Пасічна"): 5,
    ("Личаківська", "Мечникова"): 2,
    ("Мечникова", "Левицького"): 3,
    ("Левицького", "Вахнянина"): 3,
    ("Вахнянина", "Погулянка"): 4,
    
    ("Підвальна", "Гонти"): 2,
    ("Гонти", "Замарстинівська"): 3,
    ("Замарстинівська", "Торф'яна"): 4,
    ("Гонти", "Осмомисла"): 3,
    ("Осмомисла", "Замарстинівська"): 2,
    ("Замарстинівська", "Гайдамацька"): 2,
    ("Гайдамацька", "Хмельницького"): 3,
    ("Хмельницького", "Промислова"): 3,
    ("Промислова", "Миколайчука"): 4,
    
    ("Чернівецька", "Городоцька"): 4,
    ("Городоцька", "Осмомисла"): 3,
    ("Городоцька", "Шевченка"): 3,
    ("Шевченка", "Татарбунарська"): 4,
    
    ("Коновальця", "Чупринки"): 4,
    ("Чупринки", "Коперника"): 3,
}


def create_weighted_graph():
    """
    Creates a weighted graph of Lviv tram network.

    Returns:
        nx.Graph: Weighted graph of tram network
    """
    G = nx.Graph()
    
    # add edges from routes
    for route_num, stops in ROUTES.items():
        for i in range(len(stops) - 1):
            stop1, stop2 = stops[i], stops[i + 1]
            # get weight from dictionary or default to 3
            weight = EDGE_WEIGHTS.get((stop1, stop2)) or EDGE_WEIGHTS.get((stop2, stop1), 3)
            G.add_edge(stop1, stop2, weight=weight)
    
    return G


def dijkstra(graph, start):
    """
    Dijkstra's algorithm for finding shortest paths from start to all nodes.

    Parameters:
        graph(nx.Graph): Weighted graph
        start(str): Starting node

    Returns:
        tuple: (distances dict, previous nodes dict)
    """
    # initialize distances with infinity
    distances = {node: float('infinity') for node in graph.nodes()}
    distances[start] = 0
    
    # previous node in optimal path
    previous = {node: None for node in graph.nodes()}
    
    # priority queue: (distance, node)
    priority_queue = [(0, start)]
    
    # visited nodes
    visited = set()
    
    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        
        if current_node in visited:
            continue
        
        visited.add(current_node)
        
        for neighbor in graph.neighbors(current_node):
            weight = graph[current_node][neighbor]['weight']
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))
    
    return distances, previous


def get_path(previous, start, end):
    """
    Reconstructs path from start to end using previous nodes dict.

    Parameters:
        previous(dict): Dictionary of previous nodes
        start(str): Starting node
        end(str): Ending node

    Returns:
        list: Path from start to end
    """
    path = []
    current = end
    
    while current is not None:
        path.append(current)
        current = previous[current]
    
    path.reverse()
    
    if path[0] == start:
        return path
    return None


def find_shortest_path(graph, start, end):
    """
    Finds shortest path between two nodes using Dijkstra's algorithm.

    Parameters:
        graph(nx.Graph): Weighted graph
        start(str): Starting node
        end(str): Ending node

    Returns:
        tuple: (path, total_distance)
    """
    distances, previous = dijkstra(graph, start)
    path = get_path(previous, start, end)
    
    return path, distances[end]


def main():
    """
    Main function to demonstrate Dijkstra's algorithm.
    """
    G = create_weighted_graph()
    
    print("=" * 70)
    print("АЛГОРИТМ ДЕЙКСТРИ")
    print("Львівська трамвайна мережа (з вагами — час у хвилинах)")
    print("=" * 70)
    
    # show some edge weights
    print("\nПриклади ваг ребер (час поїздки в хвилинах):")
    print("-" * 40)
    sample_edges = [
        ("Вокзал", "Чернівецька"),
        ("Ринок", "Руська"),
        ("Довженка", "Санта-Барбара"),
        ("Личаківська", "Пасічна"),
    ]
    for edge in sample_edges:
        if G.has_edge(edge[0], edge[1]):
            weight = G[edge[0]][edge[1]]['weight']
            print(f"  {edge[0]} <-> {edge[1]}: {weight} хв")
    
    # test specific routes
    print("\n" + "=" * 70)
    print("ТЕСТОВІ МАРШРУТИ")
    print("=" * 70)
    
    test_pairs = [
        ("Вокзал", "Погулянка"),
        ("Аквапарк", "Пасічна"),
        ("Санта-Барбара", "Татарбунарська"),
        ("Коновальця", "Миколайчука"),
    ]
    
    for start, end in test_pairs:
        path, distance = find_shortest_path(G, start, end)
        print(f"\n{start} -> {end}:")
        print(f"  Найкоротший шлях: {' -> '.join(path)}")
        print(f"  Загальний час: {distance} хвилин")
        print(f"  Кількість зупинок: {len(path) - 1}")
    
    # print all shortest paths from Vokzal
    print("\n" + "=" * 70)
    print("ВСІ НАЙКОРОТШІ ШЛЯХИ ВІД ВОКЗАЛУ")
    print("=" * 70)
    
    distances, previous = dijkstra(G, "Вокзал")
    
    sorted_distances = sorted(distances.items(), key=lambda x: x[1])
    for station, distance in sorted_distances:
        if station != "Вокзал":
            path = get_path(previous, "Вокзал", station)
            print(f"\n{station}: {distance} хв")
            print(f"  Шлях: {' -> '.join(path)}")


if __name__ == "__main__":
    main()