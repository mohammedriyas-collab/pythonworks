"""date 16/june/2026"""


class Dietlens:

    # name:str
    # age:int
    # weight:str
    # height:str
    # gender:str

    def __init__(self,name,age,weight,height,gender):

        self.age=age

        self.name=name

        self.weight=weight

        self.height=height

        self.gender=gender

        self.food_logs=[]  # list()

    def add_food_log(self,name=None,calorie=None,meal_type=None):
        
         self.food_logs.append({"name":name,"calorie":calorie,"meal_type":meal_type})

    def list_food_logs(self):

        print(self.food_logs)
    def summary(self):
        all_calories = [log["calorie"] for log in self.food_logs]

        print("total calorie",sum(all_calories))

        meal_summary = {}

        for log in self.food_logs:

            meal_type = log["meal_type"]

            calorie = log["calorie"]

            if meal_type in meal_summary:

                meal_summary[meal_type] +=calorie
            else:
                meal_summary[meal_type]=calorie
        print("meal type summary", meal_summary)




diet_lence_instance = Dietlens("aravind",22,85,175,"male")

diet_lence_instance.add_food_log(name="puttu",calorie=180,meal_type="break fast")
diet_lence_instance.add_food_log(name="dosa",calorie=210,meal_type="break fast")
diet_lence_instance.add_food_log(name="meals",calorie=220,meal_type="lunc")
diet_lence_instance.add_food_log(name="meals",calorie=220,meal_type="lunc")
diet_lence_instance.add_food_log(name="shake",calorie=180,meal_type="break fast")

diet_lence_instance.list_food_logs()

diet_lence_instance.summary()



#H.w

#expence tracker[name,phone,email,transation:[{},{}],add_transation(),list_transacton(),summary()]


#next topic 
#object oriented programing features (inhertance,polimorphism,encapsulation,abstraction)