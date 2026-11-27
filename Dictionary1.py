#1.Count the frequency of each character in a string.
string = "automation"
f = {}
for i in string:
    f[i]=f.get(i,0)+1
print(f) 

#2.Find the key with the maximum value without using max().
data = {
    "Python": 85,
    "Java": 70,
    "Selenium": 95,
    "Pytest": 90,
    "API": 98,
    "SQL": 75
}

max = 0
result = []
for key, values in data.items():
    if values > max:
        max = values
        result =key
print(result) 

#3.Find the key with the minimum value without using min().
data = {
    "Python": 85,
    "Java": 70,
    "Selenium": 95,
    "Pytest": 90,
    "API": 98,
    "SQL": 75
}
min = float('inf')
result = " "
for key,values in data.items():
    if values < min:
        min = values
        result = key
print(result) 

#4.Find duplicate values in a dictionary.
data = {
    "Python": 85,
    "Java": 70,
    "Selenium": 95,
    "Pytest": 90,
    "API": 98,
    "SQL": 70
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

#5.5.Find unique values in a dictionary.
data = {
    "Python": 85,
    "Java": 70,
    "Selenium": 95,
    "Pytest": 90,
    "API": 98,
    "SQL": 70
}
unique = []
dup = []
result = []
for key, values in data.items():
    if values not in result:
        unique.append(values)
        result.append(values)
    else:
        dup.append(values)

print("Unique:", unique)
print("Duplicates:", dup) 

#6.Merge two dictionaries and add values for common keys.
d1 = {
    "Python": 85,
    "Java": 70,
    "Selenium": 95,
    "Pytest": 60
}

d2 = {
    "Java": 30,
    "Selenium": 25,
    "API": 90,
    "SQL": 80
}

merge = d1.copy()
for i in d2:
    merge[i]= merge.get(i,0)+d2[i]
print(merge) 

#Find common keys between two dictionaries.
d1 = {
    "Python": 85,
    "Java": 70,
    "Selenium": 95,
    "Pytest": 60
}

d2 = {
    "Java": 30,
    "Selenium": 25,
    "API": 90,
    "python": 80
}
def common(d1,d2):
    result = []
    for i in d1:
        for j in d2:
            if i == j:
                result.append(i)
    return result
print(common(d1,d2))  

#8.Find keys present in the first dictionary but missing in the second.
d1 = {
    "Python": 85,
    "Java": 70,
    "Selenium": 95,
    "Pytest": 60,
    "API": 90
}

d2 = {
    "Java": 30,
    "API": 90,
    "SQL": 80
}
result  = []
for key,values in d1.items():
    
        if key not in d2:
            result.append(key)
print(result) 

#9.Reverse a dictionary (swap keys and values).
d1 = {
    "Python": 85,
    "Java": 70,
    "Selenium": 95,
    "Pytest": 60,
    "API": 90
}
result = {}
for key,values in d1.items():
    result[values]=key
print(result)  

# #10.Find the second-highest value in a dictionary without using sorted() or max().
# data = {
#     "Python": 85,
#     "Java": 70,
#     "Selenium": 95,
#     "Pytest": 90,
#     "API": 98,
#     "SQL": 75,
#     "Cypress": 88
# }

# highest = float('-inf')
# second = float('-inf')
# result = ""
# for i ,j in data.items():
#     if i > highest:
#         second = highest
#         highest = i 
#     elif i > second and  i!= highest:
#         second = i
#         result = j
# print(second)  

#Find the second most frequently occurring element in a list.
numbers = [1, 2, 3, 2, 4, 1, 2, 3, 3, 3, 5, 5, 5, 5]

frequency = {}

for i in numbers:
    frequency[i] = frequency.get(i, 0) + 1

largest = float('-inf')
second = float('-inf')
result = None

for key, value in frequency.items():
    if value > largest:
        second = largest
        largest = value

    elif value > second and value != largest:
        second = value
        result = key

print(result)

#flatten dictionary:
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




