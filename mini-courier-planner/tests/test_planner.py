import unittest
from courier_planner import CourierPlanner

class TestCourierPlanner(unittest.TestCase):
    def setUp(self):
        parcels = [
            {"id":"A","name":"A","destination":"X","priority":2,"deadline":1,"weight":2,"value":30},
            {"id":"B","name":"B","destination":"Y","priority":1,"deadline":2,"weight":3,"value":40},
        ]
        graph = {"Depot":{"X":2,"Y":5},"X":{"Depot":2,"Y":1},"Y":{"Depot":5,"X":1}}
        self.planner = CourierPlanner(parcels, graph, 3, "Depot")

    def test_sorting(self):
        self.assertEqual(self.planner.sorted_parcels()[0]["id"], "A")

    def test_knapsack(self):
        chosen, weight, value = self.planner.pack_parcels()
        self.assertEqual(weight, 3)
        self.assertEqual(value, 40)

    def test_dijkstra(self):
        path, distance = self.planner.shortest_path("Depot", "Y")
        self.assertEqual(path, ["Depot", "X", "Y"])
        self.assertEqual(distance, 3)

if __name__ == "__main__":
    unittest.main()
