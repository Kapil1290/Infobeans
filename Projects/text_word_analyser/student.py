import json
from book import Book
import os

class Student:
    student = []
    def __init__(self,name,roll,course,filename="C:/Users/Lenovo/OneDrive/Documents/Infobeans/Projects/text_word_analyser/data.json"):
        self.__name = name
        self.__roll = roll
        self.__course = course
        self.__filename = filename
        self.book_count=0
        self.__books = self.load_books()

    def get_book(self,id):
        self.__books = self.load_books()
        
        for book in self.__books:
            if id == book.get_id() and book.get_availablity()>0:
                # print(book)
                # with open(self.__filename,'r') as f:
                #     data = json.load(f)
                #     print("data fetched....")
                book.set_copy_avail()
                with open(self.__filename, 'w') as f:
                    json.dump([book.to_dict() for book in self.__books],f,indent=4)
                    # print([book.to_dict() for book in self.__books])
                print("book has allocated to you--------")
                break
            else:
                print("stock unavailable!!!!!!!!")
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



