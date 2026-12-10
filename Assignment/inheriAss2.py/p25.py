from abc import ABC, abstractmethod

class WorkReport(ABC):
    @abstractmethod
    def report(self):
        pass


class DeveloperReport(WorkReport):
    def report(self):
        print("This is the report of Developer")

class TesterReport(WorkReport):
    def report(self):
        print("This is the report of Tester")

class ManagerReport(WorkReport):
    def report(self):
        print("This is the report of Manager")

n = DeveloperReport()
n.report()