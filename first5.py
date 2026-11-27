#Find the second-largest number in a list without using sort() or max().
numbers = [10, 25, 8, 40, 15, 30]
largest = numbers[0]
second = numbers[0]
for i in numbers:
    if i > largest:
        second = largest
        largest = i
    elif i >second and i != largest:
        second = i
#print(largest)
print("second largest:",second) 

#Remove duplicate elements from a list without using set().
numbers = [10, 25, 8, 40, 15, 30,10,8,25]
dup = []
for i in numbers:
    if i not in dup:
        dup.append(i)
print("Removing duplicates:",dup) 

#Find common elements between two lists.
numbers = [10, 20, 5, 30]
numbers1 = [10, 40, 15, 30]
def common(numbers,numbers1):
    result = []
    for i in numbers:
        for j in numbers1:
            if i ==j:
                result.append(i)
    return result
print(common(numbers,numbers1)) 

#Count the occurrence of each element in a list.
numbers = [10, 25, 8, 40, 15, 30,10,8,25]
l = {}
for i in numbers:
    l[i]= l.get(i,0)+1
print(l)   

#Find the missing number in a list of consecutive numbers.
numbers = [1,2,3,5]
n = len(numbers) + 1
expected = n * (n + 1) // 2
total = sum(numbers)

print("Missing number:", expected - total)

#find repeated numbers in a list:
list = [10,2,3,10,2,5,5]
list1 = []
for i in list:
    if list.count(i)>1 and i not in list1:
        list1.append(i)
print("Repated numbers:",list1)  

#find unique numbers.
numbers = [10,2,3,10,2,5,5]
unique = []
for i in numbers:
    if numbers.count(i)==1:
        unique.append(i)
print("Unique numbers:",unique)   

#Strings:
#1.Reverse a string without using slicing.
string = "Keerthi"
rev = ""
for i in string:
    rev = i + rev
print("reverse of a string:",rev)

#2.Check whether a string is a palindrome.
string = "madam"
string1 = string[::-1]
if string == string1:
    print("yes its palindrome")
else:
    print("not palindrome")

#3.Find the first non-repeating character in a string.
#string ="welcomekwelcome"
def nonrepeatingcharacter(string):
    r = {}
    for item in string:
        r[item]= r.get(item,0)+1
    for item in string:
        if r[item]==1:
            return item
    return None    
print(nonrepeatingcharacter("welcomekwelcome")) 

#4.Count the occurrence of each character in a string.
string ="welcomekwelcome"
item = {}
for i in string:
    item[i]=item.get(i,0)+1
print("Each character occurence:",item)    

#5.Check whether two strings are anagrams.
s = "eat"
s1 = "ate"
if sorted(s)==sorted(s1):
    print("ana")
else:
    print("not ana")

#6.check string is present or not
string = "python is automation"
if "python" in string:
    print("python is present in string")
else:
    print("python is not present in string")   

#Dictionary Interview Questions
#1.Find the key with the maximum value without using max().   
data = {
    "python":40,
    "laddu":10,
    "pyt":20,
    "selenium":60
}     

max = 0
maximum = []
for i,j in data.items():
    if j >max:
        max = j
        maximum = i
print(maximum)

#2.Find duplicate values and their occurrence counts.
data = {
    "python":40,
    "laddu":10,
    "pyt":20,
    "selenium":60,
    "pyte":20
} 
d = {}
for j in data.values():
    d[j]= d.get(j,0)+1
    #print(j)
for j, i in  d.items():
    if i > 1 :
        print(j,i) 

#Merge two dictionaries and add values for common keys.
dict1 = {
    "Python": 40,
    "Java": 20,
    "Selenium": 60,
    "API": 30
}

dict2 = {
    "Python": 10,
    "Java": 15,
    "Pytest": 50,
    "API": 20
}
m = dict1.copy()
for i in dict2:
    m[i]= m.get(i,0)+dict2[i]
print(m)  

#Find keys present in the first dictionary but missing in the second
dict1 = {
    "Python": 40,
    "Java": 20,
    "Selenium": 60,
    "API": 30
}

dict2 = {
    "Python": 10,
    "Java": 15,
    "Pytest": 50,
    "API": 20
}
result = []
for key,value in dict1.items():
    if key not in dict2:
        result.append(key)
print(result)

#Find the second-highest value in a dictionary without using sorted().
dict1 = {
    "Python": 40,
    "Java": 20,
    "Selenium": 60,
    "API": 30
}
highest = float('-inf')
second = float('-inf')
for key,value in dict1.items():
    if value >highest:
        second = highest 
        highest = value
    elif value >second and value !=highest:
        second = value
print(second) 

#


           