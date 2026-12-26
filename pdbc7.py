#Retrieving all the records

import pymysql
import time
try:
    
    con=pymysql.connect(
        host="localhost",
        user='root',
        password='root@123',
        database='career'
    )
    time.sleep(4)
    cur=con.cursor()
    query='SELECT * FROM item;'
    cur.execute(query)
    #con.commit()

    #fetching all the records from the cursor
    records=cur.fetchmany(2)
    #printing all the records
    for row in records:
        #print(row)
        for i in row:
            print(i,end=' ')
        print()
        time.sleep(2)
    print('query executed succesfully')
    time.sleep(4)
    cur.close()
    con.close()

except:
    print('some problem occured!')