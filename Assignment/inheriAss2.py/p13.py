from abc import ABC,abstractmethod
import time

class Export(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def converter(self):
        pass

class PDFExporter(Export):
    def converter(self):
        print("Converting.",end="")
        time.sleep(1)
        print(".")
        time.sleep(1)
        print(".")
        time.sleep(1)
        print(".")
        time.sleep(1)
        print("file converted.... to PDF")
        

class ExcelExporter(Export):
    def converter(self):
        print("Converting.",end="")
        time.sleep(1)
        print(".")
        time.sleep(1)
        print(".")
        time.sleep(1)
        print(".")
        time.sleep(1)
        print("file converted.... to Excel")


class CSVExporter(Export):
    def converter(self):
        print("Converting.",end="")
        time.sleep(1)
        print(".")
        time.sleep(1)
        print(".")
        time.sleep(1)
        print(".")
        time.sleep(1)
        print("file converted.... to CSV")

c = CSVExporter()
c.converter()