#inserting multiple records into 'item' table
import pymysql
import time

try:
    con=pymysql.connect(
        host='localhost',
        user='root',
        password='root@123',
        database='career'
    )
    print('connection established successfully')
    time.sleep(4)
    cur=con.cursor()
    query='insert into item values (%s,%s,%s)'
    records=[(1,'monitor',12300),(2,'printer',6800),(3,'scanner',5400),(4,'cpu',23600)]
    cur.executemany(query,records)
    con.commit()
    print('records inserted successfully')

    #closing resources
    cur.close()
    con.close()
except:
    print('some problem occured')
