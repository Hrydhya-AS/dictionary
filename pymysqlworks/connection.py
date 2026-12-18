import pymysql
mydb=pymysql.connect(
    host='localhost',
    user='root',
    password="hrydhya906116",
    db="sample")
print(mydb)
print("done")


mycursor = mydb.cursor()

#create database
'''mycursor.execute("CREATE DATABASE sample")
print("database 'sample' created successfully.")'''

#show database
'''mycursor.execute("SHOW DATABASES")
print("available databases:")
for db in mycursor:
    print(db)'''

#create table
'''mycursor.execute("CREATE TABLE customers(name VARCHAR(30),address VARCHAR(50))")
print("done")'''

#show table
'''mycursor.execute("SHOW TABLES")
print ("tables in 'sample':")
for table in mycursor :
    print(table)'''

#inset queries
'''insert_query ="INSERT INTO customers(name,address)VALUES(%s,%s)"
data=("john","kochi21")
mycursor.execute(insert_query,data)
mydb.commit()
print(mycursor.rowcount,"record inserted.")'''

#show the entire table rows..etc
'''
mycursor.execute("SELECT * FROM customers")
result=mycursor.fetchall()
print("customers table")
for row in result:
    print(row)'''

#insert multiple queries
insert_query = "INSERT INTO customers(name,address)VALUES(%s,%s)"
records=[('peter','thrissur'),('mariya','aluva'),('yash','malappuram'),('neeraj','kalady'),('yamuna','kotayam'),('iva','kottayam')]
mycursor.executemany(insert_query,records)
mydb.commit()
print(mycursor.rowcount,"record inserted.")
