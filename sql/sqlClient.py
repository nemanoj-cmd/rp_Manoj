"""
Filename:           sqlClient.py
Coded By:           Neha Manoj
Date Submitted:     12/3/2026
Description:        
"""

import sqlite3, sqlLib
from sqlite3 import Error

#Client interface for SQLite Database

#---------------------Format OrderItems Result Set---------------------#
def OIresult(rows):
    print("{0:^14} {1:^14} {2:^15} {3:^13}".format
    ("Product ID", "Quantity", "Item Price ($)", "Tax Price ($)"))
    #prints data into a table

    print("{0:14} {1:14} {2:15} {3:13}".format ("-"*14, "-"*14, "-"*14, "-"*13))

    for row in rows:        #extracts the values for printing
        prodID = row[0]
        quant = int(row[1])
        itemPrice = float(row[2])
        taxPrice = float(row[3])

        print("{0:^14} {1:^14} {2:^15} {3:^13}".format
           (prodID, quant, itemPrice, taxPrice))
        #prints data into a table

#---------------------Format OrderItems Result Set---------------------#
def prodInsertInputs():
    """Gather product input data
    Args: none
    Returns:
        list of corresponding product data (pid, vendor, name, price, desc)
    """
    p = []      #list to store product info

    print("Please enter the following information:")
    
    pid = input("Enter the product id: ")
    p.append(pid)
    
    vendor = input("Enter the vendor id (BRS01, BRS02, DLL01, FRB01, JTS01): ")
    p.append(vendor)

    name = input("Enter the product name (255 characters max): ")
    p.append(name)

    price = float(input("Enter the product price: $"))
    p.append(price)

    desc = input("Enter the product description: ")
    p.append(desc)

    return(p)   #return the prod info for SQL INSERT

#---------------------Format product result Set---------------------#
def prodResult(rows):
    print("{0:^13} {1:^13} {2:^20} {3:^15} {4:46}".format
    ("Product ID", "Vendor ID", "Name", "Item Price ($)", "Description"))
    #prints data into a table

    print("{0:13} {1:13} {2:20} {3:15} {4:46}".format ("-"*13, "-"*13, "-"*20, "-"*15, "-"*46))

    for row in rows:        #extracts the values for printing
        prodID = row[0]
        vendID = row[1]
        name = row[2]
        price = float(row[3])
        desc = row[4]

        print("{0:^13} {1:^13} {2:^20} {3:^16.2} {4:<40}".format
           (prodID, vendID, name, price, desc))
        #prints data into a table

#---------------------main() for testing---------------------#
def main():
    database = "tysql_copysqlite"               # database to use

    conn = sqlLib.create_connection(database)   # creates db connection

#--------------------- Test SELECT on OrderItems ---------------------#
    result = sqlLib.select_orderItems(conn)     # Query orderItems
    OIresult(result)                            # format result

#--------------------- Test INSERT Product ---------------------#
    product = prodInsertInputs()                # gather prod info
    rowID = sqlLib.insert_product(conn, product)# insert a new product row

    print(rowID)

#---------------------Test SELECT Product---------------------#
    products = sqlLib.select_products(conn)     # query products
    prodResult(products)                        # format result


if __name__ == '__main__':
    main()