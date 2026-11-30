# System Design

## Problem
A courier has parcels with deadlines, priorities, weights, values, and delivery destinations. The vehicle has a maximum carrying capacity. The system should prioritize parcels, choose a high-value feasible subset, calculate shortest road paths, and produce an approximate tour.

## Workflow
1. Read parcels from CSV and roads from JSON.
2. Sort parcels by descending priority and ascending deadline.
3. Use 0/1 Knapsack DP to maximize total parcel value within capacity.
4. Run Dijkstra from the warehouse to each destination.
5. Use Nearest Neighbor to visit the closest remaining destination and return to the warehouse.
6. Benchmark sorting and knapsack operations at different input sizes.

## Data structures
- List of dictionaries: parcel records.
- Weighted adjacency dictionary: graph.
- Min-heap priority queue: Dijkstra.
- Two-dimensional DP table: knapsack.

## Sample assumptions
- Vehicle capacity: 18 kg.
- Warehouse is the starting and ending point.
- Larger priority number means more urgent.
- Smaller deadline number means an earlier deadline.
- Distances are non-negative kilometres.
