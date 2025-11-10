# Student Node Class
class Student:
    """Represents a single student node in the linked list."""
    def __init__(self, roll, name, marks):
        # Data fields
        self.roll = roll
        self.name = name
        self.marks = marks
        # Pointer to the next node
        self.next = None


# Singly Linked List Management Class
class StudentList:
    """Manages the linked list of student records and core operations."""
    def __init__(self):
        self.head = None

    def search_internal(self, roll):
        """Internal search function, returns the student object or None."""
        cur = self.head
        while cur:
            if cur.roll == roll:
                return cur
            cur = cur.next
        return None

    def add(self, roll, name, marks):
        """Adds a new student node to the end of the list, ensuring unique roll numbers."""
        new_student = Student(roll, name, marks)
        
        # Check for duplicate roll number
        if self.search_internal(roll):
            print(f"Error: Student with Roll No. {roll} already exists.")
            return

        if not self.head:
            self.head = new_student
        else:
            temp = self.head
            # Traverse to the last node
            while temp.next:
                temp = temp.next
            temp.next = new_student
        print(f"Record Added: Roll: {roll}, Name: {name}")

    def delete(self, roll):
        """Deletes a student node by roll number."""
        cur = self.head
        prev = None

        # Find the node to delete
        while cur and cur.roll != roll:
            prev = cur
            cur = cur.next

        if not cur:
            print(f"Error: Student with Roll No. {roll} not found.")
            return

        if not prev:
            # Case 1: Node to delete is the head
            self.head = cur.next
        else:
            # Case 2: Node is in the middle or end
            prev.next = cur.next
            
        print(f"Record Deleted for Roll No: {roll}")

    def update(self, roll, name=None, marks=None):
        """Updates the name and/or marks of a student by roll number."""
        cur = self.head
        while cur:
            if cur.roll == roll:
                updated = False
                
                # Update Name if provided and not empty
                if name is not None and name.strip():
                    cur.name = name.strip()
                    updated = True
                    
                # Update Marks if provided and valid
                if marks is not None:
                    try:
                        cur.marks = float(marks)
                        updated = True
                    except ValueError:
                        print("Warning: Invalid marks input provided; marks update skipped.")

                if updated:
                    print(f"Record Updated for Roll No: {roll}.")
                else:
                    print(f"Note: No valid changes were provided for Roll No: {roll}.")
                return
            cur = cur.next
            
        print(f"Error: Student with Roll No. {roll} not found for update.")

    def search(self, roll):
        """Searches and displays a student record by roll number."""
        student = self.search_internal(roll)
        if student:
            print(f"Record Found: Roll: {student.roll}, Name: {student.name}, Marks: {student.marks}")
        else:
            print(f"Record Not Found: Student with Roll No. {roll} not found.")

    def sort(self, key="roll", desc=False):
        """
        Sorts the linked list by Roll No. or Marks.
        This method converts the linked list to an array of nodes, sorts the array, 
        and then re-links the nodes to maintain the linked list structure.
        """
        if key not in ['roll', 'marks']:
            print("Error: Invalid sort key. Accepted keys are 'roll' or 'marks'.")
            return

        nodes = []
        cur = self.head
        while cur:
            nodes.append(cur)
            cur = cur.next

        if not nodes:
            print("No records available to sort.")
            return

        # Sort the list of nodes
        nodes.sort(key=lambda x: getattr(x, key), reverse=desc)

        # Re-link the sorted nodes to form the new list structure
        for i in range(len(nodes) - 1):
            nodes[i].next = nodes[i + 1]

        self.head = nodes[0]
        nodes[-1].next = None # Terminate the list
        
        order = 'Descending' if desc else 'Ascending'
        print(f"List Sorted by {key.upper()} in {order} order.")
        self.show()

    def show(self):
        """Displays all student records in a structured format."""
        cur = self.head
        if not cur:
            print("System Status: No records currently present in the list.")
            return

        print("\n--- Student Records Directory ---")
        print(f"| {'Roll No':<8} | {'Name':<25} | {'Marks':<6} |")
        print("|" + "-"*10 + "|" + "-"*27 + "|" + "-"*8 + "|")
        
        while cur:
            print(f"| {cur.roll:<8} | {cur.name:<25} | {cur.marks:<6.2f} |")
            cur = cur.next
        print("-------------------------------------------------")


# ======= Main Execution and Menu =======
if __name__ == "__main__":
    student_records = StudentList()
    
    # Initialize with sample data
    student_records.add(101, "Aarav Sharma", 85.5)
    student_records.add(102, "Priya Singh", 92.0)
    student_records.add(103, "Rahul Verma", 78.3)
    
    print("\n--- Student Record Management System Initialized ---")

    while True:
        print("\n**System Menu**")
        print("1. Add Record  | 2. Delete Record  | 3. Update Record  | 4. Search Record")
        print("5. Sort Records | 6. Show All Records | 7. Exit")
        
        choice = input("Enter your choice (1-7): ")

        try:
            if choice == '1':
                print("\n--- Operation: Add Record ---")
                roll = int(input("Enter Roll No (integer): "))
                name = input("Enter Name: ")
                marks = float(input("Enter Marks (numeric): "))
                student_records.add(roll, name, marks)

            elif choice == '2':
                print("\n--- Operation: Delete Record ---")
                roll = int(input("Enter Roll No for deletion: "))
                student_records.delete(roll)

            elif choice == '3':
                print("\n--- Operation: Update Record ---")
                roll = int(input("Enter Roll No to update: "))
                name_input = input("Enter New Name (leave blank to skip): ")
                marks_input = input("Enter New Marks (leave blank to skip): ")
                
                # Pass None if the input is empty or just whitespace
                name = name_input if name_input.strip() else None
                marks = marks_input if marks_input.strip() else None
                
                student_records.update(roll, name, marks)

            elif choice == '4':
                print("\n--- Operation: Search Record ---")
                roll = int(input("Enter Roll No to search: "))
                student_records.search(roll)

            elif choice == '5':
                print("\n--- Operation: Sort Records ---")
                key = input("Sort by key (roll/marks): ").lower()
                order = input("Sort order (asc/desc): ").lower()
                
                descending = order == 'desc'
                student_records.sort(key, descending)

            elif choice == '6':
                student_records.show()

            elif choice == '7':
                print("System Terminated. Thank you for using the Student Record Management System.")
                break

            else:
                print("Invalid choice. Please enter a number between 1 and 7.")

        except ValueError:
            print("\nInput Error: Roll No must be an integer and Marks must be a numeric value.")
        except Exception as e:
            print(f"\nSystem Error: An unexpected error occurred: {e}")