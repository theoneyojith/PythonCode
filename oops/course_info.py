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
print("Course name is: ", p1.course_name())
print("Duration is: ", p1.time())
print("College name is: ", p1.clgname())
