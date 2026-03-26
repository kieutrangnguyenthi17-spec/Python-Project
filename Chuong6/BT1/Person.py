class person:
    def __init__(self , name, yob):
        self.name=name
        self.yob=yob
    def describe(self):
        print("Name : " , self.name)
        print("Yob : " , self.yob)
class student(person):
    def __init__(self, name, yob,grade):
        super().__init__(name, yob)
        self.grade=grade
    def describe(self):
        super().describe()
        print(f"Lớp: {self.grade}")
class teacher(person):
    def __init__(self, name, yob,subject):
        super().__init__(name, yob)
        self.subject=subject
    def describe(self):
        super().describe()
        print(f"Môn học: {self.subject}")
class doctor(person):
    def __init__(self, name, yob,specialist):
        super().__init__(name, yob)
        self.specialist=specialist
    def describe(self):
        super().describe()
        print(f"Specialist: {self.specialist}")
#b
class Ward:
    def __init__(self):
        self.people=[]
    def addPerson(self, person):
        self.people.append(person)
    def listpeople(self):
        for person in self.people:
            print(person.describe())
    def countDoctors(self):      #d
        count=0
        for person in self.people:
            if isinstance(person,doctor):
                count+=1
        return count
    def sortAge(self):
        return sorted(self.people, key=lambda person: person.yob)
    def aveTeacherYearOfBirth(self):
        tb=0
        for person in self.people:
            tb+=person.yob
        return tb/len(self.people)
#c
ward=Ward("SPKT")
student = student("Nguyen Anh", 2000, "A")
teacher1 = teacher("Tran Ngoc Mai", 1985, "Mathematics")
teacher2 = teacher("Tran Thi Mai", 1985, "Mathematics")
doctor1 = doctor("Le Minh Tu", 1975, "Cardiology")
doctor2 = doctor("Le Minh Tung", 1975, "Cardiology")
ward.addPerson(student)
ward.addPerson(teacher1)
ward.addPerson(teacher2)
ward.addPerson(doctor1)
ward.addPerson(doctor2)
ward.describe()
print(f"Số lượng bác sĩ: {ward.countDoctors()}")
ward.sortAge()
print("Sắp xếp: ")
ward.describe()
print(f"Trung bình năm sinh: {ward.aveTeacherYearOfBirth()}")



