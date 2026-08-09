import mysql.connector
try:
    conn=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah"
    )
except:
    print("Unable to connect the database")
else:
    print("Connection established")
    mycursor=conn.cursor()
    # mycursor.execute("CREATE DATABASE student")
    mycursor.execute("SHOW DATABASES")
    for x in mycursor.fetchall():
        print(x)    
