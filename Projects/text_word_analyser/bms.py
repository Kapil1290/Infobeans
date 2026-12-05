from book import Book
import os
import json

class BMS:
    def __init__(self,filename="C:/Users/Lenovo/OneDrive/Documents/Infobeans/Projects/text_word_analyser/data.json"):
        self.filename = filename
        self.books = self.book_load()

    def storing_record(self):
        try:
            with open(self.filename,'w') as f:
                json.dump([item.to_dict() for item in self.books], f, indent=5)
        except OSError as e:
            print(e)

    def book_load(self):
        if not os.path.exists(self.filename):
            return []
        else:
            print("PRoblem is here")
            try:
                with open(self.filename,'r') as f:
                    data = json.load(f)
                    print(data)
                    return [Book.form_dict(item) for item in data]
            except json.JSONDecodeError as e:
                return []

    def add_book(self,name,author,id):
        self.books = self.book_load()

        for i in self.books:
            if id == i.get_id():
                print("data already present......")
                return 

        self.books.append(Book(name,author,id))
        self.storing_record()

    def get_data(self):
        print(self.books)


book1 = BMS()
book1.add_book("the dark truth","thomas lema",100)
book1.add_book("the rock","thommy",200)
book1.add_book("the rock","thommy",200)

book1.get_data()

        
