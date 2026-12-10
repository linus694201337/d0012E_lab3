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


def size(root):
    if root is None:
        return 0
    else:
        return 1 + size(root.left) + size(root.right)

def is_balanced(root, c):
    if root is None:
        return True

    left_size = size(root.left)
    right_size = size(root.right)
    total_size = size(root)

    res_left = left_size / total_size
    res_right = right_size / total_size

    if res_left > c:
        make_balanced(root)

    if res_right > c:
        make_balanced(root)

    return is_balanced(root.left, c) and is_balanced(root.right, c)
#Recursive return so we go through the whole tree and all nodes

def make_balanced(root, values):
    values = load_values(root)
    return True


#Recursive function to load values into a list bajs
def load_values(root, values):
    if root:
        load_values(root.left)
        values.append(root.data)
        load_values(root.right)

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
    if not is_balanced(root, 0.5):
        print("Rebalance")
    print_tree(root)

