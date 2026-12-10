class Student:
    def __init__(self, name, ID):
        self.name = name
        self.ID = ID
        self.__grades = []

    def get_grades(self):
        return self.__grades

    def add_grades(self, grade):
        self.grades__append

    def calculate_average(self):
        if len(self.__grades) == 0:
            return 0
        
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


s1 = Student("Louai", "00595")
s1.add_grades(90)
s1.add_grades(85)
s1.add_grades(80)
s1.display()