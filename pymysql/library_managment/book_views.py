

from mysql.connector import connect

class book:
    
    def __init__(self):
        
     self.connection= connect(
     host="localhost",
     user="root",
     password="Mohammed$12$",
     database="library_db"
     )

    def get(self):
       
       self.cursor = self.connection.cursor()

       query = "select * from book " 

       self.cursor.execute(query) 

       records = self.cursor.fetchall()

       print(records)
    
    def post(self,**kwargs):
       
       print(kwargs)
       self.cursor=self.connection.cursor()

       query = "insert into book(title,author,genre,isbn,price,added_on) values(%s,%s,%s,%s,%s,%s)"
       values= [v for v in kwargs.values()]
       self.cursor.execute(query,values)
       self.connection.commit()
       print("record inserted")

    def retrieve(self,id=None):
       self.cursor = self.connection.cursor()
       query = "select * from  book where id =%s"

       values =(id,)
       self.cursor.execute(query,values)

       record = self.cursor.fetchone()

       print(record)

    def delete(self,id=None):
          
        query ="delete from book where id =%s"
        value =(id,)

        self.cursor = self.connection.cursor()

        self.cursor.execute(query,value)

        self.connection.commit()

        print("record deleted")

    def put(self,id=None,**kwargs):
       
        self.cursor = self.connection.cursor()

        place_holder =""

        for k in kwargs.keys():
          
          place_holder += k+"=%s"
        
        place_holder =place_holder.rstrip(",")
        
        query = f"update transaction set {place_holder} where id = %s"

        values = [v for v in kwargs.values()]

        values.append(id)

        self.cursor.execute(query,values)

        self.connection.commit()

        print("record inserted")

       




book_instance = book()

book_instance.get()

