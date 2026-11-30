from courier_planner import CourierPlanner
from data_loader import load_parcels, load_graph
from benchmark import run_benchmarks

def main():
    parcels = load_parcels("data/parcels.csv")
    graph = load_graph("data/roads.json")
    planner = CourierPlanner(parcels, graph, capacity=18, depot="Warehouse")

    print("\n========== MINI-COURIER PLANNER ==========")
    print("\n1) Parcel priority (deadline/priority sorting)")
    for p in planner.sorted_parcels():
        print(f"  {p['id']}: {p['name']:<18} priority={p['priority']} deadline={p['deadline']} weight={p['weight']}kg")

    print("\n2) Optimal packing plan (0/1 Knapsack DP)")
    chosen, total_weight, total_value = planner.pack_parcels()
    print("  Selected:", ", ".join(p["id"] for p in chosen) or "None")
    print(f"  Total weight: {total_weight}kg / {planner.capacity}kg")
    print(f"  Total delivery value: {total_value}")

    print("\n3) Shortest paths from Warehouse (Dijkstra)")
    for location in graph:
        if location != planner.depot:
            path, distance = planner.shortest_path(planner.depot, location)
            print(f"  {location}: {' -> '.join(path)} ({distance} km)")

    print("\n4) Approximate delivery tour (Nearest Neighbor TSP)")
    route, distance = planner.delivery_tour()
    print("  Route:", " -> ".join(route))
    print(f"  Approximate tour distance: {distance} km")

    print("\n5) Performance test")
    results = run_benchmarks()
    for row in results:
        print(f"  n={row['n']:>4}: sorting={row['sorting_ms']:.3f}ms, knapsack={row['knapsack_ms']:.3f}ms")
    print("\nRuntime chart saved to docs/runtime_chart.png")
    print("==========================================\n")

if __name__ == "__main__":
    main()
