#Reverse a string without using slicing.
string = "Keerthi"
rev = ""
for item in string:
    rev = item + rev
print(rev)    

#Check whether a string is a palindrome.
string = "madam"
if string[0::]==string[::-1]:
    print("palindrome")
else:
    print("Not palindrome")    

#Find the first non-repeating character in a string.
string = "welcometwelcome"
def nonrepeating(string):
    d = {}
    for item in string:
        d[item]= d.get(item,0)+1
    for item in string:
        if d[item]==1:
            return item
print("first non-repeating character:",nonrepeating(string))            

#Count the frequency of each character in a string without using count().
string = "welcometwelcome"
d = {}
for i in string:
    d[i]=d.get(i,0)+1

#Check whether two strings are anagrams.
string = "silent"
string1 = "lentsi"
if sorted(string)==sorted(string1):
    print("anagrams")
else:
    print("not anagrams")    


#Find the longest word in a string.
string = " python is automation"
string1 = string.split()
max = 0
longest = ""
for i in string1:
    if len(i) > max:
        max = len(i)
        longest = i
print(longest)        

#Find the longest substring without repeating characters.
string = "abcabcdabc"
max = 0
longest = ""
for i in string:
    if len(i) > max:
        max = len(i)
        longest = i
print(max)        


#Remove duplicate characters from a string.
string = "keerthi"
s = ""
for i in string:
    if i not in s:
        s = i + s
print(s)        

#Count the number of vowels and consonants in a string.
string = "keerthi"
count = 0
for i in string:
    if i in "aeiou":
        count+=1
    else:
        if i in "bcdfghjklmnpqrstvwxyz":
            count+=1
print(count)    

#Find all duplicate characters in a string.
string = "keerthi"
dup = ""
count = 0
for i in string:
    if i in dup:
        continue
    elif string.count(i)>1:
        dup+=i
print(dup)   

#Reverse a list using append().
numbers = [10,2,5,3,8,7,9]
result = []
for item in range(len(numbers)-1,-1,-1):
    result.append(numbers[item])
print(result)    
    

#Find unique numbers in a list.
numbers = [10,2,5,3,8,7,9,98,10,2,5,3,8,7,9]
unique = []
for item in numbers:
    if numbers.count(item)==1:
        unique.append(item)
print(unique)        

#Find the second-largest number in a list without using sort().
numbers = [10,2,5,3,8,7,9,98,10,2,5,3,8,7,9]
largest = float('-inf')
second = float('-inf')
for item in numbers:
    if item >largest:
        second = largest
        largest = item
    elif item >second and item!=largest:
        second = item
print("largest number is:",largest)        
print("second largest number is:",second)            
        
#Move all zeros to the end of a list.
numbers = [0,2,2,0,3,5,0,8,6]
result = []
s = numbers.count(0)
result.extend([0]*s)
for item in numbers:
    if item!=0:
        result.append(item)
# s = numbers.count(0)
# result.extend([0]*s)
print(result)
      
#Find the missing number in a list.
numbers = [1,2,3,5]
n = len(numbers)
total = sum(numbers)
expected = (n+1)*(n+2)//2
print(expected-total)
#Find all pairs whose sum equals a given target.
# numbers = [2,7,5,8,6]
# target = 9
numbers = [2, 7, 5, 8, 6,3]
target = 9

def keerthi(numbers, target):
    seen = {}
    result = []

    for i, j in enumerate(numbers):
        comp = target - j

        if comp in seen:
            result.append((comp, j))

        seen[j] = i

    return result

print(keerthi(numbers, target))

#Find common elements between two lists.
def common(list1,list2):
    result = []
    for i in list1:
        for j in list2:
            if i ==j:
                result.append(i)
    return result
list1 = [10,5,2]
list2 = [10,5,6]    
print("Common elements in two lists:",common(list1,list2))            

#Remove duplicates from a list without using set().
numbers = [0,2,2,0,3,5,0,8,6]
result = []
for item in numbers:
    if item not in result:
        result.append(item)
print("Removing elements in alist:",result)        

#Find the first non-repeating element in a list.
def nonrepeating(list1):
    d = {}
    for i in list1:
        d[i]=d.get(i,0)+1
    for i in list1:
        if d[i]==1:
            return i
    #return None    
list1 = [10,2,2,10,8,2]
print("nonrepeating value in a list:",nonrepeating(list1))            

#Flatten a nested list without using built-in flattening methods.
numbers = [1, [2, 3], [4, 5], 6]
result = []

for item in numbers:
    if isinstance(item, list):
        for i in item:
            result.append(i)
    else:
        result.append(item)

print("Flattened list:", result)

#Count the frequency of numbers in a list using a dictionary.
list1 = [10,2,10,2,3,10,2]
d = {}
for item in list1:
    d[item]= d.get(item,0)+1
print(d)    

# Find the key with the maximum value in a dictionary without using max().
d = {
    "Python": 85,
    "Java": 90,
    "Selenium": 75,
    "Pytest": 95,
    "API": 80
}
max_length = 0

for key,value in d.items():
    if value > max_length:
        max_length = value
print("The maximun valueis:",max_length)        

# Find the second-highest value in a dictionary.
d = {
    "Python": 85,
    "Java": 90,
    "Selenium": 75,
    "Pytest": 95,
    "API": 80
}
highest = float('-inf')
second = float('-inf')
for key,value in d.items():
    if value > highest:
        second = highest
        highest = value
    elif value >second and value!=highest:
        second = value
print("highest value is:",highest)        
print("Second highest value is:",second)            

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
        if result[j][1]> result[j+1][1]:
            result[j],result[j+1]= result[j+1],result[j]
print(dict(result))            

# Merge two dictionaries and add values for common keys.
d1 = {
    "Python": 50,
    "Java": 30,
    "Selenium": 40,
    "API": 20
}

d2 = {
    "Python": 25,
    "Java": 40,
    "Pytest": 35,
    "API": 10
}
merge = d1.copy()
for i in d2:
    merge[i]=merge.get(i,0)+d2[i]
print(merge)    

# Find keys present in one dictionary but missing in another.
d1 = {
    "Python": 85,
    "Java": 90,
    "Selenium": 75,
    "Pytest": 95,
    "API": 80
}

d2 = {
    "Python": 85,
    "Java": 90,
    "Cypress": 70,
    "API": 80
}
result = []
for key,value in d1.items():
    if key not in d2:
        result.append(key)
print(result)        

# Convert two lists into a dictionary.
key = ["a","b","c","d"]
value = [1,2,5,4,]
convert = dict(zip(key,value))
print(convert)


# Group words based on their first character.



# Find the most frequent element in a list using a dictionary.
numbers = [1,5,1,5,4,2,6,8,6,6,6]
d = {}
for i in numbers:
    d[i]=d.get(i,0)+1
highest = 0
element = None

for key, value in d.items():
    if value > highest:
        highest = value
        element = key

print("Most frequent element:", element)
print("Frequency:", highest)   



# Find the first key whose value occurs only once in a dictionary.
d = {
    "Python": 85,
    "Java": 90,
    "Selenium": 85,
    "Pytest": 95,
    "API": 90,
    "SQL": 80
}

freq = {}

for value in d.values():
    freq[value] = freq.get(value, 0) + 1

for key, value in d.items():
    if freq[value] == 1:
        print("First key:", key)
        print("Value:", value)
        break 

#Find common key-value pairs between two dictionaries.   
dict1 = {"a": 10, "b": 20, "c": 30}
dict2 = {"a": 10, "b": 25, "c": 30}
def common(dict1, dict2):
    result = {}
    for key, value in dict1.items():
        if key in dict2 and dict2[key] == value:
            result[key] = value
    return result

print(common(dict1, dict2))

#Invert a dictionary (swap keys and values).
d = {"a": 10, "b": 20, "c": 30}
result = {}
for key,value in d.items():
    result[value]=key
print(result)  

#Flatten a nested dictionary.
d = {
    "a": 1,
    "b": {"c": 2, "d": 3}
}
result = {}
for key,value in d.items():
    if isinstance(value,dict):
        for k,v in value.items():
            result[key +" _"+k]=v
    else:
        result[key]=value
print(result) 

#Group words based on their first character.
words = ["apple", "ant", "bat", "ball", "cat", "car"]

result = {}

for word in words:
    key = word[0]

    if key in result:
        result[key].append(word)
    else:
        result[key] = [word]

print(result)

#Convert two lists into a dictionary without using zip().
keys = ["name", "age", "city"]
values = ["Keerthi", 25, "Bangalore"]
d = dict(zip(keys,values))
print(d)

#Find duplicate values in a dictionary.
d = {"a": 10, "b": 20, "c": 10, "d": 30, "e": 20}
result = []
for key,value in d.items():
    if value in result:
        continue
    elif list(d.values()).count(value) > 1:
        result.append(value)
print(result)  

#Find the first key whose value occurs only once.
d = {"a": 10, "b": 20, "c": 10, "d": 30, "e": 20}
result = {}
for value in d.values():
    result[value]=result.get(value,0)+1
for key,value in d.items():
    if result[value]==1:
        print("First key:", key)
        print("Value:", value)
        break

#Find keys present in one dictionary but missing in another.
d1 = {"a": 10, "b": 20, "c": 30}
d2 = {"a": 10, "d": 40}
result = []
for key,value in d1.items():
    if key not in d2:
        result.append(key)
print(result)   

#Merge two dictionaries and add values for common keys.
d1 = {"a": 10, "b": 20, "c": 30}
d2 = {"a": 5, "b": 15, "d": 40}
merge = d1.copy()
for i in d2:
    merge[i]=merge.get(i,0)+d2[i]
print(merge) 

#Sort a dictionary by values without using sorted().
d = {"Python": 85, "Java": 90, "Selenium": 75, "Pytest": 95}
result = list(d.items())
for i in range(len(result)):
    for j in range(len(result)-1):
        if result[j][1]>result[j+1][1]:
            result[j],result[j+1]=result[j+1],result[j]
print(dict(result)) 

#Find the sum of all values in a dictionary without using sum().
d = {"a": 10, "b": 20, "c": 30}
count = 0
for value in d.values():
    count = count +value
print(count)

#Remove a key from a dictionary without using pop().
d = {"Python": 85, "Java": 90, "SQL": 75}
#key = "Java"
result = []
for key in d.keys():
    if key!="Java":
        result.append(key)
print(result)  

#Add a new key-value pair to a dictionary.
d = {"Python": 85, "Java": 90}
d.update({"SQL":75})
print(d)

#












