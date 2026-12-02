
# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.__salary = salary

#     def get_salary(self):
#         return self.__salary
    
#     def set_salary(self, new_salary):
#         if new_salary > 0:
#             self.__salary = new_salary
#         else:
#             print("salary can not be 0")


# class FullTime(Employee):
#     def calculate_salary(self):
#         return self.get_salary()


# class PartTime(Employee):
#     def calculate_salary(self):
#         return self.get_salary() / 2


# class Freelancer(Employee):
#     def calculate_salary(self):
#         return self.get_salary() * 2


# employees = [
#     FullTime("Ahmad", 2000),
#     PartTime("Lina", 1000),
#     Freelancer("Omar", 500)
# ]

# for employee in employees:
#     print(employee.name, employee.calculate_salary())



# from abc import ABC, abstractmethod


# class Notification(ABC):

#     @abstractmethod
#     def send(self):
#         pass


# class EmailNotification(Notification):

#     def send(self):
#         print


# class SMSNotification(Notification):

#     def send(self):
#         # Your code here
#         pass


class Student:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Student: {self.name}"

s1 = Student("Ahmad")

print(s1)


class Team:
    def __init__(self, members):
        self.members = members

    def __len__(self):
        return len(self.members)


team = Team(["Ahmad", "Omar", "Lina"])

print(len(team))