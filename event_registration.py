
class Event:
    def __init__(self, name, limit):
        self.name = name
        self.limit = limit
        self.students = []
        self.attendance = []

    def register(self, student):
        if len(self.students) < self.limit:
            self.students.append(student)
            return "Registered"
        return "Seats Full"

    def mark_attendance(self, student):
        if student in self.students:
            self.attendance.append(student)
            return "Attendance Marked"

    def certificate(self, student):
        if student in self.attendance:
            return "Certificate Generated"
        return "Not Eligible"


e = Event("Python Workshop", 2)
print(e.register("S101"))
print(e.register("S102"))
print(e.register("S103"))
print(e.mark_attendance("S101"))
print(e.certificate("S101"))
