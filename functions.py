# """Write a function to find the factorial of a number.
# Write a function to reverse a string.
# Write a function to check if a string is a palindrome.
# Write a recursive Fibonacci function.
# Write a function to find the largest element in a list.
# Write a function to remove duplicates from a list.
# Write a function to count vowels in a string.
# Write a function to check if a number is prime.
# Write a function to calculate the sum of digits of a number.
# Write a function that swaps two numbers."""

# #reverse of a string
# def reverse(s):
#     s1 = ""
#     for i in s:
#         s1 = i +s1
#     return s1
# s = "keerthi"        
# print(reverse(s))

# #palindrome
# def palin(s):
#     s1 = ""
#     for i in s:
#         s1 = i +s1
#     return s1
# s = "madam"
# if s[0::] == s[::-1]:
#     print("palin")
# else:
#     print("not palin")    

 
# def max(largest):
#     x = 0
#     for i in largest:
#         if x <= i:
#             largest =i
#             return x        
# largest1 = [20,10,30,80,17]
# k = max(largest1)
# print(k) 

# def duplicates(l):
#     l1 = []
#     for i in l:
#         if i not in l1:
#             l1.append(i)
#     return l1
# k = [2,5,2,4,5,2]  
# print(duplicates(k)) 

def sum(l):
    res = 0
    for i in l:
        res+=i
    return res
k = [10,52,10,20]
print(sum(k)) 

def listofkey(s,k):
    d = dict(zip(s,k))
    return d
s = ["a", "b", "c"]
k = [1, 2, 3]
print(listofkey(s,k))

def update(d1,d2):
    x = d1.update(d2)
    return x
d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}
print(update(d1,d2))

def merge(a,b):
    x = a|b
    return x
a = {"name":"kee", "name":"anbu"}
b = {"na":"sa", "me":"an"}
print(merge(a,b))    


import re

email = "test@gmail.com"

pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

if re.fullmatch(pattern, email):
    print("Valid email")
else:
    print("Invalid email")

import re

text = "I have 10 apples and 25 oranges"

numbers = re.findall(r"\d+", text)

print(numbers)

import re

text = "Python is difficult"

result = re.sub(r"difficult", "easy", text)

print(result)

import re

text = "My numbers are 123 and 456"

result = re.sub(r"\d+", "X", text)

print(result)












