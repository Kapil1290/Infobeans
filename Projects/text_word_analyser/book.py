class Book:
    def __init__(self,name,author,id,copies,available):
        self.__book_name = name
        self.__book_author = author
        self.__book_id = id
        self.__copies = copies
        self.__available = available

    def to_dict(self):
        return {
            "book_name":self.__book_name,
            "book_author":self.__book_author,
            "book_id":self.__book_id,
            "book_copies":self.__copies,
            "book_available":self.__available
        }
    

    @classmethod
    def form_dict(cls,data):
        return cls(data["book_name"],data["book_author"],data["book_id"],data["book_copies"],data["book_available"])

    def get_id(self):
        return self.__book_id

    def set_copy_avail(self):
        self.__available = self.__available -1
    
    def return_books(self):
        self.__available += 1

    def __str__(self):
        return f"{self.__book_name}\n{self.__book_author}"

    def get_availablity(self):
        return self.__available

    def __str__(self):
        return f"{self.__book_name}\n{self.__book_author}\n{self.__book_id}"
    