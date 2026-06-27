#usedvehicel_crud {id,name,owner_type}
"""
add_usedvehicle()
list_usedvehicle()
retive_usedvehicle()
upadat_usedvehicle()
destroy_usedvehicle()

# add/creat =post
# list/read= get
# detail = retrive
# remove =delete
# update =put
"""

class UsedVehicle:

    def __init__(self):

        self.usedvehicle=[]

    def post(self,**kwargs):

        self.usedvehicle.append(kwargs)

        print("usedvehcle detail added succesfully.....")

    def get(self):

        print(self.usedvehicle)
    
    def retrive(self,id=None):
        
        vehicle = [v for v in self.usedvehicle if v["id"]== id][0]

        print(vehicle)
    
    def put(self,id=None,**kwargs):

        vehicle = [v for v in self.usedvehicle if v["id"]==id][0]

        vehicle.update(kwargs)

        print("used vehicle details has been updated....")
    
    def delet(self,id=None):

        vehicle = [v for v in self.usedvehicle if v["id"]==id][0]

        self.usedvehicle.remove(vehicle)

        print("used vehicle detail has benn deleted.....")
 
        
    
vehicle_instance = UsedVehicle()
vehicle_instance.post(id=101,name="palusar",owner_type="single",cc=200,running_km=15000,codition="good",location="malappuram",model=2018)
vehicle_instance.post(id=102,name="dominar",owner_type="3rd owner",cc=350,running_km=25000,codition="ok",location="calicut",model=2016)
vehicle_instance.post(id=103,name="himalaya",owner_type="2nd owner",cc=411,running_km=16000,codition="good",location="idukki",model=2022)
vehicle_instance.post(id=104,name="swift",owner_type="4th owner",cc=1200,running_km=70000,codition="good",location="palakkad",model=2017)


vehicle_instance.put(id=102,owner_type= "2nd owner",running_km=30000)

vehicle_instance.put(id=104,owner_type= "2nd owner",cc=1400,location="thrissur")
vehicle_instance.retrive(id=103)
vehicle_instance.delet(id=101)

vehicle_instance.get()