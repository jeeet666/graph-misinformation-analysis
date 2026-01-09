import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

# Load the CSV data
data = pd.read_csv("data.csv")

# Create a directed graph
G = nx.DiGraph()

# Add edges to the graph
for _, row in data.iterrows():
    G.add_edge(row["source_user"], row["target_user"])

# Draw the graph
plt.figure(figsize=(8, 6))
nx.draw(G, with_labels=True, node_color="lightblue", node_size=1500)
plt.title("Misinformation Propagation Graph")
plt.show()


