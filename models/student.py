from models.person import Person

class Student(Person):
    def __init__(slef, pid , name, age, student_id):
        super().__init__(pid, name, age)
        self.student_id = student_id

    def __str__(self):
        return f"Person[PID: {self.pid}, {self.name}, {self.age}]"
    
    