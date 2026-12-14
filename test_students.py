
from modules.students import (
    add_student,
    view_students,
    update_student,
    delete_student
)

# Add student
print(add_student(
    "Rahul Sharma",
    "CE101",
    "Computer Engineering",
    "Final Year",
    "rahul@gmail.com"
))

# View students
print("\nAll Students:")
for student in view_students():
    print(student)
