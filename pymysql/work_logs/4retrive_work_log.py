
from mysql.connector import connect


connection = connect(
    host="localhost",
    user="root",
    password="Mohammed$12$",
    database="trainer_log_db"
    


)

cursor = connection.cursor()

query = "select * from work_log wher id =%s"

cursor.execute(query,(1,))

record = cursor.fetchone

print(record)

