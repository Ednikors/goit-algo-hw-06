import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# colors for each tram route
ROUTE_COLORS = {
    1: '#E41A1C',
    2: "#722B02",   
    3: "#46EE40", 
    4: "#33A4F0",  
    5: "#E1F149", 
    6: "#D633FF",     
    7: "#4F32F3",  
    8: "#ADADAD",   
    9: "#06A52D",   
    10: "#D19900",  
}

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

# coordinates for each stop (x, y)
COORDINATES = {
    "Ринок": (5, 5.5),
    "Руська": (6, 6),
    "Підвальна": (7, 6.5),
    "Дорошенка": (4, 5),
    "Винниченка": (7, 5.5),
    "Франка": (7, 4.5),
    "Соборна": (6, 5),
    
    "Вокзал": (0, 7),
    "Чернівецька": (1, 6),
    "Бандери": (2, 5),
    "Коперника": (3, 5),
    "Київська": (3, 4.25),
    "Котляревського": (4.5, 3.5),
    "Вітовського": (6, 3.5),
    
    "Аквапарк": (6, 1.5),
    "Сахарова": (6, 2.5),

    "Свєнціцького": (8, 2),
    "Стуса": (9, 1),
    "Червоної Калини": (10, 0),
    "Довженка": (11, -1),
    "Санта-Барбара": (12, -2),
    "Академія Мистецтв": (8, 1),
    
    "Личаківська": (8, 7.5),
    "Пасічна": (9.5, 7.5),
    "Мечникова": (8, 6.5),
    "Левицького": (9, 6.5),
    "Вахнянина": (10, 6.5),
    "Погулянка": (11, 6.5),
    
    "Гонти": (6, 7.5),
    "Замарстинівська": (5, 8.5),
    "Торф'яна": (5, 9.5),
    "Осмомисла": (3.5, 8),
    "Городоцька": (2, 7.5),
    "Гайдамацька": (5.5, 9),
    "Хмельницького": (6, 9.5),
    "Промислова": (6.5, 10),
    "Миколайчука": (7, 10.5),
    
    "Татарбунарська": (1.5, 9.5),
    "Шевченка": (1.5, 8.5),
    
    "Коновальця": (1, 3),
    "Чупринки": (2, 4),
}


def create_lviv_tram_graph():
    """
    Creates a graph of Lviv tram network with route information.

    Returns:
        nx.Graph: Graph of tram network
    """
    G = nx.Graph()
    
    # add nodes with route information
    stop_routes = {}
    for route_num, stops in ROUTES.items():
        for stop in stops:
            if stop not in stop_routes:
                stop_routes[stop] = set()
            stop_routes[stop].add(route_num)
    
    for stop, routes in stop_routes.items():
        G.add_node(stop, routes=routes)
    
    # add edges from routes
    for route_num, stops in ROUTES.items():
        for i in range(len(stops) - 1):
            G.add_edge(stops[i], stops[i + 1])
    
    return G, stop_routes


def draw_multicolor_node(ax, x, y, routes, size=300):
    """
    Draws a node with multiple colors (pie chart style) for multiple routes.

    Parameters:
        ax: Matplotlib axis
        x, y: Node coordinates
        routes: Set of route numbers passing through this stop
        size: Node size
    """
    routes = sorted(routes)
    n_routes = len(routes)
    radius = np.sqrt(size) / 100
    
    if n_routes == 1:
        circle = plt.Circle((x, y), radius, color=ROUTE_COLORS[routes[0]], 
                            ec='black', linewidth=1.5, zorder=3)
        ax.add_patch(circle)
    else:
        # draw pie segments
        angles = np.linspace(0, 2 * np.pi, n_routes + 1)
        for i, route in enumerate(routes):
            theta1 = np.degrees(angles[i])
            theta2 = np.degrees(angles[i + 1])
            wedge = mpatches.Wedge((x, y), radius, theta1, theta2, 
                                   facecolor=ROUTE_COLORS[route],
                                   ec='black', linewidth=0.5, zorder=3)
            ax.add_patch(wedge)
        # add border
        circle = plt.Circle((x, y), radius, fill=False, 
                           ec='black', linewidth=1.5, zorder=4)
        ax.add_patch(circle)


def analyze_graph(G):
    """
    Analyzes basic characteristics of the graph.

    Parameters:
        G(nx.Graph): Graph to analyze
    """
    print("=" * 60)
    print("АНАЛІЗ ГРАФА ЛЬВІВСЬКОЇ ТРАМВАЙНОЇ МЕРЕЖІ")
    print("=" * 60)
    
    print(f"\nКількість вершин (зупинок): {G.number_of_nodes()}")
    print(f"Кількість ребер (з'єднань): {G.number_of_edges()}")
    
    degrees = dict(G.degree())
    avg_degree = sum(degrees.values()) / len(degrees)
    print(f"\nСередній ступінь вершини: {avg_degree:.2f}")
    
    sorted_degrees = sorted(degrees.items(), key=lambda x: x[1], reverse=True)
    print("\nТоп-10 вузлових зупинок (за кількістю з'єднань):")
    for station, degree in sorted_degrees[:10]:
        print(f"  {station}: {degree} з'єднань")
    
    print(f"\nГраф зв'язний: {nx.is_connected(G)}")
    
    if nx.is_connected(G):
        print(f"Діаметр графа: {nx.diameter(G)}")
        print(f"Середня довжина шляху: {nx.average_shortest_path_length(G):.2f}")
    
    clustering = nx.average_clustering(G)
    print(f"Середній коефіцієнт кластеризації: {clustering:.4f}")
    
    print("\n" + "=" * 60)


def visualize_graph(G, stop_routes):
    """
    Visualizes the tram network graph with route colors.

    Parameters:
        G(nx.Graph): Graph to visualize
        stop_routes(dict): Dictionary mapping stops to their routes
    """
    fig, ax = plt.subplots(figsize=(18, 14))
    
    # draw edges
    for edge in G.edges():
        x1, y1 = COORDINATES[edge[0]]
        x2, y2 = COORDINATES[edge[1]]
        ax.plot([x1, x2], [y1, y2], 'gray', linewidth=2, alpha=0.6, zorder=1)
    
    # draw nodes with multicolor
    for stop, routes in stop_routes.items():
        x, y = COORDINATES[stop]
        size = 300 + len(routes) * 100
        draw_multicolor_node(ax, x, y, routes, size)
    
    # add labels
    for stop in G.nodes():
        x, y = COORDINATES[stop]
        ax.annotate(stop, (x, y), textcoords="offset points", 
                   xytext=(0, 12), ha='center', fontsize=8,
                   fontweight='bold', zorder=5)
    
    # create legend
    legend_patches = [mpatches.Patch(color=color, label=f'Трамвай №{route}') 
                     for route, color in ROUTE_COLORS.items()]
    ax.legend(handles=legend_patches, loc='upper left', fontsize=9,
             title='Маршрути', title_fontsize=10)
    
    ax.set_xlim(-2, 14)
    ax.set_ylim(-4, 11)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title("Граф Львівської Трамвайної Мережі", fontsize=18, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig('lviv_tram_graph.png', dpi=150, bbox_inches='tight', facecolor='white')
    print("Граф збережено у файл 'lviv_tram_graph.png'")


def main():
    """
    Main function to create, analyze and visualize the graph.
    """
    G, stop_routes = create_lviv_tram_graph()
    analyze_graph(G)
    visualize_graph(G, stop_routes)
    return G, stop_routes


if __name__ == "__main__":
    main()