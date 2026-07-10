from mysql.connector import connect

class Dbconnect:

    def get_connection(self):
        try:
            
            self.connection =connect(
                host="localhost",
                user="root",
                password="Mohammed$12$",
                database="courier_db"
                )
            return self.connection
        except Exception as e:
            return None
        
class parcelCreate(Dbconnect):

    def get(self):

        try:
            self.connection = super().get_connection()
        
            self.cursor = self.connection.cursor()

            query = "select * from parcel"

            self.cursor.execute(query)
            record = self.cursor.fetchall()
            print(record)
        except Exception as e:
            print(e)

    def post(self,**kwargs):

        try:

            self.connection =super().get_connection()
            self.cursor=self.connection.cursor()

            query="insert into parcel(tracking_no,sender,reciver,status,weight)values(%s,%s,%s,%s,%s)"
            values = [v for v in kwargs.values()]

            self.cursor.execute(query,values)
            self.connection.commit()

            print("records inserted.....")

        except Exception as e:
            print(e)

class parcelRetrieveUpadateDelete(Dbconnect):

    def get_object(self,id=None):

        try:

            self.connection = super().get_connection()
            self.cursor=self.connection.cursor()

            query="slect * from parcel where id =%s"
            values=(id,)
            self.cursor.execute(query,values)
            record =self.cursor.fetchone()
            return record
        except Exception as e:

            return (e)
    def retrieve(self,id=None):
        record= self.get_object(id=id)

        if record != None:

            print(record)
        else:
            print("no matching recor found")

   
        




parcel_instance= parcelCreate()

    
# parcel_instance.get()
# parcel_instance.post(tracking_no="fk14533",sender="rafi",reciver="arjun",status="deliverd",weight=17.8)
parcelr_u_d=parcelRetrieveUpadateDelete()

parcelr_u_d.retrieve(id=2)



        

    
