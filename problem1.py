class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def inorder(node):
    result = []
    if node is not None:
        result.extend(inorder(node.left))
        result.append(node.data)
        result.extend(inorder(node.right))
    return result


def preorder(node):
    result = []
    if node is not None:
        result.append(node.data)
        result.extend(preorder(node.left))
        result.extend(preorder(node.right))
    return result


def postorder(node):
    result = []
    if node is not None:
        result.extend(postorder(node.left))
        result.extend(postorder(node.right))
        result.append(node.data)
    return result


def level_order(root):
    result = []
    if root is None:
        return result

    queue = [root]
    index = 0

    while index < len(queue):
        current = queue[index]
        index += 1
        result.append(current.data)

        if current.left is not None:
            queue.append(current.left)
        if current.right is not None:
            queue.append(current.right)

    return result


if __name__ == "__main__":
   
    root = Node(15)
    root.left = Node(10)
    root.right = Node(25)

    root.left.left = Node(4)
    root.left.right = Node(12)
    root.right.left = Node(20)
    root.right.right = Node(30)

    root.left.left.left = Node(2)
    root.left.left.right = Node(6)

    print("Inorder:", *inorder(root))
    print("Preorder:", *preorder(root))
    print("Postorder:", *postorder(root))
    print("Level-order:", *level_order(root))
