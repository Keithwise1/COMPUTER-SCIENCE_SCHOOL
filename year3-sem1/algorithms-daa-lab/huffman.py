import heapq

# Huffman Tree Node
class Node:
    def __init__(self, freq, symbol, left=None, right=None):
        self.freq = freq             # frequency of symbol
        self.symbol = symbol         # character
        self.left = left             # left node
        self.right = right           # right node
        self.huff = ''               # tree direction (0/1)

    def __lt__(self, nxt):
        return self.freq < nxt.freq

# Function to print Huffman Codes
def printNodes(node, val=''):
    newVal = val + str(node.huff)

    if node.left:
        printNodes(node.left, newVal)
    if node.right:
        printNodes(node.right, newVal)

    # if node is a leaf
    if not node.left and not node.right:
        print(f"{node.symbol} -> {newVal}")

# Characters and their frequencies
chars = ['a', 'b', 'c', 'd', 'e', 'f']
freq =  [  5,   9,  12, 13, 16, 45]

# Priority queue to store the nodes
nodes = []

# Step 1: Create leaf nodes
for i in range(len(chars)):
    heapq.heappush(nodes, Node(freq[i], chars[i]))

# Step 2: Build the Huffman Tree
while len(nodes) > 1:
    left = heapq.heappop(nodes)
    right = heapq.heappop(nodes)

    # Assign binary digits
    left.huff = 0
    right.huff = 1

    # Merge two smallest nodes
    newNode = Node(left.freq + right.freq, left.symbol + right.symbol, left, right)
    heapq.heappush(nodes, newNode)

# Step 3: Print the Huffman Codes
printNodes(nodes[0])
