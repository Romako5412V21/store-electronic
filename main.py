import sqlite3
con = sqlite3.connect(store.db)
cursor = con.cursore()

cursor.execute(""" CREATE TABLE products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL)
""");
cursor.execute(""" CREATE TABLE customers ( 
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL, 
    last_name TEXT NOT NULL, 
    email TEXT NOT NULL UNIQUE )
""");

cursor.execute(""" CREATE TABLE orders ( 
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL, 
    product_id INTEGER NOT NULL, 
    quantity INTEGER NOT NULL, 
    order_date DATE NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id), 
    FOREIGN KEY (product_id) REFERENCES products(product_id)) 
""" );

while True:
  print("1.Додавання продуктів")
  print("2.Додавання клієнтів")
  print("3.Замовлення товарів:")
  print("4.Сумарний обсяг продажів:")
  print("5.Кількість замовлень на кожного клієнта:")
  print("6.Середній чек замовлення:")
  print("7.Найбільш популярна категорія товарів:")
  print("8.Загальна кількість товарів кожної категорії:")
  print("9.Кількість замовлень кожного клієнта")
  print("10.середній чек:")
  print("11.найпопулярніша категорія:")
  print("12.кількість товарів по категорії:")
  print("13.Вийти:")


  choice = input("оберіть пункт:")
  if choice == "1":
    name = input("Введіть назву товара")
    category = input("Введіть категорію товара")
    price = input("Введіть ціну товара")
    cursor.execute("INSERT INTO prodacts(name ,category,price)VALUES(?,?,?)",(name,category,price))
    cursor.commit()
    
  if choice == "2":
    name = input("введіть імя")
    lastname = input("Введіть Прізвище")
    email = input("введіть імейл")
    cursor.execute("INSERT INTO prodacts(name ,lastname,email)VALUES(?,?,?)",(name,lastname,email))
    cursor.commit()
  if choice == "3":
    customer_id = input("введіть айді")
    product_id  = input("Введіть айді продавця")
    quantity = input("введіть кількість продуктів")
    cursor.execute("INSERT INTO prodacts(customer_id ,product_id,quantity)VALUES(?,?,?)",(customer_id,last,product_id,quantity))
    cursor.commit()
  if choice == "4":
    cursor.execute("SELECT * FROM products")
    for prodact in cursor.fetchall():
      print(product)
  if choice == "5":
    cursor.execute("SELECT * FROM customers")
    for customers in cursor.fetchall():
      print(customers)
  if choice == "6":
    cursor.execute("SELECT * FROM orders")
    for orders in cursor.fetchall():
      print(orders)
  if choice == "7":
    cursor.execute("UPDATA products SET price  = price * 1.1 WHERE category = 'smartphons'")
    safe = input("Зберегти  зміни?(так/ні):")

    if safe.lower() == "так":
      con.commit()
    else:
      con.rolback()
  if choice == "8":
    cursor.execute(""" SELECT SUM(products.price *orders.quantity)
                   FROM orders
                   INNER JOIN products
                   ON orders.product_id = products.product_id""")
    total = cursor.fetchone()[0]
  if choice == "9":
    cursor.execute("""SELECT customers.first.name,customers.last_name,COUNT(orders.order_id)
                   FROM customers
                   INNER JOIN orders
                   ON customers.customer_id = orders.customer_id
                   GROUP BY customers.customer_id""")
    result = cursor.fetchall()

    for i in result:
      print(f"{i[0]} {1[1]} - {i[2]} замовлень")
      
  if choice == "10":
    cursor.execute("""SELECT AVG(products.price * orders.quantity
                   FROM orders
                   INNER JOIN products
                   ON ordes.product_id = products.product_id""")
    check = cursor.fechall()[0]

  if choice == "11":
    cursor.executu(""" SELECT products.category, COUNT(*)
                 FROM orders
                 INNER JOIN products
                 ON orders.product_id = producta.product_id
                 GROUP BY products.category
                 ORDER BY COUNT(*) DESC
                 LIMIT 1""")
    category = cursor.fechone()[0]
    print(category)
  if choise == "12":
    corsor.execute(""" SELECT category,COUNT(*)
                 FROM products
                 GROUP BY category""")
    result = cursor.fechall()[0]
    print(result)

  if choice == "13":
    break 

con.close()
