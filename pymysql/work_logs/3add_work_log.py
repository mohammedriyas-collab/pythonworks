from mysql.connector import connect

connection=connect(
    host="localhost",
    user="root",
    password="Mohammed$12$",
    database="trainer_log_db"
    
)


cursor = connection.cursor()

query ="insert into work_log (batch,topic,trainer) values(%s,%s,%s)"

values =("pydjango april","python-mysql","sajay")

cursor.execute(query,values)

connection.commit()   # commit for insert values in db

print("record inserted")