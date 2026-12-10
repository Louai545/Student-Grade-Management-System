class Student:
    def __init__(self, name, ID):
        self.name = name
        self.ID = ID
        self.__grades = []

    def get_grades(self):
        return self.__grades

    def add_grades(self, grade):
        self.__grades.append(grade)

    def calculate_average(self):
        if len(self.__grades) == 0:
            return 0
        else:
            return round(sum(self.__grades) / len(self.__grades), 2)

    def calculate_grade(self):
        avg = self.calculate_average()
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'

    def display(self):
        print("student name is", self.name)
        print("student ID is", self.ID)
        print("student grades are", self.get_grades())
        print("student average grade is", self.calculate_average())
        print("student grade is", self.calculate_grade())

class  UndergraduateStudent(Student):
  def __init__(self,name , ID ,  major):
    super().__init__(name,ID)
    self.major = major
  
  def display_info(self):
    print("Undergraduate Student")
    super().display()
    print("Major is ", self.major)

class  GraduateStudent(Student):
  def __init__(self,name , ID , program_title):
    super().__init__(name,ID)
    self.program_title = program_title
  
  def display_info(self):
    print("Graduate Student")
    super().display()
    print("program title is ", self.program_title)



undergrad = UndergraduateStudent("Louai","U001","Computer Engineering")
grad = GraduateStudent("Mohamed","G001","PhD of physics ")

print("Add grades for louai")
undergrad.add_grades(90)
undergrad.add_grades(85)
undergrad.add_grades(80)

undergrad.display_info()


print("Add grades for Mohamed")
grad.add_grades(99)
grad.add_grades(95)
grad.add_grades(98)

grad.display_info()