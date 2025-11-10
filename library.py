library={"Aryan":["A1","A2","B1"],
         "Imran":["A1","B2","B3","C1"],
         "Akash":["A2","A3"],
         "Gaurav":["C2","C3"],
         "Sagar":[],
         "Raj":["C2"],
         "Aman":["C2","C3","A3","A1"]}
def avg_books(library):
    total_books= sum(len(books) for books in library.values())
    total_people= len(library)
    return  total_books/total_people  if total_people>0  else 0
print("Average no of books:",avg_books(library))

def zero_borrowers(library):
    return[person for person,book in library.items() if len(book)==0]
print("People who borrowed zero books:",zero_borrowers(library))

def maxi_mini(library):
    count={}
    for person , books in library.items():
        for book in books:
            book_lower=book.lower()
            if book_lower in count:
                count[book_lower]+=1    
            else:
                count[book_lower]=1
    if not count: 
        return(0,None,0,None)        
    max_count=1
    max_name=None
    min_count=float('inf')
     
    for book_name,num_borrowed in count.items():
            if num_borrowed>max_count:
                max_count=num_borrowed
                max_name=book_name
            if num_borrowed<min_count:
                min_count=num_borrowed
                min_name=book_name    
    return[max_name,max_count,min_name,min_count]
max_name,max_count,min_name,min_count=maxi_mini(library)
print("Book borrowed maximum is:",max_name)
print("No of times book is borrowed: ",max_count)
print("Book borrowed minimum is:",min_name,min_count)
print("No of times book is borrowed: ",min_count)