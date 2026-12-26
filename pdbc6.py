#Retrieving only 1 record based on id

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
    #accepting item-id from the user
    id=int(input('Enter itemid: '))
    query='SELECT * FROM item where item_id=%d;'
    cur.execute(query%(id))
    #con.commit()

    #fetching all the records from the cursor
    records=cur.fetchall()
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