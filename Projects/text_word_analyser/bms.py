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
        
            try:
                with open(self.filename,'r') as f:
                    data = json.load(f)
                    return [Book.form_dict(item) for item in data]
            except json.JSONDecodeError as e:
                return []

    def add_book(self,name,author,id,copies,available):
        self.books = self.book_load()

        for i in self.books:
            if id == i.get_id():
                print("data already present......")
                return 
      
        self.books.append(Book(name,author,id,copies,available))
        self.storing_record()

    def get_data(self):
        return self.books

    def book_update(self,id,available):
        self.books = self.book_load()

        with open(self.filename,'r') as f:
            data = json.load(f)
            for book in data:
                if book['book_id']==id:
                    book['book_available'] += available
                    with open(self.filename,'w') as f:
                        json.dump(data,f,indent=5)
                        print("data updated")
                        break
            else:
                print(f"No book present with id : {id}")
                



    @classmethod
    def delete_book(cls,id):
        x = 0
        filename = "C:/Users/Lenovo/OneDrive/Documents/Infobeans/Projects/text_word_analyser/data.json"
        with open("C:/Users/Lenovo/OneDrive/Documents/Infobeans/Projects/text_word_analyser/data.json", 'r') as f:
            data = json.load(f)
            
        for obj in data:
            if id==obj['book_id']:
                data.pop(x)
                break
            x+=1
        else:
            print("book not found....")
            return
        
        with open(filename, 'w') as f:
            json.dump(data,f,indent=5)
        




# book1 = BMS()
# book1.add_book("the dark truth","thomas lema",100,3,3)
# book1.add_book("the rock","thommy",200,5,5)
# book1.add_book("the rock","thommy",200,3,3)

# book1.get_data()

        
