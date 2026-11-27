#Create a dictionary and print all keys and values.
dict1 = {
    "python":50,
    "pytest":30,
    "selenium":60,
    "API":20
}

for key,values in dict1.items():
    print(key)
    print(values)


#Find the length of a dictionary without using len().
dict1 = {
    "python":50,
    "pytest":30,
    "selenium":60,
    "API":20
}
count = 0
for i in dict1:
    count+=1
print(count)    

##Check whether a given key exists in a dictionary.
dict1 = {
    "python":50,
    "pytest":30,
    "selenium":60,
    "API":20
}
if "API" in dict1:
    print("yes key exist in dict1")
else:
    print("Not existed")    


# Add a new key-value pair to a dictionary.
dict1 = {
    "python":50,
    "pytest":30,
    "selenium":60,
    "API":20
}
dict1.update({"java":30})
print(dict1)

# Remove a key from a dictionary without using pop().
dict1 = {
    "python":50,
    "pytest":30,
    "selenium":60,
    "API":20,
    "Java":35
}
result = {}
for key,value in dict1.items():
    if key!="Java":
        result[key]=value
print(result)        

# Find the sum of all values in a dictionary without using sum().
dict1 = {
    "python":50,
    "pytest":30,
    "selenium":60,
    "API":20,
    "Java":35
}
count = 0
for key,value in dict1.items():
    count = count+value
print(count)    

# Update the value of an existing key.
dict1 = {
    "python":50,
    "pytest":30,
    "selenium":60,
    "API":20,
    "Java":35
}
dict1.update({"Java":80})
print(dict1)

# Print all key-value pairs using items().
dict1 = {
    "python":50,
    "pytest":30,
    "selenium":60,
    "API":20,
    "Java":35
}
result = {}
for key,values in dict1.items():
    print((key,values))

# Create a dictionary from two lists without using zip().
list1 = ["a","c","d","f"]
list2 = [5,7,8,9]
dict3 = dict(zip(list1,list2))
print(dict3)

# Find the key associated with a given value.
d = {
    "Python": 85,
    "Java": 90,
    "Selenium": 75,
    "Pytest": 95,
    "API": 80
}
result = 95
for key,values in d.items():
    if value == 95:
        result[key]=value
print(result)        

# Count the frequency of each character in a string using a dictionary.
string = "automation"
f = {}
for i in string:
    f[i]=f.get(i,0)+1
print(f)    

# Find the key with the maximum value without using max().
d = {
    "Python": 85,
    "Java": 90,
    "Selenium": 75,
    "Pytest": 95,
    "API": 80
}
result = []
max_length = 0
for key,value in d.items():
    if value >max_length:
        max_length = value
        result = key
print("Key with maximum value:",result)  

# Find the second-highest value in a dictionary without using sorted().
d = {
    "Python": 85,
    "Java": 90,
    "Selenium": 75,
    "Pytest": 95,
    "API": 80
}
highest = float('-inf')
second = float("-inf")
for key,value in d.items():
    if value > highest:
        second = highest
        highest = value
    elif value >second and value!=highest:
        second = value
print("highest value is:",highest)
print("second highest value is:",second)            

# Sort a dictionary by values without using sorted().
d = {
    "Python": 85,
    "Java": 90,
    "Selenium": 75,
    "Pytest": 95,
    "API": 80
}
result = list(d.items())
for i in range(len(result)):
    for j in range(len(result)-1):
        if result[j][1]>result[j+1][1]:
            result[j],result[j+1]=result[j+1],result[j]
print("Sorted values:",result)            


# Merge two dictionaries and add values for common keys.
d = {
    "Python": 85,
    "Java": 90,
    "Selenium": 75,
    "Pytest": 95,
    "API": 80
}
d1 = {
    "apple":10,
    "orange":20
}
merge = d.copy()
for i in d1:
    merge[i]=merge.get(i,0)+d1[i]
print("merging of two dictionaries & adding:",merge)    

# Find keys present in one dictionary but missing in another.
d = {
    "Python": 85,
    "Java": 90,
    "Selenium": 75,
    "Pytest": 95,
    "API": 80
}
d1 = {
    "apple":10,
    "orange":20,
    "Pytest": 95,
    "API": 80
}
result = {}
for key,value in d.items():
    if key not in d1:
        result[key]=value
print(result)        


# Find duplicate values in a dictionary.
d = {
    "Python": 85,
    "Java": 80,
    "Selenium": 75,
    "Pytest": 95,
    "API": 80
}
result = {}
for key,value in d.items():
    result[value]= result.get(value,0)+1
print(result)
for value, count in result.items():
    if count>1:
        print(value)                


# Find the first key whose value occurs only once.
d = {
    "Python": 95,
    "Java": 80,
    "Selenium": 75,
    "Pytest": 95,
    "API": 80
}
result = {}
for key,value in d.items():
    result[value]=result.get(value,0)+1
for key,value in d.items():
    if result[value] == 1:
        print("First key:", key)
        print("Value:", value)
        break   

# Find the most frequent value in a dictionary.



# Invert a dictionary by swapping keys and values.
d = {
    "Python": 95,
    "Java": 80,
    "Selenium": 75,
    "Pytest": 95,
    "API": 80
}
result = {}
for key,value in d.items():
    result[value]=key
print(result)    

# Flatten a nested dictionary into a single-level dictionary.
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
for key,value in data.items():
    if isinstance(value,dict):
        for k, v in value.items():
            result[key]=v
        else:
            result[key]=value    
print(result)            



# Group words based on their first character.



# Group a list of words based on their length.



# Find common key-value pairs between two dictionaries.



# Find keys that have different values in two dictionaries.



# Merge multiple dictionaries and add values for common keys.



# Find the key with the second-highest value without using sorting.



# Convert a list of dictionaries into a single dictionary.



# Find the frequency of each word in a sentence using a dictionary.



# Group employees based on their department using a dictionary.

