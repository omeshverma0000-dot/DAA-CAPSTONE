# Mini-Courier Planner

A Python prototype for planning parcel priority, selecting parcels for a limited-capacity delivery trip, finding shortest paths, and estimating a complete delivery tour.

## Algorithms used

| Component | Algorithm | Purpose | Complexity |
|---|---|---|---|
| Parcel priority | Python comparison sorting (Timsort) | Higher priority first, then earliest deadline | O(n log n) |
| Packing | 0/1 Knapsack using Dynamic Programming | Maximize parcel value within weight capacity | O(nW) time, O(nW) space |
| Individual route | Dijkstra | Shortest path between two locations | O((V+E) log V) with heap |
| Full tour | Nearest Neighbor TSP approximation | Select the next closest unvisited destination | Approximation; repeated Dijkstra calls |
| Runtime comparison | Insertion sort + Knapsack DP | Observe runtime as input size increases | Insertion O(n²), DP O(nW) |

## Requirements

- Python 3.9+
- matplotlib (only for runtime chart)

Install:
```bash
python -m pip install -r requirements.txt
```

## Run the application

From this folder:
```bash
python main.py
```

The program prints sorted parcels, the selected packing plan, shortest paths, the approximate tour, and runtime measurements. It creates `docs/runtime_chart.png`.

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Project structure
```text
mini-courier-planner/
├── main.py
├── courier_planner.py
├── data_loader.py
├── benchmark.py
├── data/
│   ├── parcels.csv
│   └── roads.json
├── docs/
│   ├── DESIGN.md
│   └── runtime_chart.png
├── tests/
│   └── test_planner.py
└── requirements.txt
```

## Input data format

`parcels.csv` contains parcel ID, name, destination, priority (larger means more urgent), deadline (smaller means sooner), weight in kg, and delivery value.

`roads.json` is a weighted adjacency list. Each road distance is in kilometres. Road weights must be non-negative for Dijkstra's algorithm.

## Design decisions and limitations

1. The sample road network is a small undirected graph represented by listing both directions.
2. The packing stage treats each parcel as either selected or not selected (0/1 choice).
3. The route stage visits every distinct parcel destination, regardless of whether the parcel was selected by the packing stage. This keeps route planning independently demonstrable; a production system should route only selected parcels.
4. Nearest Neighbor is a heuristic, not an exact TSP solver. It is fast and easy to understand but does not guarantee the globally shortest tour.
5. The benchmark uses generated inputs and local runtime measurements. Results vary by computer and should be interpreted as illustrative rather than universal.

## Viva preparation

- **Why sorting?** To process urgent/high-priority parcels first.
- **Why dynamic programming?** Parcel selection has overlapping subproblems and optimal substructure.
- **Why Dijkstra?** Road distances are non-negative and we need shortest paths.
- **Why nearest neighbor?** Exact TSP is computationally expensive; the heuristic builds a practical approximate tour.
- **Why test multiple sizes?** To observe how runtime changes as input grows.
