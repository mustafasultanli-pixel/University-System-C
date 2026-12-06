from dataclasses import dataclass, field


@dataclass
class Course:
    courseID: str
    title: str
    teacher: object
    students: list = field(default_factory=list)

    def addStudent(self, student):
        if student not in self.students:
            self.students.append(student)

    def removeStudent(self, student):
        if student in self.students:
            self.students.remove(student)

    def __len__(self):
        return len(self.students)

    def __str__(self):
        return (
            f"Course ID: {self.courseID}\n"
            f"Title: {self.title}\n"
            f"Teacher: {self.teacher.name} {self.teacher.surname}\n"
            f"Number of students: {len(self)}"
        )
