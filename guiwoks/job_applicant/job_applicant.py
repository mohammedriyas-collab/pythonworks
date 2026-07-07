from mysql import connector

class JobApplicant :

    def get_object(self,id=None):

        try:

            self.cursor=self.connection.cursor()

            query ="select * from applicant where id=%s"

            value=(id,)

            self.cursor.execute(query,value)

            record = self.cursor.fetchone()

            return  record
        
        except Exception as e:

            return None

    def __init__(self):
        
        self.connection=connector.connect(
            user="root",
            password="Mohammed$12$",
            database="recruitment_db",
            host="localhost"
        )
        print("db connetion success.....")

    def post(self,**kwargs):
        try:
            self.cursor =self.connection.cursor()

            query = "insert into applicant(name,email,position,experience,status)values(%s,%s,%s,%s,%s)"

            value =[v for v in kwargs.values()]

            self.cursor.execute(query,value)

            self.connection.commit()

            print("record inserted successfully......")

        except Exception as e:

            print(e)

    def get(self):
            
        try:    

            self.cursor=self.connection.cursor()

            query="select * from applicant"

            self.cursor.execute(query)

            record = self.cursor.fetchall()

            print(record)

        except Exception as e:

            print(e)

    def retrieve(self,id=None):

        try:

            record = self.get_object(id=id)

            if record == None:

                print("no matching records...")
            
            else:

                print(record)
        
        except Exception as e:
            print(e)

    def delete(self,id=None):

        try:
            
            record = self.get_object(id=id)

            if record != None:

                query = "delete from applicant where id =%s"
                value =(id,)

                self.cursor.execute(query,value)
                self.connection.commit

                print("record deleted successfully....")

            else:

                print("no matching record found....")

        except  Exception as e:

            print(e)

    def put(self,id=None,**kwargs):

        try:

            record = self.get_object(id=id)

            if record != None:

                self.cursor = self.connection.cursor()

                place_holder = ""

                for k in kwargs.keys():

                    place_holder +=k+"=%s,"

                place_holder=place_holder.rstrip(",")

                query = f"update applicant set {place_holder}where id =%s"

                value = [v for v in kwargs.values()]
                value.append(id)

                self.cursor.execute(query,value)
                self.connection.commit()

                print("record updated.....")

            else:

                print("no match record")


        except Exception as e:
            print(e)


              







             

        

        


job_instance =JobApplicant()

# job_instance.post(name="Ahmed",email="ahmed45@gmail.com",position="sales",experience=3,status="accepted")
# job_instance.post(name="Arjun",email="arjun23@gmail.com",position="Accounts",experience=4,status="rejected")
# job_instance.post(name="abin",email="abin12@gmail.com",position="manager",experience=4,status="pending")


# job_instance.get()

# job_instance.retrieve(id=4)
# job_instance.retrieve(id=2)

# job_instance.delete(id=3)
# job_instance.delete(id=6)
# job_instance.get()


# job_instance.put(id=2,position="accouts manager",status="accepted")
job_instance.retrieve(id=2)



