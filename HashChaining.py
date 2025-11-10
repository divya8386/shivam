class Hashtable:
    def __init__(self,size=10):
        self.size=size
        self.table=[[] for i in range(size)]
    def hash_function(self,key):
        return key%self.size
    def insert(self,key):
        index=self.hash_function(key)
        if key not in self.table[index]:
            self.table[index].append(key)
            print(f"{key} inserted at {index}")
        else:
            print(f"{key} is already present at {index}")    
    def search(self,key):
        index=self.hash_function(key)
        if key in self.table[index]:
            print(f"{key} found at index {index}")
            return True
        else:
            print(f"{key} not found in table")
            return False          
    def delete(self,key):
        index=self.hash_function(key)
        if key in self.table[index]:
            self.table[index].remove(key)
            print(f"Deleted {key} from an index {index}")
        else:
            print(f"{key} is not present in tha table")
    def display(self):
        print("Current Hash Table:")
        for i,bucket in enumerate(self.table):
            print(f"Index{i}:{bucket}")

if __name__=="__main__":
    ht= Hashtable()
    keys=[12,23,34,45,56,67,78,89,]
    for k in keys:
        ht.insert(k)
    ht.display()
    ht.search(23)
    ht.search(56)                    
    ht.delete(12)
    ht.delete(78)
    ht.display()                    