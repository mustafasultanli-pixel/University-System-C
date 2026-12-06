from universty import University


university = University("Harvard")


def app():
    while True:
        print(f"""
========== {university.name} University ==========

1. Add Student
2. Add Teacher
3. Add Course

4. Show Students
5. Show Teachers
6. Show Courses

7. Find Student
8. Find Teacher
9. Find Course

10. Enroll Student
11. Show Enrollments
12. Remove Enrollment

0. Exit
========================================
""")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                university.addStudent()

            elif choice == "2":
                university.addTeacher()

            elif choice == "3":
                university.addCourse()

            elif choice == "4":
                university.showStudents()

            elif choice == "5":
                university.showTeachers()

            elif choice == "6":
                university.showCourses()

            elif choice == "7":
                studentID = input("Enter student ID: ")
                student = university.searchStudent(studentID)
                if student:
                    print(student)
                else:
                    print("Student not found!")

            elif choice == "8":
                teacherID = input("Enter teacher ID: ")
                teacher = university.searchTeacher(teacherID)
                if teacher:
                    print(teacher)
                else:
                    print("Teacher not found!")

            elif choice == "9":
                courseID = input("Enter course ID: ")
                course = university.searchCourse(courseID)
                if course:
                    print(course)
                else:
                    print("Course not found!")

            elif choice == "10":
                university.enrollStudent()

            elif choice == "11":
                university.showEnrollments()

            elif choice == "12":
                university.removeEnrollment()

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a valid number!")
