
from mysql.connector import connect

# step 1  establish connection

connection =connect(

    host="localhost",
    user="root",
    password="Mohammed$12$",
    database="trainer_log_db"

)

print(connection)

