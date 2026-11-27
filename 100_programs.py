#1. Reverse a string without using [::-1].
string = "keerthi"
str = ""
for i in string:
    str = i + str
print(str)

#Check whether a string is a palindrome.
string = "madam"
s = string[::-1]
if string == s:
    print("palindrome")
else:
    print("not palindrome") 

#Find the largest number in a list.
numbers = [2,5,80,6,9]
largest =numbers[0]
for i in numbers:
    if i > largest:
        largest = i
print(largest)

#Find the smallest number in a list.
numbers = [2,5,80,6,9]
smallest = numbers[0]
for i in numbers:
    if i < smallest:
        smallest = i
print(smallest) 

#Find the second-largest number in a list.
numbers = [2,5,80,6,9]
largest = numbers[0]
smallest = numbers[0]
for i in numbers:
    if i > largest:
        largest = i
    elif i > smallest:
         smallest = i
         smallest !=largest
#print(largest)
print(smallest)

#Count the number of vowels in a string.
string = "keerthi"
count = 0
for i in string:
    if i in "aeiou":
        count+=1
print("N.of vowels in string:",count) 

#Count the occurrence of each character in a string.
string = "keerthi"
s = {}
for i in string:
    s[i] = s.get(i,0)+1
print(s)

#Remove duplicates from a list.
numbers = [1,4,5,1,2,4,57,8,8,3]
dup = []
for i in numbers:
    if i not in dup:
        dup.append(i)
print(dup)

#Find common elements between two lists.
def common(list1, list2):
    result = []
    for i in list1:
        for j in list2:
            if i ==j:
                result.append(j)
    return result            
list1 = [10,8,3]
list2 = [10,80,5]
print(common(list1,list2)) 

#Merge two lists.
list1 = [10,8,3]
list2 = [10,80,5]
print(list1+list2)

#Find the sum of all elements in a list.
list2 = [10,80,5]
sum = 0
for i in list2:
    sum = sum +i
print(sum)

#Find the length of a list without using len().
list2 = [10,80,5,60,3]
count = 0
for i in list2:
    count+=1
print(count)

#Swap two numbers without using a third variable.
a = 10
b = 20
a,b = b,a
print("The value of a after swapping:", a)
print("The value of b after swapping:", b)

#Check whether a number is even or odd.
x = 100
if x%2==0:
    print("even")
else:
    print("odd")

#Find the factorial of a number.
x = 10
fact = 1
for i in range(1,x+1):
    fact = fact*i
print(fact) 

#Generate the Fibonacci series.
fib = 5
a =0
b =1
for i in range(fib):
    print(a , end="")
    a,b = b, a+b
    
#Check whether a number is prime.
num = 7
if num%2==0:
    print("not prime")
else:
    print("prime")

#Find all prime numbers in a range.
for i in range(2,10):
    for j in range(2, i):
        if i%j==0:
            break
    else:
        print(i)

# # Reverse a number.
# number = 52486
# # s = str(number)
# # print(s)
# reverse = ""
# for i in str(number):
#     reverse = i + reverse
# print(int(reverse))            


#Print repeated numbers
numbers = [4,1,2,3,4,5,1,25,7,4,1,2]
seen = []
for i in numbers:
    if numbers.count(i)>1 and i not in seen:
        seen.append(i)
print(seen)

#print unique numbers
#numbers = [4,1,2,3,4,5,1,25,7,4,1,2]
def unique(numbers):
    s = {}
    for i in numbers:
        s[i]= s.get(i,0)+1
    for i in numbers:
        if s[i]==1:
            print(i)
numbers = [4,1,2,3,4,5,1,25,7,4,1,2]
unique(numbers)

# Check whether two strings are anagrams.
# Input:  "listen", "silent"
# Output: True

s1 = "listen"
s2 = "silent"
if len(s1)==len(s2) and sorted(s1) == sorted(s2):
    print("anagrams")
else:
    print("not anagrams")

# Find the first non-repeating character.
# Input:  "swiss"
# Output: "w"

def nonrepeating(string):
    s = {}
    for i in string:
        s[i]= s.get(i,0)+1
    for i in string:    
        if s[i]==1:
            return i
    return None
string ="swiss"
print(nonrepeating(string)) 

#Find duplicate characters in a string.
string = "keerthikeert"
dup = ""
for i in string:
    if string.count(i)>1 and i not in dup:
        dup+=i
print(dup)

#Remove duplicate characters in a string.
string = "keerthikeert"
dup = ""
for i in string:
    if i not in dup:
        dup+=i
print(dup)

#Count the frequency of each character.
string = "keerthikeert"
d = {}
for i in string:
    d[i]= d.get(i,0)+1
print(d)    

#Find the longest word in a sentence.
string = "python is tough lanuaguage"
longest = ""
d = string.split()
for i in d:
    if len(i)>len(longest):
        longest=i
print(longest) 

# # Reverse each word in a sentence.
# input:  "hello world"
# #Output: "olleh dlrow"
string = "hello world"
result = ""
reverse = ""
for i in string.split():
    for j in i:
        reverse = j + reverse
        result += reverse + "  "
print(result.strip()) 

# #Reverse the order of words.
# Input:  "hello world python"
# Output: "python world hello"
string = "hello world python"
f = string.split()
reverse = ""
for i in f:
    reverse = i + " "+reverse
print(reverse) 

#Check whether a string is a pangram.
string = "The quick brown fox jumps over the lazy dog"
d = string.lower()
for i in "abcdefghijklmnopqrstuvwxyz":
    if i not in d:
        print(False)
        break
else:
    print(True)  

# #Break up camel casing.
# Input:  "camelCasing"
# Output: "camel Casing"
string = "camelCasing"
d = ""
for i in string:
    if i.isupper():
        d+="  "
    d+=i    
print(d)

#Find duplicate elements in a list.
list = [1,1,5,2,4,2,1,3,5]
seen = []
for i in list:
    if list.count(i)>1 and i not in seen:
        seen.append(i)
print(seen) 

#Remove duplicates while maintaining order.
list = [1,1,5,2,4,2,1,3,5]
dup = []
for i in list:
    if i not in dup:
        dup.append(i)
print(sorted(dup))


#Find the common elements between two lists.
def common(list1,list2):
    result = []
    for i in list1:
        for j in list2:
            if i ==j:
                result.append(i)
    return result
       
list1 = [10,5,8]
list2 = [10,50,8]
print(common(list1,list2))

#Find elements that exist in one list but not another.
def common(list1,list2):
    result = []
    for i in list1:
        if i not  in list2:
            result.append(i)
    return result
list1 = [10,5,8]
list2 = [10,50,8]
print(common(list1,list2))

#Sort a list without using sort().
numbers = [10,1,8,3,6]
for i in range(len(numbers)):
    for j in range(len(numbers)-1):
        if numbers[j]>numbers[j+1]:
            numbers[j], numbers[j+1]= numbers[j+1], numbers[j]
print(numbers)  

#Find the second-largest element
numbers = [10,2,25,30,6]
largest = numbers[0]
second = numbers[0]
for i in numbers:
    if i > largest:
        second = largest
        largest =i
    elif i >second and i != largest:
        second = i
print(second)

#Find pairs whose sum equals a target.
# Input: [2, 7, 11, 15], target = 9
# Output: [2, 7]
def two_sum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []
nums = [2, 7, 11, 15]
target = 9
print(two_sum(nums, target))

# #Move all zeros to the end.
# Input:  [0, 1, 0, 3, 12]
# Output: [1, 3, 12, 0, 0]
numbers = [0, 1, 0, 3, 12]
result = []
for i in numbers:
    if i !=0:
        result.append(i)
s = numbers.count(0)
result.extend([0]*s)
print(result)        
        
#Find the maximum and minimum values without using max() or min().
numbers = [0, 1, 0, 3, 12]
max = numbers[0]
min = numbers[0]
for i in numbers:
    if i > max:
        max = i
    if i < min:
        min = i
print(max)
print(min)            


#Count word frequency in a sentence.
string = "The quick brown fox jumps over the lazy dog fox"
d = {}
for i in string.split():
    d[i]= d.get(i,0)+1
print(d) 

#Find the key having the maximum value.
d = {"laddu":2, "jilebi":5, "orange":2,"boondi":4}
f = d.get("jilebi")
print(f)

# # Invert a dictionary.
# Input:  {"a": 1, "b": 2}
# Output: {1: "a", 2: "b"}
d = {"a": 1, "b": 2}
result = {}
for key, value in d.items():
   result[value] = key
print(result)

#Merge two dictionaries.
f = {"a": 1, "b": 2}
f1 ={1: "a", 2: "b"}
print(f|f1)

# #Group words that are anagrams.
# def ana(list1):
#     d = {}

#     for word in list1:
#         key = "".join(sorted(word))

#         if key not in d:
#             d[key] = []

#         d[key].append(word)

#     return list(d.values())


# list1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
# print(ana(list1))   

#Write a function to calculate factorial.
def factorial(x):
    fact = 1
    for i in range(1,x+1):
        fact = fact *i
    return fact    
x = 10
print(factorial(x))

#Repeated numbers
numbers = [1,2,1,5,1,2,3,4,5,9]
num = []
for i in numbers:
    if numbers.count(i)>1 and i not in num:
        num.append(i)
print(num)

#Find the first repeated element in a list
numbers = [1,2,1,5,1,2,3,4,5,9]
f = {}
for i in numbers:
    f[i]=f.get(i,0)+1
    if f[i]==1:
        print(i)
        break 

def Non_ocuurrence_character(string):
    character = {}
    for i in string:
        character[i] = character.get(i,0)+1
    for i in string:
        if character[i]==1:
            return i
    return None  
print(Non_ocuurrence_character("aabbccdde"))     

        
string = "a3b4c1"
result = ""
for i in range(0, len(string), 2):
    s = string[i]
    s1 = int(string[i+1])
    result += s * s1
print(result)    

#Remove 4 element
numbers = [1,2,1,5,1,2,3,4,5,9]
g = []
for i in numbers:
    if i !=4:
        g.append(i)
print(g)        

#Find the first non-repeating character in a string.
string = "aabbcdeeff"
s1 = {}
for i in string:
    s1[i]=s1.get(i,0)+1
for i in string:
    if s1[i]==1:
        print(i)
        

#Find the second-highest number in a list without using sort() or sorted().
numbers = [10, 5, 8, 20, 15, 20]
largest = numbers[0]
secondl = numbers[0]
for i in numbers:
    if i > largest:
        largest = i
    elif i >secondl and i !=largest:
        largest = secondl
        secondl = i
print(secondl)

#Find duplicate elements in a list and print their occurrence count.
numbers = [1, 2, 3, 2, 4, 1, 5, 2]
s = {}
for i in numbers:
    s[i]= s.get(i,0)+1 
    if s[i]>1:
        print(i)       

#Check whether two strings are anagrams.
s1 = "listen"
s2 = "silent"
f = {}
for i in s1:
    f[i]= f.get(i,0)+1
for i in s2:
    f[i]= f.get(i,0)+1
if len(s1)==len(s2):
    print("Ana")
else:
    print("not anga")            

#Automation Engineer Coding (Real-time scenario)
response = {
    "TC001": "PASS",
    "TC002": "FAIL",
    "TC003": "PASS",
    "TC004": "FAIL",
    "TC005": "SKIP",
    "TC006": "PASS"
}
f = {}

for i in response.values():
    f[i] = f.get(i, 0) + 1

total = len(response)
passed = f.get("PASS")
failed = f.get("FAIL")
skipped = f.get("SKIP")

percentage = (passed / total) * 100

print("Total Test Cases:", total)
print("Passed:", passed)
print("Failed:", failed)
print("Skipped:", skipped)
print("Pass Percentage:", percentage, "%")

numbers = [1, 2, 3,5, 6, 7, 8]

n = len(numbers) + 1

total = n * (n + 1) // 2

actual = 0
for i in numbers:
    actual += i

missing = total - actual

print("Missing number:", missing)

#Find the common elements between two lists without using set().
list1 = [1, 2, 3, 4, 5, 6]
list2 = [4, 5, 6, 7, 8, 9]
def common(list1,list2):
    result = []
    for i in list1:
        for j in list2:
            if i ==j:
                result.append(i)
    return result
  
print(common(list1,list2))
            
#Write Python code to extract only the failed test case IDs.
response = [
    {"id": 1, "status": "PASS"},
    {"id": 2, "status": "FAIL"},
    {"id": 3, "status": "PASS"},
    {"id": 4, "status": "FAIL"}
]
f = []
for i in response:
    if i["status"]=="FAIL":
        f.append(i["id"])

print(f)   

#Remove duplicates
numbers = [1, 2, 3, 2, 4, 1, 5, 3]
dup = []
for i in numbers:
    if i not in dup:
        dup.append(i)
print(dup) 

#Find the frequency of each word in a sentence.
string = "python is easy and python is powerful"
d = string.split()
f = {}
for i in d:
    f[i]= f.get(i,0)+1
print(f) 

# #Write a Python program to:
# 1. Extract all failed test case IDs.
# 2. Extract all passed test case IDs.
# 3. Count total failures.
# 4. Calculate the pass percentage.
results = [
    ("TC01", "PASS"),
    ("TC02", "FAIL"),
    ("TC03", "PASS"),
    ("TC04", "SKIP"),
    ("TC05", "FAIL"),
    ("TC06", "PASS")
]

f = []
d = []
count = 0

for i in results:
    if i[1] == "PASS":
        f.append(i[0])

    elif i[1] == "FAIL":
        d.append(i[0])
        count += 1

total = len(results)
percentage = (len(f) / total) * 100

print("Failed Test Cases:", d)
print("Passed Test Cases:", f)
print("Total Failures:", count)
print("Pass Percentage:", percentage, "%")       

#Find the first repeated character in a string.
string = "python programming"
d = {}
for i in string:
    d[i]= d.get(i,0)+1
    if d[i]==2:
        print(i)
        break


#Find the longest word in a sentence without using max().  
string = "Python automation testing interview preparation"
s1 = string.split()
longest = ""
for i in s1:
    if len(i) > len(longest):
        longest = i
print(longest)

#Find the second most frequently occurring element in a list.
numbers = [1, 2, 3, 2, 4, 1, 2, 3, 3, 3]
second = []
for i in numbers:
    if numbers.count(i)==2 and i not in second:
        second.append(i)
print(second)        
    
# #Write a Python function to group test cases based on their status.
# results = [
#     ("TC01", "PASS"),
#     ("TC02", "FAIL"),
#     ("TC03", "PASS"),
#     ("TC04", "SKIP"),
#     ("TC05", "FAIL")
# ]

# f = {}
# for i in results:
#     if i[0]=="PASS":
#         f.append(i[0])
#     if i[0]=="FAIL":
#         f.append(i[0])
#     if i[0]=="SKIP":
#         f.append(i[0])

# print("PASS":f) 
# print("FAIL":f)
# print("SKIP":f) 

#Find repeated numbers
numbers = [1, 2, 3, 2, 4, 1, 2, 3, 3, 3]
l = []
for i in numbers:
    if numbers.count(i)>1 and i not in l:
        l.append(i)
print(l)   

#First non-repeating character
s = "aabbcdeeff"
f = {}
for i in s:
    f[i]=f.get(i,0)+1
for i in s:
    if f[i]==1:
        print(i)
        break

#Find the second-largest distinct number without using sort() or sorted().
numbers = [10, 5, 8, 20, 15, 20]
largest = numbers[0]
second = numbers[0]
for i in numbers:
    if i >largest:
        largest = i
    elif i >second and i!=largest:
        largest = second
        second = i
print(second) 

#Remove duplicates from a list while maintaining the original order.
numbers = [1, 2, 3, 2, 4, 1, 5]
dup = []
for i in numbers:
    if i not in dup:
        dup.append(i)
print(dup)        

#Check whether two strings are anagrams without using sorted() or Counter.
s1 = "listen"
s2 = "silent"
f = {}
for i in s1:
    f[i]= f.get(i,0)+1
for i in s2:
    f[i]= f.get(i,0)+1
if len(s1)==len(s2):
    print("Ana")
else:
    print("not anga") 

#Find the second most frequently occurring element in a list.
numbers = [1, 2, 3, 2, 4, 1, 2, 3, 3, 3]
f = {}
for i in numbers:
    f[i]=f.get(i,0)+1
    if f[i]==2:
        print(i)
        break

# #Find the missing number in a list using mathematical logic. 
# numbers = [1, 2, 3, 5, 6, 7, 8]
# n = len(numbers)
# f = n*(n+1)//2
# t = sum(numbers)
# expected = f -t
# print(expected) 

#Find the longest word in a sentence without using
s = "Python automation testing interview preparation"
s1 = s.split()
longest = ""
for i in s1:
    if len(i)> len(longest):
        longest = i
print(longest)

#Find common elements between two lists without using
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
def common(list1,list2):
    result = []
    for i in list1:
        for j in list2:
            if i == j:
                result.append(i)
    return result
    return None
print(common(list1,list2))
            
#Extract failed test case IDs from an API response. 
response = [
    {"id": 1, "status": "PASS"},
    {"id": 2, "status": "FAIL"},
    {"id": 3, "status": "PASS"},
    {"id": 4, "status": "FAIL"},
    {"id": 5, "status": "SKIP"}
]

result = []
for i in response:
    if i["status"]=="FAIL":
        result.append(i["id"])
print(result)

#Group test cases based on execution status using a function and dictionary.
results = [
    ("TC01", "PASS"),
    ("TC02", "FAIL"),
    ("TC03", "PASS"),
    ("TC04", "SKIP"),
    ("TC05", "FAIL")
]
list = []
list1 = []
list2 = []
for i in results:
    #print(i[0])
    if i[1] == "PASS":
        list.append(i)
    if i[1] == "FAIL":
        list1.append(i)
    if i[1] == "SKIP":
            list2.append(i)    
print("PASS:",list)
print("FAIl:",list1)
print("SKIP:",list2)        
    
#Find the second-largest number without using
numbers = [2,5,80,6,9,25,20]
largest = numbers[0]
smallest = numbers[0]
for i in numbers:
    if i > largest:
        largest = i
    elif i > smallest:
         smallest = i
         smallest !=largest
#print(largest)
print(smallest) 

#1. Count the frequency of each character in a string.
string = "automation"
frequency = {}
for item in string:
    frequency[item]=frequency.get(item,0)+1
print(frequency) 

# #Find the key with the maximum value without using max().
# data = {
#     "TC01": 10,
#     "TC02": 25,
#     "TC03": 5,
#     "TC04": 40
# }
# max = {}
# for item in data:
#     if item[1] >max:

#Merge two dictionaries and add values for common keys.  
d1 = {"a": 10, "b": 20, "c": 30}
d2 = {"a": 5, "b": 15, "d": 40}
m = d1.copy()
for i in d2:
    m[i] = m.get(i, 0) + d2[i]
print(m)

# #Find duplicate values in a dictionary
# data = {
#     "TC01": "PASS",
#     "TC02": "FAIL",
#     "TC03": "PASS",
#     "TC04": "SKIP",
#     "TC05": "FAIL"
# }

# m ={}
# for item in data:
#     if item not in m.values:
#         m.append(item)
# print(m)  

list1 = [1, 2, 3, 4, 5,2,3]
result = []
for i in list1:
    if list1.count(i)>1 and i not in result:
        result.append(i)
print(result)               

#Count the frequency of each character in a string using a dictionary.
string = "automation"
s1 = {}
for i in string:
    s1[i]=s1.get(i,0)+1
print(s1)  

#Find the key with the maximum value without using max() or sorted().
data = {
    "Python": 85,
    "Java": 70,
    "Selenium": 95,
    "Pytest": 90
}

max = 0
result = ""
for key,value in data.items():
    if value > max:
        max = value
        result = key
print(result) 

#Find duplicate values in a dictionary.
data = {
    "TC01": "PASS",
    "TC02": "FAIL",
    "TC03": "PASS",
    "TC04": "SKIP",
    "TC05": "FAIL"
}

count = {}

for value in data.values():
    count[value] = count.get(value, 0) + 1

dup = []

for key, value in count.items():
    if value > 1:
        dup.append(key)

print(dup)   

#Merge two dictionaries and add values for common keys.
d1 = {"a": 10, "b": 20, "c": 30}
d2 = {"b": 40, "c": 50, "d": 60}
c = d2.copy()
print(c)


