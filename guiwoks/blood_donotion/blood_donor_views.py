from mysql import connector

from datetime import datetime

class BloodDonor:

    def  get_object(self,id=None):
        try:
            self.cursor = self.connection.cursor()

            qurey = "select  * from donor where id =%s"

            value=(id,)
            self.cursor.execute(qurey,value)
            record = self.cursor.fetchone()

            return record
        
        except Exception as e:
            return None

    def __init__(self):

        self.connection=connector.connect(
            user="root",
            password="Mohammed$12$",
            database="blood_db",
            host="localhost"
        )

        print("db connection success.... ")
        
    def post(self,**kwargs):

        try:
            
             self.cursor = self.connection.cursor()

             query = "insert into donor (name,blood_group,phone,city,last_donation) value(%s,%s,%s,%s,%s)"

             value = [v for v in kwargs.values()]

             self.cursor.execute(query,value)

             self.connection.commit()

             print("record inserted successfuly....")
        
        except Exception as e:

            print(e)

    def get(self):

        try:
            self.cursor=self.connection.cursor()

            query ="select * from donor "

            self.cursor.execute(query)

            record = self.cursor.fetchall()

            print(record)


        except Exception as e:

            print(e)

    def retrieve(self,id=None):
        try:

            record = self.get_object(id=id)

            if record == None:

                print("no matching record")

            else:



               print(record)

        except Exception as e :
            print(e)

    def delete(self,id=None):

        try:


             record = self.get_object(id=id)

             if record != None:
                 
                 query ="delete from donor where id =%s"

                 self.cursor.execute(query,(id))
                 self.connection.commit()
                 print("record deleted.....")

             else:
                 
                 print("no  matching record found....")

            

        except Exception as e:

            print(e)


    def put(self,id=None,**kwargs):

        try:

            record = self.get_object(id=id)

            if record != None:

                self.cursor = self.connection.cursor()

                place_holder = ""

                for k in kwargs.key():

                    place_holder +=k+"%s,"

                place_holder=place_holder.rstrip(",")


                query = f"update donor set {place_holder} where id = %s"

                value = [v for v in kwargs.values()]

                value.append(id)

                self.cursor.execute(query,value)

                self.connection.commit()

                print("record updated....")


            else:

                print("no match record ")

        except Exception as e:
            print(e)

        











donor_instance = BloodDonor()

# donor_instance.post(name="abin",blood_group="A+",phone=88755566,city="kakkanad",last_donation=datetime.today())
# donor_instance.post(name="vipin",blood_group="O+",phone=89548566,city="akalad",last_donation=datetime.today())
#donor_instance.post(name="aju",blood_group="B+",phone=78548566,city="chirapunji",last_donation=datetime.today())
# donor_instance.get()

# donor_instance.retrieve(id=4)

# donor_instance.delete(id=1)

donor_instance.retrieve(id=4)

donor_instance.put(id=4,blood_group="A+",city="tvm")

# donor_instance.retrieve(id=4)


