# Check whether a number is prime
# num:-7
num = 7
if num % 2==0:
    print("not prime")
else:
    print("prime") 


#Find the first non-repeating character in a string using a dictionary.  
s = "swiss"
def repeating(s):
    d = {}
    for item in s:
        d[item]=d.get(item,0)+1
    for item in s:    
        if d[item]==1:
            return item
print("first non-repeating character:",repeating(s)) 

#Find the two most frequently occurring elements in a list.
numbers = [1, 2, 3, 2, 4, 1, 2, 3, 3, 3]
def frequent(numbers):
    d = {}
    for item in numbers:
        d[item]=d.get(item,0)+1
        sorted_items = sorted(d, key=d.get, reverse=True)
    return sorted_items[:2]
print("two most frequently occurring elements:",frequent(numbers))  

#Find all pairs in a list whose sum equals the target.
numbers = [2, 7, 11, 15, 3, 6]
target = 9
def find_pairs(numbers,target):
    seen = {}
    result = []
    for i,j in enumerate(numbers):
        complement = target-j 
        if complement in seen:
            result.append((complement,j))
        seen[j]=i

    return result    
print(find_pairs(numbers,target)) 

#Move all zeros to the end without changing the order of other elements.
numbers = [0, 1, 0, 3, 12, 0, 5]
result = []
for i in numbers:
    if i!=0:
        result.append(i)
s = numbers.count(0)
result.extend([0]*s)
print(result) 

#Compress a string by counting consecutive repeated characters.
s = "aaabbccccdaa"
result = ""
count = 1

for i in range(len(s)-1):
    if s[i] == s[i+1]:
        count += 1
    else:
        result += s[i] + str(count)
        count = 1

result += s[-1] + str(count)

print(result)

#compress a string
s = "a3b2c4d1a2"
result = ""
for i in range(0,len(s),2):
    d = s[i]
    count = int(s[i+1])
    result += d*count
print(result)  

#Find repeating numbers in a list.
numbers = [4,4,5,1,4,2,5,7,2,5]
seen = []
for item in numbers:
    if numbers.count(item)>1 and item not in seen:
        seen.append(item)
print(seen)  


#Find unique numbers in a list.
numbers = [4,4,5,1,4,2,5,7,2,5]
seen = []
for item in numbers:
    if numbers.count(item)==1:
        seen.append(item)
print(seen)

#Reverse of a list
numbers = [4,4,5,1,4,2,5,7,2,5]
seen = []
for i in range(len(numbers)-1,-1,-1):
    seen.append(numbers[i])
print(seen)

# #Ipaddress
# ipaddress = input("enter ip address:")
# ip = ipaddress.split(".")
# if len(ip)!=4:
#     print("invalid address")
# else:
#     valid = True
#     for item in ip:
#         if not item.isdigit():
#             valid = False
#             break

#         num = int(item)
#         if num <0 or num >255:
#             valid = False
#     if not valid:
#         print("invalid ipaddress")
#     else:
#         first = int(ip[0])
#         if 1<first<126:
#             print("valid ip")
#             print("belongs to class A")  
#         else:
#             print("valid ip") 

#             print("reserved")      


#Find the missing number in a list using mathematical logic. 
numbers = [1,2,3,4,5,6,8]
n = len(numbers)
f = n*(n+1)//2
t = sum(numbers)
expected = f -t
print(expected)

#Find the missing number in a list using mathematical logic. 
numbers = [1, 2, 3, 4, 6, 7, 8]

n = len(numbers) + 1

f = n * (n + 1) // 2

t = sum(numbers)

expected = f - t

print("Missing number:", expected)

#String-based questions
#1. Reverse a string without using slicing.
string = "keerthi"
reverse = ""
for item in string:
    reverse = item +reverse
print("Reverse of a string", reverse)    
# 2. Find the first non-repeating character in a string using a dictionary.
string = "welcomeKwelcome"
def nonrepeating(string):
    d = {}
    for item in string:
        d[item]=d.get(item,0)+1
    for item in string:
        if d[item]==1:
            return item
print(nonrepeating(string))            

# 3. Check whether two strings are anagrams.
s = "eat"
s1 ="ate"
if sorted(s)==sorted(s1):
    print("ana")
else:
    print("no")    
# 4. Find the maximum occurring character in a string.
string = "welcomewwee"

def max_occurring(string):
    d = {}

    for item in string:
        d[item] = d.get(item, 0) + 1

    max_char = max(d, key=d.get)

    return max_char, d[max_char]


print("Maximum occurring character:", max_occurring(string)[0])
print("Frequency:", max_occurring(string)[1])


# 5. Compress a string by counting consecutive repeated characters.
string = "a3b2c4d1a2"
result = ""
for i in range(0,len(string),2):
    s = string[i]
    c = int(string[i+1])
    result += s*c
print(result)    


#print a program
a = [1,2,3]
b = [1,2,3]
print(a == b)


a = [1, 2, 3]
b = a
b.append(4)
print(b)

a = [[1, 2], [3, 4]]
b = a.copy()
b[0].append(5)
print(a)
print(b)

import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
b[0].append(5)
print(a)
print(b)

#longest substringpalindrome
def substringpalindrome(s):
    longest = ""
    for i in range(len(s)):
        for j in range(i,len(s)):
            subs = s[i:j+1]
            if subs == subs[::-1]:
                if len(subs) > len(longest):
                    longest = subs
    return longest
s = "hallisannasmith"
print(substringpalindrome(s))  

#find duplicate
list = [1,3,2,2]
result = []
for i in list:
    if list.count(i)>1 and i not in result:
        result.append(i)
print(result)  






    
