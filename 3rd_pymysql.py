import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Secret",
)

mycursor = mydb.cursor()
mycursor.execute("USE LanoiraInPython")
# sql = "INSERT INTO customers (name, address) VALUES (%s, %s)"
# val = ("Cartethyia", "Black Shores")

# mycursor.execute("SELECT name, address FROM customers")
# myresult = mycursor.fetchall()
# for row in myresult:
#     print(row)

# sql = "SELECT * FROM customers WHERE address = %s"
# adr = ("Black Shores", )
# mycursor.execute(sql, adr)
# myresult = mycursor.fetchall()
# for row in myresult:
#     print(row)

# sql = "SELECT * FROM customers ORDER BY name"
# mycursor.execute(sql)
# myresult = mycursor.fetchall()
# for row in myresult:
#     print(row)

# sql = "DELETE FROM customers WHERE address = 'oo'"
# mycursor.execute(sql)
# mydb.commit()
# print(mycursor.rowcount, "record(s) deleted.")

# sql = "UPDATE customers SET address = 'Ragunna' WHERE address = 'House2'"
# mycursor.execute(sql)
# mydb.commit()
# print(mycursor.rowcount, "record(s) affected")

mycursor.execute("SELECT * FROM customers LIMIT 2 OFFSET 1")
myresult = mycursor.fetchall()
for row in myresult:
    print(row)