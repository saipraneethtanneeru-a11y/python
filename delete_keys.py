'''we have the following dict containing details:

user = {"user_name":"sai","password": "test@1234 ","email": "xxx@gmail.com","address": "ABC road,1234","country": "India"}

delete the sensitive information fromm the dict present in a list .
sensitive_info = ["password","address"]

'''
# user = {"user_name":"sai","password": "test@1234 ","email": "xxx@gmail.com","address": "ABC road,1234","country": "India"}
# user.pop("password")
# user.pop("address")
# print(user)

user = {"user_name":"sai","password": "test@1234 ","email": "xxx@gmail.com","address": "ABC road,1234","country": "India"}
sensitive_info = ["password","address","phone"]

for key in sensitive_info:
    if key in user:
        print(f"key:{key}, value: {user[key]} ")
        user.pop(key)
    else:
        print(f"{key} not found in user dict")

# for i in user :
#     if i in sensitive_info:
#         user.pop(i)
#these above three lines of code give error. cause we are trying to change the dict while iterating over it. so we can use above code to avoid this error.

print(user)
