from dataclasses import dataclass
from models.student import Student
from models.course import Course


@dataclass
class Enrollment:
    student: Student
    course: Course

    def getInfo(self):
        return (
            f"Student: {self.student.name} {self.student.surname} "
            f"(ID: {self.student.studentID})\n"
            f"Course: {self.course.title} (ID: {self.course.courseID})"
        )
