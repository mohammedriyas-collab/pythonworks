from mysql import connector

class DbConnect:
      
      def get_connection(self):
            try:
                self.connection = connector.connect(
                user = "root",
                password="Mohammed$12$",
                database="event_db",
                host="localhost"
                )

                return self.connection
            
            except Exception as e:
                 
                 return None
            
class EventCreateListView(DbConnect):
     
    def get(self):
          
        try :
            self.connection=super().get_connection()

            self.cursor = self.connection.cursor()

            query = "select * from event"

            self.cursor.execute(query)

            record = self.cursor.fetchall()

            return record
        
        except Exception as e:
             return []

    def post(self,**kwargs):
         
         try:

            self.connection = super().get_connection()
            self.cursor=self.connection.cursor()

            query = "insert into event(title,venue,date,budget,organizer)values(%s,%s,%s,%s,%s)"
            values= [v for v in kwargs.values()]

            self.cursor.execute(query,values)
            self.connection.commit()

            print("record has been inserted......")

         except Exception as e:

            print(e)


class EventRetrieveUpdateDeleteView(DbConnect):

    def get_object(self,id=None):

        try:

            self.connection = super().get_connection()
            self.cursor =self.connection.cursor()

            query = " select * from event where id = %s"

            value =(id,)

            self.cursor.execute(query,value)

            record= self.cursor.fetchone()

            return record
        except Exception as e:

            return (e)
    def retrieve(self,id=None):

        record = self.get_object(id=id)

        if record!= None:

            print(record)
        else:
            print("no matching record found")

    def delete(self,id=None):

        record= self.get_object(id=id)

        if record != None:

            try:

                self.connection = super().get_connection()
                self.cursor=self.connection.cursor()

                query = "delete from event where id = %s"
                value=(id,)

                self.cursor.execute(query,value)
                self.connection.commit()

                print("reeord has been deleted....")

            except Exception as e:

                print(e)
        else:
            print("no matching record....")
    
    def put(self,id=None,**kwargs):

        record= self.get_object(id=id)


        if record != None:

            try:
                self.connection=super().get_connection()
                self.cursor=self.connection.cursor()

                place_holder =""

                for k in kwargs.keys():

                    place_holder += k +"=%s,"
                
                place_holder=place_holder.rstrip(",")

                query = f"update event set {place_holder} where id =%s"
                values = [v for v in kwargs.values()]    

                values.append(id)

                self.cursor.execute(query,values)
                self.connection.commit()
                print("record has been upadated.....")
            
            except Exception as e:
                print(e)

        else:

            print("no matching record....")




         
         

from datetime import datetime
eventcreatelistview_instance=EventCreateListView()

eventcreatelistview_instance.get()
# eventcreatelistview_instance.post(title="business meetup",venue="kochi hostel",date=datetime.today(),budget=25000,organizer="rac events")
eventcreatelistview_instance.post(title="it fest",venue="tvm hall",date=datetime.today(),budget=40000,organizer="capt events")
# # eventcreatelistview_instance.get() 

# event_r_u_d_v=EventRetrieveUpdateDeleteView() 
# # event_r_u_d_v.retrieve(id=1)
# # event_r_u_d_v.delete(id=1)
# eventcreatelistview_instance.get() 

# # event_r_u_d_v.put(id=2,budget=60000)
 
            
                
       

     



     

  
    



    