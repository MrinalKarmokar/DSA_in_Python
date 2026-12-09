import networkx as nx
import matplotlib.pyplot as plt

# Create a complete graph with 10 nodes
# In a complete graph, every node is connected to every other node.

# Create a directed graph for Login, Customer, Bank, and their products
G = nx.DiGraph()

# Add nodes
G.add_node("Login")
G.add_node("Customer")
G.add_node("Bank")
G.add_node("Trade Services")
G.add_node("Cash Services")
G.add_node("Loan")
G.add_node("Common Services")
G.add_node("Other Services")
G.add_node("News Management")
G.add_node("System Features")
G.add_node("Middle Office")

# Add edges
G.add_edge("Login", "Customer")
G.add_edge("Login", "Bank")
G.add_edge("Customer", "Trade Services")
G.add_edge("Customer", "Cash Services")
G.add_edge("Customer", "Loan")
G.add_edge("Customer", "Common Services")
G.add_edge("Customer", "Other Services")
G.add_edge("Bank", "News Management")
G.add_edge("Bank", "System Features")
G.add_edge("Bank", "Middle Office")


# Print some basic information about the graph
print("Number of nodes:", G.number_of_nodes())
print("Number of edges:", G.number_of_edges())

# Set up the visualization
plt.figure(figsize=(8, 6))
pos = nx.spring_layout(G)

# Draw the graph
nx.draw_networkx_nodes(G, pos, node_color='skyblue', node_size=900)
nx.draw_networkx_edges(G, pos, width=1, arrows=True, arrowstyle='-|>', arrowsize=10)
nx.draw_networkx_labels(G, pos, font_size=12, font_family='sans-serif')

# Customize and show the plot
plt.title("Login, Customer, Bank, and Products Graph")
plt.axis('off')
plt.tight_layout()
plt.show()

