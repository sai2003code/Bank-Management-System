'''import mysql.connector as db
conn=db.connect(user='root', password='Sai@9676', host='localhost',database='bank')
print(conn)'''

import pymysql

conn= pymysql.connect(user='root', password='Sai@9676', host='localhost', database='bank')
#print(con)

cur=conn.cursor()

cur.execute('DROP TABLE IF EXISTS transactions')

cur.execute('DROP TABLE IF EXISTS accounts')
cur.execute('DROP TABLE IF EXISTS users')
#for user Table
cur.execute('''
CREATE TABLE users(
userid INT AUTO_INCREMENT PRIMARY KEY,
username VARCHAR(30) UNIQUE,
password VARCHAR(10) NOT NULL);
    ''')

#for accounts
cur.execute('''
CREATE TABLE accounts(
    accountid INT AUTO_INCREMENT PRIMARY KEY,
    userid INT NOT NULL,
    name VARCHAR(30) NOT NULL,
    accountnumber varchar(16) UNIQUE NOT NULL,
    aadharnumber varchar(12),
    phonenumber VARCHAR(10),
    address VARCHAR(30),
    email VARCHAR(20),
    accounttype varchar(20),
    balance DECIMAL(15,2) Default 0.00,
    pin VARCHAR(10) NOT NULL,
    createdate TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(userid) REFERENCES  users(userid)
);

    ''')
#for tranctions
cur.execute('''
CREATE TABLE transactions(
transactionid INT AUTO_INCREMENT PRIMARY KEY,
accountid INT NOT NULL,
transactiontype ENUM('debit','credit') NOT NULL,
amount DECIMAL(15,2) NOT NULL,
transactiondate TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
FOREIGN KEY (accountid) REFERENCES  accounts(accountid)
);

''')



conn.commit()
cur.close()
conn.close()




