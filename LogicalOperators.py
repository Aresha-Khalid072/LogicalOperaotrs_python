# or at least one condition must be true
temp=25
is_raining=False
if temp>35 or temp<0 or is_raining:
    print("Outdoor event is cancelled")
else:
    print("Outdoor event is still scheduled")

# and both conditions must be true
# not inverts the condition
temp=38
is_sunny=False
if temp>=25 and is_sunny:
    print("It is hot Outside")
elif temp<=0 and is_sunny:
    print("it is cold outside")
elif temp>=28  and not is_sunny:
    print("it is warm outside")



# Conditional expressions
# X if condition else Y
# One line shortcut for if else statement  ternary operator

num=5
print("Positive" if num>5 else "Negative")
result=("Even" if num%2==0 else "Odd")
print(result)

a=6
b=7
max_num= a if a>b else b
print(max_num)
min_num=a if a<b else b
print(min_num)
age=25
status="Adult" if age>=25 else "Child"
print(status)
temperature=30
weather="HOT" if temperature>20 else "COLD"
print(weather)
user_role="Admin"
access_level="Full Access" if user_role=="Admin" else "Access Limited"
print(access_level)