class Employee:
    def __init__(self, name, salary):
        self.name=name
        self.salary=salary
    def computeSalary(self):
        return self.salary
class Manager(Employee):
    def __init__(self, name, salary, bonus):
        self.name=name
        self.salary=salary
        self.bonus=bonus

    def computeSalary(self):
        return super().computeSalary()+self.bonus
peter=Manager('Peter',100,20)
salary=peter.computeSalary()
print(f'Peter Salary: {salary}')
