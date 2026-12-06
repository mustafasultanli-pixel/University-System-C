from models.person import Person


class Student(Person):
    studentCount = 0

    def __init__(self, name, surname, age, studentID, scholarShip):
        super().__init__(name, surname, age)
        self.studentID = studentID
        self.scholarShip = scholarShip
        self.__grades = []
        Student.studentCount += 1

    def addGrade(self, grade):
        if 0 <= grade <= 100:
            self.__grades.append(grade)
        else:
            print("Grade must be between 0 and 100.")

    @property
    def grades(self):
        return self.__grades.copy()

    def getAverage(self):
        if len(self.__grades) == 0:
            return 0
        return sum(self.__grades) / len(self.__grades)

    def __str__(self):
        return f"Student ID: {self.studentID}\n{super().__str__()}\nScholarship: {self.scholarShip}"

    @classmethod
    def getStudentCount(cls):
        return cls.studentCount
