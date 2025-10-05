class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right



def preorder(node, out=None):
    
    if out is None:
        out = []
    if node:
        out.append(node.value)
        preorder(node.left, out)
        preorder(node.right, out)
    return out

def inorder(node, out=None):
    
    if out is None:
        out = []
    if node:
        inorder(node.left, out)
        out.append(node.value)
        inorder(node.right, out)
    return out

def postorder(node, out=None):
    
    if out is None:
        out = []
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


# -----------------------------------------------------
# 1️⃣ Árbol 1
# -----------------------------------------------------
root1 = Node("A",
             Node("B",
                  Node("C", Node("D"), Node("E")),
                  Node("F")),
             Node("G",
                  Node("H"),
                  Node("I", None, Node("J")))
             )

print("=======================================")
print("         ÁRBOL 1 - RECORRIDOS          ")
print("=======================================\n")
print("Preorden (DLR): ", preorder(root1))
print("Inorden  (LDR): ", inorder(root1))
print("Postorden(LRD): ", postorder(root1))
print("Cantidad total de nodos:", contador(root1))
print("\n")


# -----------------------------------------------------
# 2️⃣ Árbol 2
# -----------------------------------------------------
root2 = Node("M",
             Node("N",
                  Node("P"),
                  Node("Q")),
             Node("O",
                  Node("R"))
             )

print("=======================================")
print("         ÁRBOL 2 - RECORRIDOS          ")
print("=======================================\n")
print("Preorden (DLR): ", preorder(root2))
print("Inorden  (LDR): ", inorder(root2))
print("Postorden(LRD): ", postorder(root2))
print("Cantidad total de nodos:", contador(root2))
print("\n")


# -----------------------------------------------------
# 3️⃣ Árbol 3
# -----------------------------------------------------
root3 = Node("X",
             Node("Y", None, Node("A")),
             Node("Z", Node("B"), Node("C"))
             )

print("=======================================")
print("         ÁRBOL 3 - RECORRIDOS          ")
print("=======================================\n")
print("Preorden (DLR): ", preorder(root3))
print("Inorden  (LDR): ", inorder(root3))
print("Postorden(LRD): ", postorder(root3))
print("Cantidad total de nodos:", contador(root3))
print("\n")


# -----------------------------------------------------
# 4️⃣ Árbol 4
# -----------------------------------------------------
root4 = Node("T",
             Node("U", Node("W")),
             Node("V",
                  Node("X", Node("Z")),
                  Node("Y"))
             )

print("=======================================")
print("         ÁRBOL 4 - RECORRIDOS          ")
print("=======================================\n")
print("Preorden (DLR): ", preorder(root4))
print("Inorden  (LDR): ", inorder(root4))
print("Postorden(LRD): ", postorder(root4))
print("Cantidad total de nodos:", contador(root4))
print("\n")
