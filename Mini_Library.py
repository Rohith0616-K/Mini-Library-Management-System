import csv
print("=======MINI LIBRARY========")
choice=int(input("choose why you come to here 1.taking book 2.adding a new book 3.delete a book 4.update a book"))
if choice==1:
    bname=input("please enter book name you want")
    with open("Library1.csv","r") as file:
        reader=csv.DictReader(file)
        found=False
        for row in reader:
            if row['Book_Name'].lower()==bname.lower():
                found=True
                print(f"take the {row['Book_Name']} book")
        if not found:
            print(f"There is no book available named with  {bname} ")
elif choice==2:
     bid=int(input("enter boook id"))
     name=input("Enter book name")
     status=input("Enter the status of the book(available/unavailable)")
     with open("Library1.csv","r") as file:
         reader=csv.reader(file)
         exist=False
         next(reader)
         for row in reader:
             if int(row[0])==bid:
                 print("The book already exists")
                 exist=True
                 break
         if not exist:
             with open("Library1.csv","a",newline="") as file:
                 write=csv.writer(file)
                 write.writerow([bid,name,status])
                 print("The book added successfully")
elif choice==3:
    delbook=input("Enter book name to delete")
    found=False
    with open("Library1.csv","r") as file:
        read=csv.DictReader(file)
        book=[]
        for row in read:
            if row['Book_Name'].lower()==delbook.lower():
                found=True
            else:    
                book.append(row)
        if found:
            with open("Library1.csv","w",newline="") as file:
                    fieldnames=['Book_ID','Book_Name','status']
                    write=csv.DictWriter(file,fieldnames=fieldnames)
                    write.writeheader()
                    for i in range(len(book)):
                        write.writerow(book[i])
                    print("Book successfully deleted")
        else:
            print("Book not found")
elif choice==4:
    bid=int(input("Enter book id to update"))
    status=input("Enter status of the book(available/unavailable").lower()
    with open("Library1.csv","r")as file:
        read=csv.DictReader(file)
        books=[]
        found=False
        for row in read:
            if int(row['Book_ID'])==bid:
                found=True
                row['status']=status
                books.append(row)
            else:
                books.append(row)
        if found:        
            with open("Library1.csv","w",newline="") as file:
                fieldnames=['Book_ID','Book_Name','status']
                write=csv.DictWriter(file,fieldnames=fieldnames)
                write.writeheader()
                for i in range(len(books)):
                    write.writerow(books[i])
                print("Book status successfully updated")
        else:
           print("The book not found")
else:
    print("Please enter the choice btw 1 to 4 only")
                
                
            
            
            
                 
                     
                
         
             
    
               
    
            
    
    