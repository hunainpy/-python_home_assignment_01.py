# Classroom Attendance Lis
students = ["huni", "fatima", "ahmed"]

add_student = input("Add student: ")
students.append(add_student)

remove_student = input("Remove student: ")
students.remove(remove_student)

students.sort()

print("---- Attendance ----")
print("Students:", students)
print("First:", students[0])
print("Last:", students[-1])
print("Total Students:", len(students))