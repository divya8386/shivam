class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert_recursive(self.root, key)
            
    def _insert_recursive(self, current_node, key):
        if current_node is None:
            return Node(key)
        
        if key < current_node.key:
            current_node.left = self._insert_recursive(current_node.left, key)
        elif key > current_node.key:
            current_node.right = self._insert_recursive(current_node.right, key)
        
        return current_node

    def search(self, key):
        return self._search_recursive(self.root, key)

    def _search_recursive(self, current_node, key):
        if current_node is None:
            return False
        if key == current_node.key:
            return True
        elif key < current_node.key:
            return self._search_recursive(current_node.left, key)
        else:
            return self._search_recursive(current_node.right, key)

    def display_inorder(self):
        if self.root is None:
            return
        self._display_inorder_recursive(self.root)
        print()

    def _display_inorder_recursive(self, current_node):
        if current_node is not None:
            self._display_inorder_recursive(current_node.left)
            print(current_node.key, end=" ")
            self._display_inorder_recursive(current_node.right)
            
    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, root, key):
        if root is None:
            return root

        if key < root.key:
            root.left = self._delete_recursive(root.left, key)
        elif key > root.key:
            root.right = self._delete_recursive(root.right, key)
        
        else: 
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left

            temp = self._min_value_node(root.right)
            root.key = temp.key
            root.right = self._delete_recursive(root.right, temp.key)

        return root

    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

# --- Professional Input Driver ---

def run_bst_driver():
    bst = BST()
    
    print("BST Operations Driver")
    print("---------------------")
    
    while True:
        try:
            print("\nOptions: (1)Insert (2)Delete (3)Search (4)Display (5)Exit")
            choice = input("Enter choice: ")

            if choice == '1':
                key = int(input("Insert key: "))
                bst.insert(key)
            
            elif choice == '2':
                key = int(input("Delete key: "))
                if bst.search(key):
                    bst.delete(key)
                else:
                    print(f"Key {key} not found.")

            elif choice == '3':
                key = int(input("Search key: "))
                result = bst.search(key)
                print(f"Key {key} found: {result}")
            
            elif choice == '4':
                print("Inorder Display:", end=" ")
                bst.display_inorder()
                
            elif choice == '5':
                print("Exiting.")
                break
            
            else:
                print("Invalid choice.")

        except ValueError:
            print("Invalid input. Please enter an integer.")

if __name__ == "__main__":
    run_bst_driver()