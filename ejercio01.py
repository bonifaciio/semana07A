# Árbol binario y recorridos básicos (DLR, LDR, LRD)

class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def preorder(node, out=None):
    """DLR: visita -> izquierda -> derecha"""
    if out is None: out = []
    if node:
        out.append(node.value)
        preorder(node.left, out)
        preorder(node.right, out)
    return out

def inorder(node, out=None):
    """LDR: izquierda -> visita -> derecha"""
    if out is None: out = []
    if node:
        inorder(node.left, out)
        out.append(node.value)
        inorder(node.right, out)
    return out

def postorder(node, out=None):
    """LRD: izquierda -> derecha -> visita"""
    if out is None: out = []
    if node:
        postorder(node.left, out)
        postorder(node.right, out)
        out.append(node.value)
    return out

def count_node(node, out=None):
    """Cuenta los nodos del árbol"""
    if out is None:
        out = []
    if node:
        count_node(node.left, out)
        count_node(node.right, out)
        out.append(node.value)  
    return len(out)

# Árbol de ejemplo
root = Node(1,
            Node(2, Node(4), Node(5)),
            Node(3, Node(6), Node(7)))

# Ejemplo del árbol:
#        1
#      /   \
#     2     3
#    / \   / \
#   4  5  6   7

print("Preorder:", preorder(root))
print("Inorder:", inorder(root))
print("Postorder:", postorder(root))
print("Cantidad de nodos:", count_node(root))
