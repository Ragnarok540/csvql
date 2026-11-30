#!/bin/bash
# CSV file custom delimiter example

# Read file and import data into table
python3 ../csvql.py --verbose --delimiter ";" import shops_d.csv shop

# Query table and write file
python3 ../csvql.py --verbose --delimiter "@" export shops3.csv "select * from shop where id % 2 = 0"

# Drop table
python3 ../csvql.py drop shop
