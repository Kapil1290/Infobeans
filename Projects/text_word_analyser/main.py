from bms import BMS
import json
from student import Student
from studentclass import Student1


# Book adding by the Admin Panel ---------

class Collection:
    students = []


while 1:
    print("="*30)
    print("Enter 1 for Admin Access : ")
    print("Enter 2 for Student : ")
    print("enter 3 for exit : ")
    ch = int(input("Enter choice : "))
    if ch==3:
        break
    elif ch==1:
        print("-"*34)
        print("You are a Admin....")
        while 1:
            # print("what do you want \n")
            print("enter 1-add, 2-delete, 3-update, 5-getBooks 4-exit")
            
            ch = int(input("enter choice : "))
            b = BMS()
            if ch==4:
                break
            elif ch==1:
                print("---------Adding Book---------")
                
                
                name = input("Enter books name : ")
                author = input("Author name : ")
                id = int(input("Enter id : "))
                copies = int(input("enter copies : "))
                avail = int(input("enter avail : "))

                b.add_book(name,author,id,copies,avail)

                print("book added.....")
            elif ch==2:
                id = int(input("Enter ID of the Book : "))
                BMS.delete_book(id)
            elif ch==3:
                print("----Update stock of the books-----")
                id = int(input("Enter book id : "))
                availablity = int(input("Enter availablity or stock came : "))
                
                b.book_update(id,availablity)
            elif ch == 5:
                data = b.get_data()
                print(f"Book Record Available : {len(data)}")
                for book in data:
                    print(book)
                    print("="*30)


    elif ch==2:
        while 1:
            s = Student()
            print("1-Register, 2-get, 3-return 4-exit")
            ch = int(input("Enter number : "))
            if ch==4:
                break
            elif ch==1:
                print("-------Register--------")
                name = input("Enter name : ")
                roll = int(input("Enter roll no. : "))
                course = input("Enter course : ")
                
                s.add_student(name,roll,course)
                print(f"{name}! Now.. you are registered..")
            elif ch==2:
                roll = int(input("Enter roll no : "))
                # try:
                #     for std in Collection.__students:
                #         print("hello inside looop")
                #         if roll == std.__roll:
                #             id = int(input("Enter ID of book : "))
                #             std.get_book(id)
                #             break
                #     else:
                #         print("Not registered yet...")   
                # except OSError as e:
                #     print("error is here")
                # print(Collection.students)
                # with open('C:/Users/Lenovo/OneDrive/Documents/Infobeans/Projects/text_word_analyser/student.json','r') as f:
                #     data = json.load(f)
                
                if s.check_student(roll):
                    id = int(input("Enter ID of book : "))
                    s.get_book(id)
                else:
                    print("Not registered yet....")
                
                # for std in Collection.students:
                #     if roll == std.get_roll():
                #         id = int(input("Enter ID of book : "))
                #         std.get_book(id)
                #         break
                # else:
                #     print("Not registered yet...")
            
            elif ch==3:
                roll = int(input("Enter roll no : "))
                if s.check_student(roll):
                    id = int(input("Enter ID of book : "))
                    s.return_book(id)
                else:
                    print("Not registered yet....")
              


          
    else:
        print("invalid input ---------")