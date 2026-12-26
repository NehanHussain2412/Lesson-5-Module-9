from abc import ABC,abstractmethod
class ATM(ABC):
    @abstractmethod
    def withdraw(self):
        pass
class bank(ATM):
    def withdraw(self):
        print("money withdrawn successfully")
obj=bank()
obj.withdraw()