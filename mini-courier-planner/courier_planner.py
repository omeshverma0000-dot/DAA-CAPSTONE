import heapq

class CourierPlanner:
    def __init__(self, parcels, graph, capacity, depot):
        self.parcels = parcels
        self.graph = graph
        self.capacity = capacity
        self.depot = depot

    def sorted_parcels(self):
        # Higher priority first; earlier deadline breaks ties.
        return sorted(self.parcels, key=lambda p: (-p["priority"], p["deadline"]))

    def pack_parcels(self):
        """0/1 knapsack: maximize parcel value without exceeding weight capacity."""
        items = self.sorted_parcels()
        n, cap = len(items), self.capacity
        dp = [[0] * (cap + 1) for _ in range(n + 1)]

        for i in range(1, n + 1):
            weight, value = items[i - 1]["weight"], items[i - 1]["value"]
            for w in range(cap + 1):
                dp[i][w] = dp[i - 1][w]
                if weight <= w:
                    dp[i][w] = max(dp[i][w], value + dp[i - 1][w - weight])

        chosen = []
        w = cap
        for i in range(n, 0, -1):
            if dp[i][w] != dp[i - 1][w]:
                item = items[i - 1]
                chosen.append(item)
                w -= item["weight"]
        chosen.reverse()
        return chosen, sum(p["weight"] for p in chosen), dp[n][cap]

    def shortest_path(self, start, destination):
        """Dijkstra's algorithm for non-negative road distances."""
        distances = {node: float("inf") for node in self.graph}
        previous = {node: None for node in self.graph}
        distances[start] = 0
        queue = [(0, start)]

        while queue:
            current_distance, node = heapq.heappop(queue)
            if current_distance != distances[node]:
                continue
            if node == destination:
                break
            for neighbor, weight in self.graph[node].items():
                new_distance = current_distance + weight
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = node
                    heapq.heappush(queue, (new_distance, neighbor))

        if distances[destination] == float("inf"):
            return [], float("inf")
        path, node = [], destination
        while node is not None:
            path.append(node)
            node = previous[node]
        return path[::-1], distances[destination]

    def delivery_tour(self):
        """Nearest-neighbor TSP approximation using Dijkstra distances between stops."""
        stops = sorted({p["destination"] for p in self.parcels if p["destination"] != self.depot})
        current, unvisited = self.depot, set(stops)
        route, total = [self.depot], 0
        while unvisited:
            candidates = []
            for stop in unvisited:
                path, distance = self.shortest_path(current, stop)
                if path:
                    candidates.append((distance, stop, path))
            if not candidates:
                break
            distance, stop, path = min(candidates)
            total += distance
            route.extend(path[1:])
            current = stop
            unvisited.remove(stop)
        path_home, home_distance = self.shortest_path(current, self.depot)
        if path_home:
            total += home_distance
            route.extend(path_home[1:])
        return route, total
