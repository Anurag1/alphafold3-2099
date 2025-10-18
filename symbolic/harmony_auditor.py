import networkx as nx
import numpy as np

class HarmonyAuditor:
    def __init__(self):
        self.graph = nx.Graph()
        self.metrics = {}

    def add_metric(self, name, value):
        self.metrics[name] = float(value)
        self.graph.add_node(name, score=value)

    def add_relation(self, a, b):
        self.graph.add_edge(a, b)

    def compute_index(self):
        if not self.metrics:
            return 1.0
        vals = list(self.metrics.values())
        base = np.mean(vals)
        edge_mean = np.mean([(self.metrics[a] + self.metrics[b]) / 2
                            for a, b in self.graph.edges()]) if self.graph.edges else base
        return round((base + edge_mean) / 2, 3)
