def selection_sort(A):
    n=len(A)
    for i in range(n):
        min_index=i
        
        for j in range(i+1,n):   
            if A[j]<A[min_index]:
                min_index=j
        A[i],A[min_index]=A[min_index],A[i]
    return A    
def bubble_sort(A):
    n=len(A)
    for i in range(n-1):
        for j in range(n-i-1):
            if A[j]>A[j+1]:
                A[j],A[j+1]=A[j+1],A[j]
    return A   
emp_salary = [float(input("Enter salary:"))for i in range(int(input("Enter no of employees:")))] 
while True:
    print("\n1.Selection sort")  
    print("2.Bubble sort")
    print("3.Exit")
    c=int(input("Enter an input:"))
    if c==1:
        sorted=selection_sort(emp_salary.copy())
        print("Sorted list:",sorted) 
        print("Top 5 highest salaries:",sorted[-5:][::-1])                 
    elif c==2:
        sorted=bubble_sort(emp_salary.copy())
        print("Sorted list:",sorted)
        print("Top 5 highest salaries:",sorted[-5:][::-1])
    elif c==3:
        print("Exiting")   
    else:
        print("Invalid choice") 
        break   