from data_structures.node import Node


def tree_height(root: Node | None) -> int:
    if root is None:
        return -1

    if root.left is None and root.right is None:
        return 0
    
    altura_left = tree_height(root.left)
    altura_right = tree_height(root.right)

    return 1 + max(altura_left, altura_right)