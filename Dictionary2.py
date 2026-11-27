#1.Count the frequency of each character in a string.
string = "automation"
item = {}
for i in string:
    item[i]= item.get(i,0)+1
print(item) 

#2.Extract failed test case IDs from a list of dictionaries.
test_cases = [
    {"test_case_id": "TC001", "status": "Passed"},
    {"test_case_id": "TC002", "status": "Failed"},
    {"test_case_id": "TC003", "status": "Passed"},
    {"test_case_id": "TC004", "status": "Failed"},
    {"test_case_id": "TC005", "status": "Failed"},
    {"test_case_id": "TC006", "status": "Passed"}
]

result = []
for i in test_cases:
    if i["status"]=="Failed":
        result.append(i["test_case_id"])
print(result) 

#3.Find the key with the maximum value without using max().
data = {
    "Python": 85,
    "Java": 72,
    "Selenium": 90,
    "Pytest": 95,
    "API": 80
}
max = 0
result = []
for key,value in data.items():
    if value > max :
        max = value
        result=key
print(result) 

#4.Find the key with the minimum value without using min().
data = {
    "Python": 85,
    "Java": 72,
    "Selenium": 90,
    "Pytest": 95,
    "API": 80
}
min = float('inf')
result = []
for key ,value in data.items():
    if value < min:
        min = value
        result = key
print(result) 

#5.Find the common key-value pairs between two dictionaries.
dict1 = {
    "a": 10,
    "b": 20,
    "c": 30,
    "d": 40
}

dict2 = {
    "a": 10,
    "b": 25,
    "c": 30,
    "e": 50
}
def common(dict1, dict2):
    result = {}
    for key, value in dict1.items():
        if key in dict2 and dict2[key] == value:
            result[key] = value
    return result

print(common(dict1, dict2))

#6.Find duplicate values in a dictionary.
data = {
    "a": 10,
    "b": 20,
    "c": 10,
    "d": 30,
    "e": 20,
    "f": 40,
    "g": 10
}
result = []
dup = []
for key, values in data.items():
    if values in result:
        dup.append(values) 
        
    else:
        result.append(values)   
#print(result) 
print(dup) 

#7.Find unique values in a dictionary.
data = {
    "a": 10,
    "b": 20,
    "c": 10,
    "d": 30,
    "e": 20,
    "f": 40,
    "g": 50
}
result = []
for i,j in data.items():
    if list(data.values()).count(j)==1 :
        result.append(j)
print(result) 

#8.Merge two dictionaries and add values for common keys.
dict1 = {
    "a": 10,
    "b": 20,
    "c": 30
}

dict2 = {
    "a": 5,
    "b": 15,
    "d": 40
}
f = dict1.copy()
for i in dict2:
    f[i]=f.get(i,0)+dict2[i]
print(f) 

#9.Find keys present in the first dictionary but missing in the second.
dict1 = {
    "a": 10,
    "b": 20,
    "c": 30,
    "d": 40,
    "e": 50
}

dict2 = {
    "a": 10,
    "c": 30,
    "e": 50
}

result = []
for key,value in dict1.items():
    if key not in dict2:
        result.append(key)
print(result) 

#10.Reverse a dictionary (swap keys and values).
dict1 = {
    "a": 10,
    "b": 20,
    "c": 30,
    "d": 40,
    "e": 50
}
result = {}
for key,values in dict1.items():
    result[values]=key
print(result)

#16.Convert two lists into a dictionary.
keys = ["a", "b", "c", "d", "e"]

values = [10, 20, 30, 40, 50]
dict2 = dict(zip(keys,values))
print(dict2)

#flatten dictionary
data = {
    "name": "Keerthi",
    "details": {
        "age": 25,
        "city": "Hyderabad"
    },
    "skills": {
        "Python": "Advanced",
        "Selenium": "Intermediate"
    }
}

result = {}

for key, value in data.items():
    if isinstance(value, dict):
        for k, v in value.items():
            result[key] = v
    else:
        result[key] = value

print(result)

#.Find duplicate values and their occurrence counts.
data = {
    "Python": 85,
    "Java": 70,
    "Selenium": 85,
    "Pytest": 90,
    "API": 70,
    "SQL": 85
}


count = {}

for value in data.values():
    count[value] = count.get(value, 0) + 1

for value, occurrence in count.items():
    if occurrence > 1:
        print(value, occurrence)


#bubble sort:
data = {
    "Python": 85,
    "Java": 70,
    "Selenium": 95,
    "Pytest": 60,
    "API": 90
}

items = list(data.items())

for i in range(len(items)):
    for j in range(len(items) - 1 - i):
        if items[j][1]> items[j + 1][1]:
            items[j], items[j + 1] = items[j + 1], items[j]

result = dict(items)

print(result)  

# #Ipaddress
# Validipaddress = input("enter ip address:")
# ipaddress = Validipaddress.split(".")
# if len(ipaddress) !=4:
#     print("invalid ip address")
# else:
#     valid = True
#     for i in ipaddress:
#         if not i.isdigit():
#             valid = False
#             break
#         num = int(i)
#         if num <0 or num > 255:
#             valid = False
#             break
#     if not valid:
#         print("invalid ip address:")
#     else:    
#         k = int(ipaddress[0])
#         if 1 <= k <= 126:
#                 print("valid ip address")
#                 print("ip belongs to class A")
#         elif 126 <= k <= 191: 
#                 print("valid ip address")
#                 print("ip belongs to class B")
#         elif 193 <= k <= 239:
#                 print("valid ip address")
#                 print("ip belongs to class C")
#         elif 240 <= k <= 255:
#                 print("valid ip address")
#                 print("ip belongs to class D") 
#         else:
#             print("Valid IP address format, but reserved first octet")  


#IPADDRESS
# Validip = input("enter ip address:")
# ipaddress = Validip.split(".")
# if len(ipaddress)!=4:
#     print("invalid ip")
# else:
#     valid = True
#     for i in ipaddress:
#         if not i.isdigit():
#             valid = False
#             break
#         num = int(i)
#         if num < 0 or num > 255:
#             valid = False
#             break
#     if not valid:
#         print("invalid ip address")
#     else:
#         k = int(ipaddress[0])
#         if 1<=k<=126:
#             print("valid ip address")
#             print("class A")
#         elif 127<=k<=192:
#             print("valid ip address")
#             print("Class B")
#         elif 193<=k<=234:
#             print("valid ip address")
#             print("class C")
#         elif 234<=k<=255:
#             print("valid ip address")
#             print("Class D") 
#         else:
#             print("valid but reserved")


#Interview questions:
# #1. IPADDRESS:
# Ipaddress = input("enter ipaddress:")
# ip = Ipaddress.split(".")
# if len(ip)!=4:
#     print("invalid ipaddress")
# else:
#     valid=True
#     for i in ip:
#         if not i.isdigit():
#             valid = False
#             break
#         num = int(i)
#         if num <0 or num >255:
#             valid = False
#             break
#     if not valid:
#         print("Invalid Ipaddress")
#     else:
#         k = int(ip[0])
#         if 1<=k<=126:
#                 print("valid ipaddress")
#                 print("belongs to class A")
#         elif 128<=k<=192:
#                 print("valid ipaddress")
#                 print("belongs to class B")
#         elif 193<=k<=223:
#                 print("valid ipaddress")
#                 print("belongs to class C")  
#         elif 224<=k<=255:
#                 print("valid ipaddress")
#                 print("belongs to class D") 
#         else:
#                 print("valid ipaddress")
#                 print("but reserved") 

#2. Find Repeated numbers in a list:
numbers = [10,10,2,3,5,8,2,4,3,5,6,4]
result = []
for item in numbers:
    if numbers.count(item)>1 and item not in result:
        result.append(item)
print("Repeated numbers:",result) 

#3.Find unique numbers in a list.
numbers = [10,10,2,3,5,8,2,4,3,5,6,4]
result = []
for item in numbers:
    if numbers.count(item)==1:
        result.append(item)
print("unique numbers:",result)        

#Reverse of a list
numbers = [10,10,2,3,5,8,2,4,3,5,6,4]
rev = []
for item in numbers:
    rev = [item] +rev
print(rev) 

#First occurrence of a list
numbers = [10,10,2,3,5,8,2,4,3,5,6,4]
def occurrence(numbers):
    d = {}
    for i in numbers:
        d[i]= d.get(i,0)+1
    for i in numbers:    
        if d[i]==1:
            return i 
print("first occurrence:",occurrence(numbers))

#Reverse of a string:
string = "keerthi"
result = ""
for item in string:
    result = item + result
print("reverse of s string:",result)  

#check if string is present or not
string = " keeerthi learn oython automation"
if "python" in string:
    print("True")
else:
    print("False") 

#Remove random number in a list:
numbers = [10,10,2,3,5,8,2,4,3,5,6,4]
remove = []
for item in numbers:
    if item !=8:
        remove.append(item)
print("Remove element 8:",remove)  

#Longest Substring Without Repeating Characters
s = "abcabcabcabcabcb"
s1 = []
max = 0
for i in s:
   if i in s1:
       while i in s1:
           s1.pop(0)
   s1.append(i)
   if len(s1)>max:
       max = len(s1)
print("Longest substring:", max) 

#Find longest substring in string:
s = "python is automation work"
s1 = s.split()
longest = ""
max = 0
for i in s1:
    if len(i)> max:
        max = len(i)
        longest = i
print(max)  
print(longest) 

#First Non-Repeating Character
s = "aabbcdde"
def Character(s):
    d = {}
    for i in s:
        d[i]=d.get(i,0)+1
    for i in s:
        if d[i]==1:
            return i
print("Non-Repeating Character:",Character(s))  

#Lists — Find All Pairs with a Given Sum
numbers = [2, 7, 11, 15, 3, 6]
target = 9
seen = []
for i in numbers:
    comp = target - i
    




       














