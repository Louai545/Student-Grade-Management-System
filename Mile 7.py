def save_students(students, filename):
    filename=(students.txt")
    with open(filename"w") as file:
        for s in students_list:
            if
            isinstance(s,UndergraduateStudent):
                type="Undergraduate Student"
                n=s.name
                i=s.ID
                g=str(s.get_grades())
                mj=s.major
                else
                type="Graduate Student"
                n=s.name
                i=s.ID
                g=str(s.get_grades())
                mj=s.program_title
                file.wite("{type},{n},{i},{mj},{g},\n")
                
    

def read_students(filename):
    students_list = []
    try:
        with open(filename,"r") as file:
            for line in file :
                parts = line.strip(),split(",")
                type=parts(0)
                name=parts(1)
                ID=parts(2)
                major=parts(3)
                grades=parts(4)
                if type=="UndergraduateStudent":
                s=UndergraduateStudent,(name,ID,major)
                elses:
                s=(GraduateStudent,(name,ID,major)
                for g in grades:
                    s.add_gradesfloat
                    students.appened(students_list)