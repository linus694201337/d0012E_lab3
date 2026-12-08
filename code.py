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

def is_balanced(root):
    if root is None:
        return True

    left_size = size(root.left)
    right_size = size(root.right)
    total_size = size(root)

    #res_left = left_size / total_size
    #res_right = right_size / total_size

    #if 0.5 <= res_right <= 1:
    #    return False

    #if 0.5 <= res_left <= 1:
    #    return False

    #return True
    

def make_balanced():

    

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

