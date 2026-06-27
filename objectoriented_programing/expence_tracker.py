
"""
expence tracker 

"""
class Tracker:
    name:str
    phone:int
    email:str

    def __init__(self,name,phone,email):
        self.name=name
        self.phone=phone
        self.email=email
        self.tran