#inserting single record into item table
import pymysql
import time

try:
    con=pymysql.connect(
        host="localhost",
        user="root",
        password="root@123",
        database="career"
    )
    print('connection established successfully')
    time.sleep(5)
    cursor=con.cursor()
    query='insert into item values (1,"Book",35);'
    cursor.execute(query)
    con.commit()
    print('query executed successfully')


    cursor.close()
    con.close()
except:
    print('some problem occured!!')