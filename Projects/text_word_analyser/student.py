import json
from studentclass import Student1
from book import Book
import os

class Student:
    def __init__(self,filename="C:/Users/Lenovo/OneDrive/Documents/Infobeans/Projects/text_word_analyser/data.json"):
        self.__filename = filename
        self.__books = self.load_books()
        self.students = self.set_data()

    def save_student(self):
        with open('C:/Users/Lenovo/OneDrive/Documents/Infobeans/Projects/text_word_analyser/student.json','w') as f:
            json.dump([std.to_dict() for std in self.students],f,indent=4)
            print("data saved...")

    def check_student(self,id):
        self.students = self.set_data()
        for std in self.students:
            if id == std.get_roll():
                return True
        else:
            return False
    
    def add_student(self,name,roll,course):
        self.students = self.set_data()

        for std in self.students:
            if id == std.get_roll():
                print("Student already registered.....")
                break
        else:
            self.students.append(Student1(name,roll,course))
            self.save_student()

    def set_data(self):
        if not os.path.exists('C:/Users/Lenovo/OneDrive/Documents/Infobeans/Projects/text_word_analyser/student.json'):
            return []
        else:
            try:
                with open('C:/Users/Lenovo/OneDrive/Documents/Infobeans/Projects/text_word_analyser/student.json','r') as f:
                    data = json.load(f)
                    return [Student1.form_obj(std) for std in data]
            except json.JSONDecodeError as e:
                return []

    def get_book(self,id):
        self.__books = self.load_books()
        
        for book in self.__books:
            if id == book.get_id() and book.get_availablity()>0:
                book.set_copy_avail()
                with open(self.__filename, 'w') as f:
                    json.dump([book.to_dict() for book in self.__books],f,indent=4)
                print("book has allocated to you--------")
                break
        else:
            print("book not avialable")

    def load_books(self):
        if not os.path.exists(self.__filename):
            return []
        else:
            try:
                with open(self.__filename,'r') as f:
                    data = json.load(f)
                    return [Book.form_dict(item) for item in data]
            except json.JSONDecodeError as e:
                return []

    def get_all_books(self):
        self.__books = self.load_books()
        if self.__books:
            with open(self.__filename,'r') as f:
                data = json.load(f)
                # print(data)
                
    def get_roll(self):
        return self.__roll

    def return_book(self,id):
        self.__books = self.load_books()

        for item in self.__books:
            if item.get_id() == id :
                item.return_books()
                print("Book returned....")
                break
        else:
            print("Book not available......")




# s = Student("kapil",900,"b.tech")
# c = Student("abhishek",203,"bca")
# c1 = Student("alloo",203,"b.tech")
