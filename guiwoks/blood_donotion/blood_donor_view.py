from mysql import connector

from datetime import datetime


class BloodDonor:


    def get_object(self,id=None):

        try:

            self.cursor = self.connecton.cursor()

            query = "select * from donor where id = %s"

            values = (id,)

            self.cursor.execute(query,values)

            record = self.cursor.fetchone()

            return record
        
        except Exception as e:

            return None

    def __init__(self):

        self.connecton=connector.connect(
            user="root",
            password="Mohammed$12$",
            database="blood_db",
            host="localhost"
        )

        print("db connection success...")
    
    def post(self,**kwargs):
        try:
            self.cursor = self.connecton.cursor()
            query="insert into donor (name,blood_group,phone,city,last_donation) values(%s,%s,%s,%s,%s)"
            values = [v for v in kwargs.values()]
            self.cursor.execute(query,values)
            self.connecton.commit()

            print("record inserted successfully....")

        except Exception as e:

            print(e)    


    def get(self):

        try:

            self.cursor = self.connecton.cursor()

            query = "select * from donor "

            self.cursor.execute(query)

            records = self.cursor.fetchall()

            return records

        except Exception as e:

            return(e)
        

    def retrieve(self,id=None):

        try:

            record = self.get_object(id=id)

            if record == None:
                print("no matching record")
            
            else:
                print(record)

        except Exception as e:

            print(e)


    def delete(self,id=None):

        try:

            record = self.get_object(id=id)

            if record !=None:

                query = "delete from donor where id =%s"

                self.cursor.execute(query,(id,))

                self.connecton.commit()

                print("record deleted....")

            else:

                print("no matching record found ")

        except Exception as e:

            print(e)


    
    def put(self,id=None,**kwargs):

        try:

            record = self.get_object(id=id)

            if record!=None:

                self.cursor = self.connecton.cursor()

                place_holder = ""

                for k in kwargs.keys():

                    place_holder +=k+"= %s ,"

                place_holder = place_holder.rstrip(",")

               

                query = f"update donor set {place_holder} where id = %s"

                values = [v for v in kwargs.values()]

                values.append(id)

                self.cursor.execute(query,values)

                self.connecton.commit()

                print("record updated ....")

            else:

                print("no matching record")

        except Exception as e:

            print(e)
        



donor_instance = BloodDonor()

# donor_instance.post(name="vipin",blood_group="B+",phone="345679",city="Thrissur",last_donation=datetime.today())

# donor_instance.get()

# donor_instance.retrieve(id=3)

# donor_instance.delete(id=1)
donor_instance.retrieve(id=7)
donor_instance.put(id=7,blood_group="A+",city="tvm")

donor_instance.retrieve(id=7)

