import time
import random as rnd
import sys
sys.setrecursionlimit(10000)

class Node:
    def __init__(self, data):
       self.data = data
       self.left = None
       self.right = None

def insert(node, root, c):
    if root is None:
        return node

    if node.data == root.data:
        return root
    elif node.data < root.data:
        root.left = insert(node, root.left, c)
    else:
        root.right = insert(node, root.right, c)

    return is_balanced(root, c)

def bst(node, root):
    if root is None:
        return node

    if node.data == root.data:
        return root
    elif node.data < root.data:
        root.left = bst(node, root.left)
    else:
        root.right = bst(node, root.right)

    return root


def size(root):
    if root is None:
        return 0
    else:
        return 1 + size(root.left) + size(root.right)

def is_balanced(root, c):
    if root is None:
        return None

    root.left = is_balanced(root.left, c)
    root.right = is_balanced(root.right, c)

    left_size = size(root.left)
    right_size = size(root.right)
    total_size = left_size + right_size + 1

    res_left = left_size / total_size
    res_right = right_size / total_size

    if res_left > c or res_right > c:
        return make_balanced(root)
    
    return root
#Recursive return so we go through the whole tree and all nodes

def make_balanced(root):
    values = load_values(root, [])
    return build_balanced(values, 0, len(values))

def build_balanced(values, start, end):
    if start == end:
        return

    middle = (start + end) // 2
    node = Node(values[middle])
    node.left = build_balanced(values, start, middle)
    node.right = build_balanced(values, middle + 1, end)
    return node

    


#Recursive function to load values into a list
def load_values(root, values):
    if root is None:
        return values

    else:
        load_values(root.left, values)
        values.append(root.data)
        load_values(root.right, values)
        return values
    

# insert algorithm
# check size of subtrees and trees (1/2<c<1) 
# reconstruct if unbalanced
# happy happy happy (hopefully)


# Test to check if tree is working (taken from chat)
def print_tree(root, level=0):
    if root is not None:
        print_tree(root.right, level + 1)
        print("    " * level + str(root.data))
        print_tree(root.left, level + 1)


def main(values, c):
    root = None
    for _ in values:
        # inp = input("Insert Node:")
        # if inp == "q":
        #     break

        node = Node(int(_))
        root = insert(node, root, c)
    # print_tree(root)
    return root

def main_bst(values):
    root = None
    for _ in values:
        # inp = input("Insert Node:")
        # if inp == "q":
        #     break

        node = Node(int(_))
        root = bst(node, root)
    # print_tree(root)
    return root
    


def test():
    values = rnd.sample(range(1, 10001), 10000)
    
    print("Test with random values, increasing size and different c \n", "=" * 20)
    i = 100
    c = 0.9
    while i <= 10000:
        lst = values[:i]
        start = time.perf_counter()
        main(lst, c)
        end = time.perf_counter()
        print(f"Time {i}, {c}: {end-start:.6f} s")
        i += 1000

    i = 100
    c = 0.75
    while i <= 10000:
        lst = values[:i]
        start = time.perf_counter()
        main(lst, c)
        end = time.perf_counter()
        print(f"Time {i}, {c}: {end-start:.6f} s")
        i += 1000


    i = 100
    c = 0.6
    while i <= 10000:
        lst = values[:i]
        start = time.perf_counter()
        main(lst, c)            
        end = time.perf_counter()
        print(f"Time {i}, {c}: {end-start:.6f} s")
        i += 1000

    print("Test with sorted values, increasing size and different c \n", "=" * 20)
    i = 100
    c = 0.9
    while i <= 10000:
        lst = sorted(values[:i])
        start = time.perf_counter()
        main(lst, c)
        end = time.perf_counter()
        print(f"Time {i}, {c}: {end-start:.6f} s")
        i += 1000

    i = 100
    c = 0.75
    while i <= 10000:
        lst = sorted(values[:i])
        start = time.perf_counter()
        main(lst, c)
        end = time.perf_counter()
        print(f"Time {i}, {c}: {end-start:.6f} s")
        i += 1000

    i = 100
    c = 0.6
    while i <= 10000:
        lst = sorted(values[:i])
        start = time.perf_counter()
        main(lst, c)
        end = time.perf_counter()
        print(f"Time {i}, {c}: {end-start:.6f} s")
        i += 1000

    print("Test with half-sorted values, increasing size and different c \n", "=" * 20)
    i = 100
    c = 0.9
    while i <= 10000:
        lst = values[:i]
        mid = len(lst)//2
        left_lst = lst[:mid]
        right_lst = lst[mid:]
        left_lst.sort()
        lst = left_lst + right_lst
        start = time.perf_counter()
        main(lst, c)
        end = time.perf_counter()
        print(f"Time {i}, {c}: {end-start:.6f} s")
        i += 1000

    i = 100
    c = 0.75
    while i <= 10000:
        lst = values[:i]
        mid = len(lst)//2
        left_lst = lst[:mid]
        right_lst = lst[mid:]
        left_lst.sort()
        lst = left_lst + right_lst
        start = time.perf_counter()
        main(lst, c)
        end = time.perf_counter()
        print(f"Time {i}, {c}: {end-start:.6f} s")
        i += 1000

    i = 100
    c = 0.6
    while i <= 10000:
        lst = values[:i]
        mid = len(lst)//2
        left_lst = lst[:mid]
        right_lst = lst[mid:]
        left_lst.sort()
        lst = left_lst + right_lst
        start = time.perf_counter()
        main(lst, c)
        end = time.perf_counter()
        print(f"Time {i}, {c}: {end-start:.6f} s")
        i += 1000

    print("Test with reversed-sorted values, increasing size and different c \n", "=" * 20)
    i = 100
    c = 0.9
    while i <= 10000:
        lst = values[:i]
        lst.sort(reverse=True)
        start = time.perf_counter()
        main(lst, c)
        end = time.perf_counter()
        print(f"Time {i}, {c}: {end-start:.6f} s")
        i += 1000

    i = 100
    c = 0.75
    while i <= 10000:
        lst = values[:i]
        lst.sort(reverse=True)
        start = time.perf_counter()
        main(lst, c)
        end = time.perf_counter()
        print(f"Time {i}, {c}: {end-start:.6f} s")
        i += 1000

    i = 100
    c = 0.6
    while i <= 10000:
        lst = values[:i]
        lst.sort(reverse=True)
        start = time.perf_counter()
        main(lst, c)
        end = time.perf_counter()
        print(f"Time {i}, {c}: {end-start:.6f} s")
        i += 1000

def test_bst():
    values = rnd.sample(range(1, 901), 900)
    
    print("Test with random values, increasing size \n", "=" * 20)
    i = 100
    while i <= 10000:
        lst = values[:i]
        start = time.perf_counter()
        main_bst(lst)
        end = time.perf_counter()
        print(f"Time {i}: {end-start:.6f} s")
        i += 500

    print("Test with sorted values, increasing size \n", "=" * 20)
    i = 100
    while i <= 10000:
        lst = sorted(values[:i])
        start = time.perf_counter()
        main_bst(lst)
        end = time.perf_counter()
        print(f"Time {i}: {end-start:.6f} s")
        i += 500

    print("Test with half-sorted values, increasing size \n", "=" * 20)
    i = 100
    while i <= 10000:
        lst = values[:i]
        mid = len(lst)//2
        left_lst = lst[:mid]
        right_lst = lst[mid:]
        left_lst.sort()
        lst = left_lst + right_lst
        start = time.perf_counter()
        main_bst(lst)
        end = time.perf_counter()
        print(f"Time {i}: {end-start:.6f} s")
        i += 500

    print("Test with reversed-sorted values, increasing size \n", "=" * 20)
    i = 100
    while i <= 10000:
        lst = values[:i]
        lst.sort(reverse=True)
        start = time.perf_counter()
        main_bst(lst)
        end = time.perf_counter()
        print(f"Time {i}: {end-start:.6f} s")
        i += 500

i=0
while i<5:
    test_bst()
    test()
    i += 1