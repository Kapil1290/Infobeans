# try:
#     try:
#         try:
#             num = 10 / 0

#         except ZeroDivisionError:
#             print("Logging the error...")
#             raise


#     except ZeroDivisionError:
#         print("Exception handled by outer block.")
#         raise
# except ArithmeticError:
#     print("From outer")
#     raise


# print(issubclass(ZeroDivisionError, Exception))
# print(issubclass(ValueError, Exception))
# print(issubclass(IndexError, Exception))


# def divide():
#     return 10 / 0

# def calculate():
#     return divide()

# def main():
#     try:
#         calculate()

#     except ZeroDivisionError:
#         print("Exception handled in main.")

# main()


class InsufficientAmount(Exception):
    def __init__(self,mssg,amount, withdraw):
        self.__mssg = mssg
        super().__init__(mssg,amount,withdraw)

amount = 2000
withdraw = 4000
if amount<withdraw:
    try:
        raise InsufficientAmount("Insufficient balance",amount, withdraw)
    except InsufficientAmount as e:
        print(e)