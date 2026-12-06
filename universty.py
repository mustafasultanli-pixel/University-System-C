from models.student import Student
from models.teacher import Teacher
from models.course import Course
from models.enrollment import Enrollment


class University:
    def __init__(self, name):
        self.name = name
        self.students = []
        self.teachers = []
        self.courses = []
        self.enrollments = []

    def addStudent(self):
        name = input("Enter name: ")
        surname = input("Enter surname: ")
        age = int(input("Enter age: "))
        studentID = input("Enter student ID: ")
        scholarShip = float(input("Enter scholarship amount: "))

        for student in self.students:
            if student.studentID == studentID:
                print("Student already exists!")
                return

        student = Student(name, surname, age, studentID, scholarShip)
        self.students.append(student)
        print("Student added successfully!")

    def addTeacher(self):
        name = input("Enter name: ")
        surname = input("Enter surname: ")
        age = int(input("Enter age: "))
        teacherID = input("Enter teacher ID: ")
        salary = float(input("Enter salary: "))

        for teacher in self.teachers:
            if teacher.teacherID == teacherID:
                print("Teacher already exists!")
                return

        teacher = Teacher(name, surname, age, teacherID, salary)
        self.teachers.append(teacher)
        print("Teacher added successfully!")

    def addCourse(self):
        courseID = input("Enter course ID: ")
        title = input("Enter course title: ")
        teacherID = input("Enter teacher ID: ")

        for course in self.courses:
            if course.courseID == courseID:
                print("Course already exists!")
                return

        teacher = self.searchTeacher(teacherID)

        if teacher is None:
            print("Teacher not found!")
            return

        course = Course(courseID, title, teacher)
        self.courses.append(course)
        teacher.courses.append(course)
        print("Course added successfully!")

    def showStudents(self):
        if not self.students:
            print("No students found!")
            return

        for student in self.students:
            print(student)
            print("-" * 30)

    def showTeachers(self):
        if not self.teachers:
            print("No teachers found!")
            return

        for teacher in self.teachers:
            print(teacher)
            print("-" * 30)

    def showCourses(self):
        if not self.courses:
            print("No courses found!")
            return

        for course in self.courses:
            print(course)
            print("-" * 30)

    def searchStudent(self, studentID):
        for student in self.students:
            if student.studentID == studentID:
                return student
        return None

    def searchTeacher(self, teacherID):
        for teacher in self.teachers:
            if teacher.teacherID == teacherID:
                return teacher
        return None

    def searchCourse(self, courseID):
        for course in self.courses:
            if course.courseID == courseID:
                return course
        return None

    def enrollStudent(self):
        studentID = input("Enter student ID: ")
        courseID = input("Enter course ID: ")

        student = self.searchStudent(studentID)
        course = self.searchCourse(courseID)

        if student is None:
            print("Student not found!")
            return

        if course is None:
            print("Course not found!")
            return

        for enrollment in self.enrollments:
            if enrollment.student == student and enrollment.course == course:
                print("Student already enrolled!")
                return

        enrollment = Enrollment(student, course)
        self.enrollments.append(enrollment)
        course.addStudent(student)
        print("Student enrolled successfully!")

    def showEnrollments(self):
        if not self.enrollments:
            print("No enrollments found!")
            return

        for enrollment in self.enrollments:
            print(enrollment.getInfo())
            print("-" * 30)

    def removeEnrollment(self):
        studentID = input("Enter student ID: ")
        courseID = input("Enter course ID: ")

        student = self.searchStudent(studentID)
        course = self.searchCourse(courseID)

        if student is None or course is None:
            print("Student or course not found!")
            return

        for enrollment in self.enrollments:
            if enrollment.student == student and enrollment.course == course:
                self.enrollments.remove(enrollment)
                course.removeStudent(student)
                print("Enrollment removed successfully!")
                return

        print("Enrollment not found!")
