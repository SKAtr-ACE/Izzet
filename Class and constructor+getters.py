class teacher:
    def __init__(self,full_name='Jamie',subject='Maths',room = 'C4'):
        self.full_name = full_name
        self.subject = subject
        self.room = room
    def getname(self):
        return self.full_name
    def getsubject(self):
        return self.subject
    def getroom(self):
        return self.room

obj = teacher()
