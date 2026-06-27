"""
create a simple crud application of caloriesTraker application
-should have {id:,title:,meal_type,calorie}
add_foodlog()
list_foodlog()
retive_foodlog()
upadat_foodlog()
destroy_foodlog()
"""
# add/creat =post
# list/read= get
# detail = retrive
# remove =delete
# update =put
#
class CalorieTracker:
    def __init__(self):

        self.foodlog=[]

    def post(self,**log):
       
       self.foodlog.append(log)
       
       print("food log added succesfully....")

    def get(self):
       
        print(self.foodlog)
    
    def retrive(self,id=None):
       
        food = [log for log in self.foodlog if log["id"]==id][0]
       
        print(food)
    def put(self,id=None,**log):
       
        food = [log for log in self.foodlog if log["id"]==id][0]
       
        food.update(log)
       
        print("foodlog has benn updated......")
    def delete(self,id=None):
       
        food=[log for log in self.foodlog if log["id"]==id][0]
       
        self.foodlog.remove(food)
       
        print("the food has been deleted......")



tracker_instance =CalorieTracker()

tracker_instance.post(id=1,title="puttu",calorie=160,meal_type="break fast")
tracker_instance.post(id=2,title="meals",calorie=140,meal_type="lunch")
tracker_instance.post(id=3,title="chappthi",calorie=80,meal_type="dinner")

tracker_instance.put(id=3,title="biriani",calorie=200)
tracker_instance.retrive(id=2)
tracker_instance.delete(id=1)
tracker_instance.get()





#task for monday
#usedvehicel_crud {id,name,owner_type}
#expence_crud
#leads_crud