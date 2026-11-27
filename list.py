a=1
b=2
temp=a
a=b
b=temp
print("After swapping:", a)
print("after swapping b:{}".format(b))

a,b=10, 5
a,b = b,a
print(a,b)

s = "45"
x = int(s)
print(x) 

s= 45
x = str(s)
print(x)

l = [2, 2,2,4,3,1,2,1,3,6]
l1 = []
for i in l:
    if i not in l1:
        l1.append(i)
print(l1)

s = "abaaba"
for i in s:
    if s[0] == s[::-1]:
        print("palindrome")
    else:
        print("not palindrome") 



l = ["orange", "laddu", "Bujji"]
n = [i for i in l if "laddu" in l]
print(n)

l = [2,2,2,4,3,1,2,1,3,6]
res = 0
for i in l:
    res +=i
print("line number of 45:",res)    

l = [2,2,2,4,3,1,2,1,3,6]
print(len(l))
print(type(l)) 

l = [2,2,2,4,3,1,2,1,3,6]
for i in l:
    if i%2!=0:
        print("even")
    else:
        print("odd")    


l = [2,2,2,4,3,1,2,1,3,6]
print(max(l))

l1 = [20,10,30,80,17]
l2 = 0
for i in l1:
    if l2<=i:
        l2=i
print(l2)
  


l1 = [20,10,30,80,17,30]
print(l1[5])


import copy

a = [[1,2],[3,4]]
b = copy.copy(a)
print(b)

import copy

a = [[1,2],[3,4]]
b = copy.deepcopy(a)
print(b)

squares = [x*x for x in range(5)]
print(squares)

#How do you reverse a list?
list = ["ba", "kl", "gh","lo"]
print(list[::-1])  

#2nd method:
list = ["ba", "kl", "gh","lo"]
list1 = []
for i in list:
    list1 = [i] +list1
print(list1)

#How do you sort a list?
list = ["ba", "kl", "gh","lo"]
list.sort()
print(list)

#What is the difference between sort() and sorted()?
list = ["ba", "kl", "gh","lo"]
list1 = sorted(list)
print(list1)

#What is list slicing?
list = ["ba", "kl", "gh","lo"]
print(list[1:3])

#How do you copy a list?
import copy
list = ["ba", "kl", "gh","lo"]
list1 = copy.copy(list)
print(list1)

#How do you remove duplicate elements from a list?
list = [20,10,30,80,17,30]
list1 = []
for i in list:
    if i not in list1:
        list1.append(i)
print(list1) 

#How do you find the maximum and minimum values in a list?
list = [20,10,30,80,17,30]
list1 = max(list)
list2 = min(list)
print(list1)
print(list2)

#How do you count occurrences of an element in a list?
list = [20,10,30,80,17,30]
target = 30
count = 0
for i in list:
    if i == target:
        count+=1
print(count) 

#How do you check whether an element exists in a list?
list = ["ba", "kl", "gh","lo"]
if "ba" in list:
    print("yes")
else:
    print("No")    

#Write a program to find the largest element in a list.
list = [20,10,30,80,17,30]
largest = list[0]
for i in list:
    if i > largest:
        largest = i
        print(largest)

#Write a program to find the second-largest element.
numbers = [10, 25, 5, 40, 15]

largest = numbers[0]
second = numbers[0]

for num in numbers:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

print("Second largest:", second)     

#Write a program to reverse a list without using reverse().
numbers = [10, 25, 5, 40, 15]
list = []
for i in numbers:
    list = [i]+list
print(list)

#Write a program to remove duplicates from a list.
numbers = [10, 25, 5, 40, 15,25,10]
list = []
for i in numbers:
    if i not in list:
        list.append(i)
print(list)

#Write a program to find duplicate elements.
numbers = [10, 25, 5, 40, 15,25,10]
list = []
list1 = []
for i in numbers:
    if i not in list:
        list.append(i)
    elif i not in list1:
            list1.append(i)
print(list1)  

#Write a program to find even and odd numbers in a list.
numbers = [10, 25, 5, 40, 15,25,10]
for i in numbers:
    if i % 2==0:
        print(i)
    elif i %2!=0:
        print("odd numbers:",i)    

#Write a program to find the sum of all elements.
numbers = [10, 25, 5, 40, 15,25,10]
print(sum(numbers))

numbers = [10, 25, 5, 40, 15,25,10]
total = 0
for i in numbers:
    total = total + i
print(total)

#Write a program to find the common elements between two lists.
number = [10, 25, 5, 40, 15,25,10]
numbers = [5, 2, 8, 1, 3]
common = set(numbers)& set(numbers)
print(common)

for i in range(len(numbers)):
    for j in range(0, len(numbers) - i - 1):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

print("Sorted list:", numbers)

def string_to_number(s):
        return int(s)
s = "1234"
print(string_to_number(s)) 

def minimum(arr):
    min = arr[0]
    for item in arr:
        if item<min:
            min = item
    return min
k =[5,8,9,62,1,9]
print(minimum(k))    



def count_by(x, n):
    return [x * i for i in range(1, n + 1)]
print(count_by(2,5))

k =[5,8,9,62,1,9]
s = []
for i in k:
    if i!=62:
        s.append(i)
   
print(s) 

k =[5,8,9,62,1,9]
s = []
for i in k:
    if i!=62:
        s.append(i)    
print(s)

def square_digits(num):
    result = str(num)
    for item in result:
        x = int(item)
        y =x**2
        z = str(y)+result
        d = int(z)
    return d



def NonRepeating(s):
    d = {}
    for i in s:
        d[i]=d.get(i,0)+1
        for i in s:
            if d[i]==1:
                return d
    return None
s =   "leetcode"
print(NonRepeating(s))  

#Write a Python program to find the first duplicate character in a string, without using Counter.
s = "keerthi"
d = ""
for i in s:
    if i in d:
        print(i)
    else:    
        d = d + i
        
#Write a Python program to find the second-largest element in a list without using sort() or sorted()
list=[10, 5, 20, 8, 20, 15]
largest = list[0]
second = list[0]
for i in list:
    if i > largest:
        largest = i
    else:
        if i >second and i!= largest:
            second = i
#print(largest)  
print(second)           

# elif num > second and num != largest:
#         second = num


k = [10, 5, 20, 8, 20, 15]
x = []
for i in k:
    if i not in x:
        x.append(i)
print(x) 

#Write a Python program to count the frequency of each character using a dictionary.
s = "programming"
d = {}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d) 

# #Write a Python program to find the first non-repeating character in:
# s = "programming"
# d = {}
# for i in s:
#     d[i]=d.get(i,0)+1
#     break
#     if d[i]==1:
# print(i)

#first non occurrence character
def Non_ocuurrence_character(string):
    character = {}
    for i in string:
        character[i] = character.get(i,0)+1
        for i in string:
            if character[i]==1:
                return character
    return None  
print(Non_ocuurrence_character("aabbccdde"))

def NonRepeating(s):
    d = {}
    for i in s:
        d[i]=d.get(i,0)+1
    for i in s:
        if d[i]==1:
                return d
    return None
s =  [1,1,2,3,6,7,2,1,18,9]
print(NonRepeating(s)) 