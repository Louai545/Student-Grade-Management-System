mkdir Louai_M9_Project
cd Louai_M9_Project
nano student.py          


class Student:

    def __init__(self, name, student_id):

        self.name = name

        self.student_id = student_id

        self.__grades = []

    # Encapsulation

    def add_grade(self, grade):

        if not 0 <= grade <= 100:

            raise ValueError("Grade must be between 0 and 100.")

        self.__grades.append(grade)

    def get_grades(self):

        return self.__grades.copy()

    def calculate_average(self):

        if not self.__grades:

            return 0

        return sum(self.__grades) / len(self.__grades)

    def calculate_grade(self):

        average = self.calculate_average()

        if average >= 90:

            return "A"

        elif average >= 80:

            return "B"

        elif average >= 70:

            return "C"

        elif average >= 60:

            return "D"

        else:

            return "F"

 

    def display_info(self):

        print("\nStudent Name:", self.name)

        print("Student ID:", self.student_id)

        print("Grades:", self.__grades)

        print("Average:", self.calculate_average())

        print("Final Grade:", self.calculate_grade())

 

student = Student("Salma", "12345")

 

student.add_grade(85)

student.add_grade(92)

student.add_grade(78)

 

student.display_info()






python3 --version
python3 -m py_compile student.py
python3 student.py