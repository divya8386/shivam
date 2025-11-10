def LinearSearch(num,list1):
    for i in range(len(list1)):
        if list1[i]==num:
            return i
    return None

list1=[]
print("How many customer Id you want to enter:")
n=int(input( ))
print("Enter Customer Id:")
for i in range(n):
    list1.append(int(input()))

num=int(input("Enter Customer Id to be found:"))
result=LinearSearch(num,list1)
if result is None:
    print(f"Customer Id {num} is not found")
else:
    print(f"Customer Id {num} is found at position {result+1}") 

def BinarySearch(list1,key):
    first,last=0,len(list1)-1
    while first<=last:
        mid=(first+last)//2      
        if list1[mid]==key:
            return mid
        elif key>list1[mid]:
            first=mid+1
        else:
            last=mid-1
    return-1            

list1=[]
print("\nEnter Elements in ascending order(-999 to stop):")
num=int(input())
while num!=-999:
    list1.append(num)
    num=int(input())
key=int(input("Enter account Id to search:"))
pos=BinarySearch(list1,key)
if pos!=-1:
    print(f"{key} found at position {pos+1}")
else:
    print(f"{key} is not found in the list")    