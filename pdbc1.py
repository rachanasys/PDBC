import pymysql
try:
    con=pymysql.connect(host='localhost',
        user='root',
        password='root@123',
        database='career')
    print('connection established successfully')
except:
    print('some problem occured!')
