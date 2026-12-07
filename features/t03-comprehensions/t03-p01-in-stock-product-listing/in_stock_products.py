# Problem 3.1 - In-Stock Product Listing (Easy)
#
# What we have to do:
#     An e-commerce storefront must show only the products that are in
#     stock, with their names in UPPER CASE on the banner.
#
#     Use a list comprehension to return the upper-cased names of products
#     whose stock is greater than 0.
#
#     Sample Input : [{"name": "Laptop", "stock": 5},
#                     {"name": "Mouse", "stock": 12},
#                     {"name": "Webcam", "stock": 0}]
#     Sample Output: ['LAPTOP', 'MOUSE']
#
# Hint:
#     - A list comprehension has three parts:
#           [ what_to_keep   for item in items   if condition ]
#     - "what_to_keep" here is product["name"].upper()
#     - "condition" here is product["stock"] > 0

from typing import TypedDict


# The shape of one product record
class Product(TypedDict):
    name: str
    stock: int


def in_stock_names(products: list[Product]) -> list[str]:
    # The same logic written as a normal loop would be:
    #     names = []
    #     for product in products:
    #         if product["stock"] > 0:
    #             names.append(product["name"].upper())
    #
    # The list comprehension below does exactly that in one line
    names = [product["name"].upper() for product in products if product["stock"] > 0]
    return names


# Sample run from the problem statement
products: list[Product] = [
    {"name": "Laptop", "stock": 5},
    {"name": "Mouse", "stock": 12},
    {"name": "Webcam", "stock": 0},
]

print(in_stock_names(products))
