from mysql.connector import connect

connection=connect(
    host="localhost",
    user="root",
    password="Mohammed$12$",
    database="trainer_log_db"
    
)
#print(connection)

#  step 2 create  cursor object  

cursor= connection.cursor() # cursor is used to instarct python and mysqul(it fetche and retrive data )

# step 3 query 

query = "select * from  work_log"

# step 4 execute query 

cursor.execute(query)

row=cursor.fetchall()

print(row)