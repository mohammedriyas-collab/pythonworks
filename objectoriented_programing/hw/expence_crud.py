"""expence_tracker

add()
list()
retive()
upadat()
destroy()


"""

class ExpenceTracker:

    def __init__(self):
        self.expen_track=[]
    
    def post(self,**kwargs):

        self.expen_track.append(kwargs)

        print("expence..details has been added.....")
    def get(self):

        print(self.expen_track)
    
    def retrive(self,id=None):
        expence = [exp for exp in self.expen_track if exp["id"]==id][0]
        print(expence)
    
    def put(self,id=None,**kwargs):

        expence = [exp for exp in self.expen_track if exp["id"]==id ][0]

        expence.update(kwargs)
        print("expence has been updated......")
    
    def delet(self,id=None):

        expence_del=[exp for exp in self.expen_track if exp["id"]==id][0]

        self.expen_track.remove(expence_del)
        print("expen detail has been deleted........")

    






expence_instance = ExpenceTracker()
expence_instance.post(id=1,date="2/3/2026",title="break fast",item="dosa",amount=95)
expence_instance.post(id=2,date="3/3/2026",title="dinner",item="fridrice",amount=250)
expence_instance.post(id=3,date="2/3/2026",title="lunch",item="biriyani",amount=200)
expence_instance.post(id=4,date="5/3/2026",title="evening",item="mandi",amount=190)
expence_instance.post(id=5,date="6/3/2026",title="lunch",item="meals",amount=110)


expence_instance.retrive(id=5)
expence_instance.put(id=3,date="4/3/2026",amount=190)
expence_instance.put(id=4,item="shavarma",amount=90)

expence_instance.delet(id=5)
expence_instance.get()

