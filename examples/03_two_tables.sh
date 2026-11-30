#!/bin/bash
# two or more CSV files example

# Read files and import data into tables
python3 ../csvql.py --verbose import shops.csv shop
python3 ../csvql.py --verbose import products.csv product

# Print table names
python3 ../csvql.py tables

# Describe tables
python3 ../csvql.py desc shop product

# Query and show results
python3 ../csvql.py query "select s.name as shop,
                    p.name as product,
                    p.price
               from shop s,
                    product p
              where s.id = p.shop_id
           order by p.price desc"

# Drop tables
python3 ../csvql.py drop shop product
