# Student Grade Management System


## System description

This project is a python program that lets a teacher keep track of students and their grades.

### Objectives
store students and their grades using classes
work out the average and letter grade for each student
save the students to a file and load them again
test the program and run it on a raspberry pi

### Features
add undergraduate and graduate students
add grades (only 0 to 100 allowed)
get the average and letter grade (A to F)
sort students by average
save and read students from a text file
doesnt crash if the file is missing

### Milestones
 Milestone 1 - made the Student class with name, ID and grade
 Milestone 2 - made the github repo and pushed my code
 Milestone 3 - made the grades private and added methods for grades, average and display
 Milestone 4 - made UndergraduateStudent and GraduateStudent that inherit from Student
 Milestone 5 - made one student of each type and gave them 3 grades
 Milestone 6 - made grades_sort to sort students by average
 Milestone 7 - made save_students and read_students for the text file
 Milestone 8 - wrote the tests
 Milestone 9 - ran it on linux from the terminal
 Milestone 10 - this README

## Code breakdown

### Student
Has name, student_id and __grades. The grades are private so you can only change them with the methods.
 add_grade() - adds a grade, only from 0 to 100
 get_grades() - returns the grades
 calculate_average() - returns the average, or 0 if there are no grades
 calculate_grade() - 90+ is A, 80+ is B, 70+ is C, 60+ is D, under 60 is F
 display_info() - prints the student info

### UndergraduateStudent and GraduateStudent
Both inherit from Student. Undergraduate has major and graduate has program_title. Each one has its own display_info().

### grades_sort()
Sorts the students from lowest to highest average.

### save_students() and read_students()
Save the students to a text file and read them back. If the file is missing it prints a message instead of crashing.

## Requirements
 
Python 3, no extra libraries
 
Linux with a terminal for deployment
 
## Installation and usage
 
1. Download the project:
```bash
git clone https://github.com/Louai545/Student-Grade-Management-System.git
cd Student-Grade-Management-System
```
2. Run a milestone file (the quotes are needed because of the space in the name):
```bash
python3 "Mile 9.py"
```
 
## Testing
 
The tests are in Mile 8.py and use unittest. They check that:
 
valid grades give the right average
 
grades like 180 or -100 get rejected
 
a student with no grades gives 0
 
a file is read correctly
 
a missing file doesnt crash the program
 
Run them with:
```bash
python3 "Mile 8.py"
```
If it says OK at the end, all the tests passed.
 
## Deployment (Linux)
 
1. Open the terminal and check where you are
```bash
pwd
```
2. Make a project folder and go into it
```bash
mkdir Louai_M9_Project
cd Louai_M9_Project
```
3. Make the file and paste the code in, then Ctrl+O, Enter, Ctrl+X to save and exit
```bash
nano student.py
```
4. Check python 3 is installed
```bash
python3 --version
```
5. Check the code has no errors (if nothing prints its fine)
```bash
python3 -m py_compile student.py
```
6. Run it
```bash
python3 student.py
```
 
On linux it showed the student info with average 85.0 and grade B. The same steps are suppsed to work on Raspberry Pi, because Raspberry Pi OS is Linux.
## Declaration of AI use

I used AI to study my codes for my milestones and to give me advice on how make my code simpler and easier to understand.

link to repiratory: https://github.com/Louai545/Student-Grade-Management-System
