import pymongo
from pymongo import MongoClient


#Step 1:Establish a connection to the MongoDB 
client = MongoClient("mongodb://localhost:27017/")
print ("Connected to MongoDB successfully!")

# #Step 2 :List the Avaliable Databases
# databases = client.list_database_names()
# print("Available Databases:",databases)

# #Step 3: Select or Create a database (SQLAuthority)
# db = client["SQLAuthority"]
# print(f"Using Database: {db.name}")

# # Step 4: List the available collections in the database
# collection = db.list_collection_names()
# print("Available Collections:",collection)

# # Step 5: Select or Create a collection (employee)
# collection = db["employees"]
# print(f"Using Collection: {collection.name}")

#Step 2: Databases and COllections 
db= client ["SQLAuthority"]
collection = db["employees"]    
print(f"Using Database: {db.name} and Collection: {collection.name}")

# #Step 3: Create - Insert a Document
# employees_data = [
#     {"name": "Alice", "department": "HR", "salary": 60000, "join_date": "2020-01-15"},
#     {"name": "Bob", "department": "Finance", "salary": 75000, "join_date": "2019-03-10"},
#     {"name": "Charlie", "department": "IT", "salary": 90000, "join_date": "2021-07-22"},
# ]
# collection.insert_many(employees_data)
# print("Documents inserted successfully!")

# # Step 4: Read - Retrieve Documents
# print("\nEmployee Records:")
# for emp in collection.find():
#     print(emp)

# #Step 5 : Update - Modify a Document
# query = {"name": "Alice"}    
# new_values = {"$set": {"salary": 65000}}
# collection.update_one(query, new_values)
# print("Document updated successfully!") 

#Verify the update
# updated_employees = collection.find_one({"name": "Alice"})
# print("\nUpdated Employee Records:",updated_employees)

#Query 4: Find employees who joined after 2020-01-01
# date_filtered_employees = collection.find({"join_date": {"$gt": "2020-01-01"}})
# print("\nEmployees who joined after 2020-01-01:")
# for emp in date_filtered_employees:
#     print(emp) 

#Query 5: Find employees From IT or HR department
# department_filter_employees =  collection.find({"department": {"$in": ["IT", "HR"]}})
# print("\nEmployees from IT or HR department:")
# for emp in department_filter_employees:
#     print(emp)

#Query 6: Find employees sorting by salary in descending order
sorted_employees = collection.find().sort("salary", pymongo.DESCENDING)
print("\nEmployees sorted by salary in descending order:")
for emp in sorted_employees:
    print(emp) 



