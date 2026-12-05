class Book:
#     def __init__(self,name,author,id,status=True):
#         self.__book_name = name
#         self.__book_author = author
#         self.__book_id = id
#         self.__book_status = status

#     def to_dict(self):
#         return {
#             "book_name":self.__book_name,
#             "book_author":self.__book_author,
#             "book_id":self.__book_id
#         }

#     @classmethod
#     def form_dict(cls,data):
#         return cls(data["book_name"],data["book_author"],data["book_id"])

#     def get_id(self):
#         return self.__book_id

#     def __str__(self):
#         return f"{self.__book_name}\n{self.__book_author}"