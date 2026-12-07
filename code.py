class Node:
    def __init__(self, data):
       self.data = data
       self.left = None
       self.right = None

def insert(node, root):
    if root is None:
        return node

    if node.data == root.data:
        return root
    elif node.data < root.data:
        root.left = insert(node, root.left)
    else:
        root.right = insert(node, root.right)

    return root

def is_balanced():
    

# insert algorithm
# check size of subtrees and trees (1/2<c<1) 
# reconstruct if unbalanced
# happy happy happy (hopefully)
root = None

# Test to check if tree is working (taken from chat)
def print_tree(root, level=0):
    if root is not None:
        print_tree(root.right, level + 1)
        print("    " * level + str(root.data))
        print_tree(root.left, level + 1)


while True:
    inp = input("Insert Node:")
    if inp == "q":
        break

    node = Node(int(inp))
    root = insert(node, root)
    is_balanced()
    print_tree(root)

