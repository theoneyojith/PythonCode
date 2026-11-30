class course_info:
    def __init__(self, courseName, duration, collegeName):
        self.courseName = courseName
        self.duration = duration
        self.collegeName = collegeName

    def course_name (self):
        return self.courseName
    def time(self):
        return self.duration
    def clgname(self):
        return self.collegeName

p1 = course_info("CS",3,"SCOE")
p2 = course_info("AI",4,"SCOE")
print("Course name is: ", p1.course_name(), p2.course_name())
print("Duration is: ", p1.time(), p2.time())
print("College name is: ", p1.clgname(), p2.clgname())
