from abc import ABC, abstractmethod

class Chat(ABC):
    @abstractmethod
    def reply(self):
        pass

class SupportBot(Chat):
    def reply(self):
        print("Support chat is working......")

class SalesBot(Chat):
    def reply(self):
        print("Sales chat is working......")

class FAQBot(Chat):
    def reply(self):
        print("FAQ chat is working......")

f = FAQBot()
f.reply()
