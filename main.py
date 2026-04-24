# 3-m
class EmployeeSalary:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def increase(self):
        print(f"Salom mening ismmim {self.name}")

    def show_salary(self):
        print(f"Yangi oylik: {self.salary}")

u1 = EmployeeSalary("HECDXE<KU", "734858343434593422222222222222222222226586579666")
u1.increase()
u1.show_salary()
