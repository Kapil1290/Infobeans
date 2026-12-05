from bms import BMS
import json
from student import Student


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
            print("enter 1-add, 2-delete, 4-exit")
            
            ch = int(input("enter choice : "))
            if ch==4:
                break
            elif ch==1:
                print("---------Adding Book---------")
                b = BMS()
                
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


    elif ch==2:
        while 1:
            print("1-Register, 2-get, 3-return 4-exit")
            ch = int(input("Enter number : "))
            if ch==4:
                break
            elif ch==1:
                print("-------Register--------")
                name = input("Enter name : ")
                roll = int(input("Enter roll no. : "))
                course = input("Enter course : ")
                std = Student(name,roll,course)
                Collection.students.append(std)
                print(f"{name}. You are registered..Now")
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
                for std in Collection.students:
                    print("hello inside looop")
                    if roll == std.get_roll():
                        id = int(input("Enter ID of book : "))
                        std.get_book(id)
                        break
                else:
                    print("Not registered yet...")

          
    else:
        print("invalid input ---------")