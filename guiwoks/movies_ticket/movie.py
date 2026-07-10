from  mysql.connector import connect
# from datetime import datetime

class Dbconnect:

    def get_connection(self):
        try:
            self.connection=connect(
            user="root",
            password="Mohammed$12$",
            database="movie_booking_db1",
            host="localhost"

            )

            return self.connection
        except Exception as e:

            return None
        
class MovieBookingManager(Dbconnect):

    def get(self):

        try:
            self.connection=super().get_connection()
            self.cursor = self.connection.cursor()

            query ="select * from movie_booking"

            self.cursor.execute(query)
            
            record=self.cursor.fetchall()
            return record

        except Exception as e:

            return []

    def post(self,**kwargs):
        try:
            self.connection=super().get_connection()
            self.cursor=self.connection.cursor()

            query="insert into movie_booking(movie_name,screen_no,show_time,seat_type,ticket_price,booking_date)values(%s,%s,%s,%s,%s,%s)"
            values =[v for v in kwargs.values()]

            self.cursor.execute(query,values)
            self.connection.commit()
            print("record inserted successfully...")

        except Exception as e:
            print(e)

class MOvieRetriveUpdateDeleteView(Dbconnect):

    def get_object(self,id=None):

        try:

            self.connection=super().get_connection()
            self.cursor =self. connection.cursor()

            query = "select * from movie_booking where id =%s"
            values=(id,)

            self.cursor.execute(query,values)

            record= self.cursor.fetchone()
            print(record)

            return record
        except Exception as e:
            print(e)

    def retrieve(self,id=None):
        try:

            record=self.get_object(id=id)

            if record != None:

                print(record)
            else:

                print("no matching record found.....")
        except Exception as e:
            print(e)

    def delete(self,id=None):

        record= self.get_object(id=id)

        if record != None:
            try:
                self.connection=super().get_connection()
                self.cursor=self.connection.cursor()

                query= " delete from movie_booking where id = %s"
                value=(id,)

                self.cursor.execute(query,value)
                self.connection.commit()

                print("recor has been deleted....")

            except Exception as e:

                print(e)
        else:

            print("no matching record.....")

    def put(self,id=None,**kwargs):

        record = self.get_object(id=id)

        if record != None :

            try :
                self.connection =super().get_connection()
                self.cursor=self.connection.cursor()

                place_holder =""

                for k in kwargs.keys():

                    place_holder += k + "=%s,"

                place_holder = place_holder.rstrip(",")

                query = f"update movie_booking set{place_holder} where id =%s"
                values=[v for v in kwargs]

                self.cursor.execute(query,values)
                self.connection.commit()

                print("record has been updated ....")

            except Exception as e:
                print(e)
        else:

            print("no matching record....")



# Movie_c_l_instance=MovieBookingManager()

# # # # Movie_c_l_instance.get()   
# # # Movie_c_l_instance.post(movie_name="kgf",screen_no="2",show_time=datetime.today(),seat_type="gold",ticket_price=150,booking_date=datetime.today())
# # Movie_c_l_instance.post(movie_name="bahubali",screen_no="4",show_time=datetime.today(),seat_type="gold",ticket_price=200,booking_date=datetime.today())
# Movie_c_l_instance.get()
# movie_r_u_d_instance=MOvieRetriveUpdateDeleteView()

# movie_r_u_d_instance.retrieve(id=1)
# movie_r_u_d_instance.delete(id=3)
# movie_r_u_d_instance.put(id=2,movie_name="rrr",seat_type="gold",ticket_price=250)



    