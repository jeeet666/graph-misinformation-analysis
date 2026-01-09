import pandas as pd
import networkx as nx

# Load data
data = pd.read_csv("data.csv")

# Build graph
G = nx.DiGraph()
for _, row in data.iterrows():
    G.add_edge(row["source_user"], row["target_user"])

# Graph metrics
degree = nx.degree_centrality(G)
betweenness = nx.betweenness_centrality(G)

print("User influence scores:\n")
for user in G.nodes():
    print(f"{user} -> Degree: {degree[user]:.2f}, Betweenness: {betweenness[user]:.2f}")

