"""
lead_crud


add()
list()
retive()
upadat()
destroy()


"""

class leadcrud:

    def __init__(self):
        self.lead=[]

    def post(self,**kwargs):

        self.lead.append(kwargs)

        print("lead details has been added......")
    
    def get(self):
        print(self.lead)

    def retrive(self,id=None):

        lead_detail=[l for l in self.lead if l["id"]==id][0]

        print(lead_detail)

    def put(self,id=None,**kwargs):

        lead_detail =[l for l in self.lead if l["id"]==id][0]

        lead_detail.update(kwargs)

    def delet(self,id=None):
        lead_detail=[l for l in self.lead if l["id"]==id][0]

        self.lead.remove(lead_detail)




lead_instance = leadcrud()

lead_instance.post(id=1,name="shain",contact_info=984563182,course="aq",status="student",source="insta",place="ckm")
lead_instance.post(id=2,name="aby",contact_info=458193147,course="django",status="student",source="friend",place="palakkad")
lead_instance.post(id=3,name="vishnu",contact_info=784593445,course="datascience",status="frelance",source="media",place="thrissur")
lead_instance.post(id=4,name="hafis",contact_info=58466112,course="bba",status="working",source="insta",place="calicut")
lead_instance.post(id=5,name="rifan",contact_info=875656441,course="php",status="student",source="telecom",place="irutty")

lead_instance.retrive(id=2)
lead_instance.put(id=4,course="java",status="student")
lead_instance.delet(id=3)
lead_instance.get()
