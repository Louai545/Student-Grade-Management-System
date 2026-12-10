import unittest
import os from student,Student,UndergraduateStudent,GraduateStudent, save_student, read_student

ClasstestStudentsystem(unittest.case):
def test_valid_grades(self):
student = Student("Louai","00595")
student.add_grades(80)
student.add_grades(90)
student.add_grades(100)

self.assertEqual(student.calculate_average(),90)

def test_inavlid_grades(self):

student = Student("Aly","00343")
student.add_grades(180)
student.add_grades(90)
student.add_grades(-100)

self.assertEqual(len(student.get_grades()),1)
self.assertEqual(len(student.get_grades,0[90])

def test_no_grades(self):

self.assertEqual(student.calculate_average,0.0)

def test_read_file_correctly(self)

temp_student=Undergraduate
student("Ahmed","0898")
student

file.close
except FileNotFoundError:
print("Error: the file", filename, "does not exist")
return students