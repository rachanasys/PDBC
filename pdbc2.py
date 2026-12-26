import pymysql
import time
try:
    con=pymysql.connect(
        host="localhost",
        user="root",
        password="root@123",
        database='career'
    )
    print('connection established successfully!')
    time.sleep(4)

    #creating cursor object:
    cursor=con.cursor()
    query='CREATE TABLE if not exists item(item_id int, item_name varchar(20),item_price float)'
    print('creating items table')
    time.sleep(4)
    cursor.execute(query)
    print('table created successfully')

#resource closing
    print('\n closing resources')
    time.sleep(4)
    cursor.close()
    con.close()
    print('resources closed successfully')


except:
    print('some problem occured!')

