"""
Filename:           sqlLib.py
Coded By:           Neha Manoj
Date Submitted:     12/3/2026
Description:        
"""

import sqlite3
from sqlite3 import Error


#-------------------------------

def create_connection(db):
    """Create a connection to your SQLite database
        Args:
            db = database filename
        Returns: 
            connection object or None (if unable to connect) 
    """

    try:
        conn = sqlite3.connect(db)      #create connection & return
        print("Database connection established")
        return conn
    except Error as e:                  #If error, print
        print(e)

    return None


#-------------------------------

def select_orderItems(conn):
    """Query: prod_id, quantity, item_price, calculated tax price from Order Items
    
       Args: 
            conn = connection object
       Returns:
            queried data 
    """
    cur = conn.cursor()     #create cursor to store result
                            #allows you to move through the result set by row
    cur.execute('''SELECT prod_id, quantity, item_price, quantity * item_price * 1.07
                   AS 'taxed_price(%)' FROM OrderItems WHERE order_num = 20006;''')

    rows = cur.fetchall()   #fetches all rows of query and returns a list of tuples

    cur.close()
    return(rows)


#-------------------------------

def insert_product(conn, product):
    """ Add a product to the product table
        Args:
            conn = connection object for SQL database
            product = a list containing the prod. info for insertion into table products
        Returns:
            rowID of last succesful insert
    """

    sql = '''INSERT INTO Proudcts(prod_id, vend_id, prod_name, prod_price, 
             prod_desc) VALUES(?,?,?,?,?)'''
    cur = conn.cursor()
    cur.execute(sql, product)
    conn.commit()                   #commit table updates to finalize them
    cur.close()
    return cur.lastrowid


#-------------------------------

def select_products(conn):
    """Query: prod_id, vendor, name, price, description FROM products
       Args: 
            conn = connection object
       Returns:
            the queried data
    """
    cur = conn.cursor()
    cur.execute("SELECT * FROM Products;")

    rows = cur.fetchall()   #fetches all and returns list of tuples

    cur.close()
    return(rows)