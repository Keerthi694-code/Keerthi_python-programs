s = "keerthi"
print(s[::-1])
print(s[1:4])
print(s[4:7])

s = "keerthi"
for i in s:
    print(i)

s= "keerthi"
s1 = ""
count = 1
for i in range(1, len(s)):
    if s[i] == s[i-1]:
        count = count + 1
    else:
        s1 = s1 + s[i-1] + str(count)
        count = 1
s1 = s1+s[-1]+str(count)
print(s1)  

s = "keerthi"
s1 = ""
for i in s:
    s1 = i + s1
print(s1)  

   
s = "amma"
if s[0::] == s[::-1]:
    print("palindrome")
else:
    print("not palindrome") 


s = "keerthi"
s1 = ""
for i in s:
    if i not in s1:
        s1 += i
print(s1)  

s = "keerthi"
c = ""
for i in s:
    if i not in c:
        c = i + c
print(c) 

s = "AmmA"
if s[0::] == s[::-1]:
    print("palindrome")
else:
    print("not palindrome")    

for i in range(2, 10):
    print(i)

k = 9
for i in range(2, k):
    if k %i == 0:
        print("prime")
    else:
        print("not prime")  


        
s = "keerthi"
s1 = ""
for i in s:
    s1 = i + s1
print(s1) 

s = "swiss"

for i in s:
    if s.count(i) == 1:
        print(i)
        
#Reverse a string
s = "keerthi"
s1 = ""
for i in s:
    if i not in s1:
        s1 = i + s1
print(s1) 

#Palindrome
s = "MADAM"
if s[0:] == s[::-1]:
    print("palin")
else:
    print("not palin")    

#Count character frequency
s = "keerthi"
s1 = {}
for i in s:
    if i in s1:
        s1[i]+=1
    else:
        s1[i]=1
print(s1)

#How do you check whether two strings are anagrams?
s = "eat"
s1 = "tea"
print(s[0:3])
print(s1[0:3])
if sorted(s) == sorted(s1):
    print("ana")
else:
    print("not ana")    
           
#Write a program to reverse a string.  
s = "keerthi"
s1 = ""
for i in s:
    s1 = i +s1
print(s1)

#Check whether a string is a palindrome.
s = "madam"
s1 = s[::-1]
print(s1)
if s == s1:
    print("palindrome")
else:
    print("not palindrome")  

#Count the number of characters in a string.
s = "keerthi"
print(s.count("e")) 

#Count vowels and consonants.
s = "keerthidhnbkinebabuiioutnhjklpqmn"
vowels = 0
con = 0
for i in s:
    if i.lower() in "aeiou":
        vowels +=1
    if i.isalpha():
        con +=1
print("vowels:", vowels)
print("cons:", con)  

#Count uppercase and lowercase characters.
s = "Keerthidhnbkinebabuiioutnhjklpqmn"
upper = 0
lower = 0
for i in s:
    if i.isupper():
        upper+=1
    if i.islower():
        lower+=1
print(upper)
print(lower)            

#Count spaces in a string.
s = " Python is easy to learn "
count = 0
for i in s:
    if i == " ":
        count +=1
print(count) 

#Find the length of a string without using len().
s = "keerthi"
count = 0
for i in s:
    count +=1
print(count) 

#Convert lowercase characters to uppercase without using upper()
s = "keerthi"

result = ""

for i in s:
    if 'a' <= i <= 'z':
        result += chr(ord(i) - 32)
    else:
        result += i

print(result)

#Remove spaces from a string.
s = "Python is easy to learn "
s1 = ""
for i in s:
    if i != " ":
        s1+=i
print(s1)        

def DNA_strand(dna):
    L=[]
    for i in dna:
        if i=="A":
            L.append("T")
        elif i=="T":
            L.append("A")
        elif i=="G":
            L.append("C")
        elif i=="C":
            L.append("G")
            return "".join(L)

# def is_square(n):
#     if n < 0:
#         return False

#     root = int(n ** 0.5)
#     return root * root == n   

s = "keerthi"
s1 = {}
for i in s:
    if i in s1:
        s1[i]+=1
    else:
        s1[i]=1
print(s1)

a = 10
b = 20
a,b = b,a
print(a)
print(b)

s = "keerthi"
print(s[::2])

s = "aaabbcccc"
d = {}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d) 

s = "a3b2c5"
result = ""
for i in range(0,len(s),2):
    character = s[i]
    count = int(s[i + 1])
    result += character * count
print(result)


# def alphabet_position(text):
#     x = "1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26"
#     y = "abcdefghijklmnopqrstuvwxyz"

#     z = []

#     for i in text.lower():
#         if i.isalpha():
#             position = y.index(i) + 1
#             z.append(str(position))

#     return " ".join(z)





y = "abcdefghijklmnopqrstuvwxyz"
s = "a3b2c5"
z = "a"
index1 = y.index(z)
print(index1)

s = "automation testing automation python testing"
words = s.split()
result = {}
for i in words:
    if i in result:
        result[i]+=1
    else:
        result[i]=1   
print(result) 


def Non_ocuurrence_character(string):
    character = {}
    for i in string:
        character[i] = character.get(i,0)+1
        for i in string:
            if character[i]==1:
                return character
    return None  
print(Non_ocuurrence_character("swiss"))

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

def anagram(words):
    ana = {}
    for i in words:
        key = ''.join(sorted(i))
        if key not in ana:
            ana[key] = []
        ana[key].append(i)
    return list(ana.values())
words= ["eat", "bat", "bht", "tea"]
print(anagram(words))

nums = [1, 2, 3, 2, 4, 1, 5]
s = []
for i in nums:
    if i not in s:
        s.append(i)
    else:
        print(i)    
print(s) 

nums = [10, 5, 8, 20, 15]

s = 0
l = 0

for i in nums:
    if i > s:
        l = s
        s = i
    elif i > l:
        l = i
print(l) 

nums = [4, 2, 7, 2, 8, 4, 9]
unique =[]
dup = []
for i in nums:
    if i not in dup:
        dup.append(i)
    else:
        unique.append(i)   
print(unique)
print(dup)         


#Remove Duplicates While Preserving Order
nums = [1, 2, 2, 3, 4, 3, 5, 1]

dup=[]
for i in nums:
    if i not in dup:
        dup.append(i)
print(dup)  

#Ana
s1 = "listend"
s2 = "silentc"
d = {}
for i in s1:
    d[i]=d.get(i,0)+1
for i in s2:
    if i in d:
        d[i]-=1
print(d)            

#Find the element with the highest frequency without using Counter().
nums = [2, 4, 7, 2, 8, 4, 9, 2]
count = {}
for i in nums:
    count[i]=count.get(i,0)+1
max = 0
result= None
for i in count:
   if count[i] > max:
    max = count[i]
    result = i
print(result)  

def Non_ocuurrence_character(string):
    character = {}
    for i in string:
        character[i] = character.get(i,0)+1
        for i in string:
            if character[i]==1:
                return i
    return None  
print(Non_ocuurrence_character("welcomtrwelcome")) 

def non_occurence(numbers):
    d = {}

    for i in numbers:
        d[i] = d.get(i, 0) + 1

    for i in numbers:
        if d[i] == 1:
            print(i)

numbers = [1, 1, 1, 8, 6, 9, 2, 3, 2, 3]
non_occurence(numbers)


def non_occurence(numbers):
    d = {}
    for i in numbers:
        d[i]= d.get(i,0)+1
    for i in numbers:    
        if d[i]==1:
            print(i)
    
numbers= [1,1,1,8,6,9,2,3,2,3]
non_occurence(numbers) 

# Reverse a number.
number = 52486
# s = str(number)
# print(s)
reverse = ""
for i in str(number):
    reverse = i + reverse
print(int(reverse))

#Print repeated numbers
numbers = [4,1,2,3,4,5,1,25,7,4,1,2]
seen = []
for i in numbers:
    if numbers.count(i)>1 and i not in seen:
        print(i)

def Non_ocuurrence_character(string):
    character = {}
    for i in string:
        character[i] = character.get(i,0)+1
    for i in string:
        if character[i]==1:
            return i
    return None  
print(Non_ocuurrence_character("welcomtrwelcome"))  

numbers = [1, 2, 3, 5]
n = len(numbers) + 1
expected_sum = n * (n + 1) // 2
actual_sum = sum(numbers)
missing = expected_sum - actual_sum
print(missing)

numbers = [1, 2, 3, 5, 6, 7, 8]
n = len(numbers)+1
f = n*(n+1)//2
t = sum(numbers)
expected = f -t
print(expected)

numbers = [20, 15, 10, 5]
largest = numbers[0]
second = numbers[0]
for i in numbers:
    if i >largest:
        second = largest
        largest = i
    elif i >second and i!=largest:
        second = i
print(second) 