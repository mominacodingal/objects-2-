


class Student:
    
    
    school = "Sunrise School"        # C: a class 
    grade = 10
    print("Class variable grade:", grade)



anna = Student()
ryan = Student()
print("anna is a", type(anna))                                 # D


print("anna's school:", anna.school, "| ryan's grade:", ryan.grade)
new_grade = int(input("New class grade? "))
Student.grade = new_grade
print("After changing the class grade: anna", anna.grade, "| ryan", ryan.grade)


anna.grade = 12
print("anna", anna.grade, "| ryan", ryan.grade, "| Student", Student.grade)
