# Define a class to represent a node in a distributed system
class Node:
    def __init__(self, id):
        self.id = id  # Unique identifier for the node
        self.request_queue = []

    # Simulate a request to enter the critical section
    def request_cs(self, timestamp):
        print(f"Node {self.id} requests CS at time {timestamp}")
        return (timestamp, self.id)

    # Simulate receiving a reply from another node
    def receive_reply(self, from_id):
        print(f"Node {self.id} received REPLY from {from_id}")


# --- Simulation starts here ---

# Create two nodes
node1 = Node(1)
node2 = Node(2)

# Define timestamps: node2 requests first
timestamp_node1 = 5
timestamp_node2 = 4

# Nodes request to enter the critical section
req1 = node1.request_cs(timestamp_node1)
req2 = node2.request_cs(timestamp_node2)

# Compare requests based on timestamp first, then node ID
if req1 < req2:
    node2.receive_reply(node1.id)
else:
    node1.receive_reply(node2.id)
