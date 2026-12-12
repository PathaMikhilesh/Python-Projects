# what we need to verify the email
# a-z
# 0-9
# .  only once and must have only only 2 or 3 place after the dot
# _  only once
# @  only once


import re

user_email=input("Enter your email: ")

email_con="^[a-z]+[\._]?[a-z 0-9]+[@]\w+[.]\w{2,3}$"

if re.search(email_con, user_email):
    print("Valid email address")
else:
    print("Invalid email address")