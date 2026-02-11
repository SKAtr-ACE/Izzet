class teacher:
    def __init__(self,full_name,subject,room):
        self.full_name = full_name
        self.subject = subject
        self.room = room
        
    def getname(self):
        return self.full_name
        
    def getsubject(self):
        return self.subject
        
    def getroom(self):
        return self.room
    

teacher1 = teacher('Mr Jamie','Physics',24)
print(teacher1.getname())
teacher2 = teacher('Professor Pasindu','Chemistry',10243)
print(teacher2.getname())
