 
class Student:
     name: str

     roll_number :int

     course:str

     def __init__(self,name,roll_number,course):
          
          self.name=name

          self.roll_number=roll_number

          self.course=course
     def display_attrs(self):
          
          print(self.name,self.roll_number,self.course)

student_instance1 = Student("ajmal","1342","django")#object

student_instance1.display_attrs()

#   constructor is a spetial method
# automatically invoked during object creation
#name of constructor __init__()
# constructor is used for intializing attributes of object


""" in my language"""
#consructor  => use for intialize attributes  (in all language)

#constructor replace set_attrs

#in python =>__init__    =>(constructor)
#java => same as class name
#javascript => constructor

