class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
        self.count = 0

def preorder(node, out=None):

    if out is None: out = []
    if node:
        out.append(node.value)
        preorder(node.left, out)
        preorder(node.right, out)
    return out

def inorder(node, out=None):
 
    if out is None: out = []
    if node:
        inorder(node.left, out)
        out.append(node.value)
        inorder(node.right, out)
    return out

def postorder(node, out=None):

    if out is None: out = []
    if node:
        postorder(node.left, out)
        postorder(node.right, out)
        out.append(node.value)
    return out

def contador(node):
    if node is None:
        return 0
    return 1 + contador(node.left) + contador(node.right)

def count_node(node, out=None):
    if out is None:
        out = []

    if node:
        count_node(node.left, out)
        count_node(node.right, out)
        out.append(node.value)  
    return len(out)

root = Node(1,
            Node(2, Node(4), Node(5)),
            Node(3, Node(6), Node(7)))

print("Preorder (DLR): ", preorder(root))   
print("Inorder  (LDR): ", inorder(root))    
print("Postorder(LRD): ", postorder(root))
print("Cantidad de nodos:", contador(root))
print("Cantidad de nodos:", count_node(root))