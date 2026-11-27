# Reverse a string without using built-in functions.
string = "keerthi"
rev = ""
for item in string:
    rev = item + rev
print("reverse of a string:",rev)    

# Check whether a string is a palindrome.
string = "madam"
if string ==string[::-1]:
    print("yes string is palindrome")
else:
    print("yes string is not palindrome")

# Find the second-largest number in a list.
numbers = [10,2,30,15,50,30]
largest = numbers[0]
second = numbers[0]
for i in numbers:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i !=largest:
        second = i
print("second largest number is:", second)            

# Find duplicate elements in a list.
numbers = [10,2,30,15,50,30,2]
dup = []
for item in numbers:
    if numbers.count(item)>1 and item not in dup:
        dup.append(item)
print("Duplicate element in numbers is:", dup)        
# Remove duplicates from a list without using set().
numbers = [10,2,30,15,50,30,2]
def duplicates(numbers):
    dup = []
    for item in numbers:
        if item not in dup:
            dup.append(item)
    return dup
print("Removing duplicates in numbers:",duplicates(numbers))        

# Find the first non-repeating character in a string.
string = "welcometwelcome"
def nonrepeating(string):
    d = {}
    for i in string:
        d[i]=d.get(i,0)+1
    for i in string:
        if d[i]==1:
            return i
print("nonrepeating charater in string is:",nonrepeating(string))           

# Find the maximum occurring character in a string.
string = "welcometwelcomeww"
def maximumoccuring(string):
    d = {}
    for item in string:
        d[item]=d.get(item,0)+1
    for item in string:
        if d[item]>1:
            return item
print("maximun occuring element is:",maximumoccuring(string))  

string = "welcometwelcomeww"
def maximumoccuring(string):
    d = {}
    for item in string:
        d[item]=d.get(item,0)+1
    max_length = max(d, key=d.get)
    return max_length
print("maximun occuring element is:",maximumoccuring(string))

# Find the frequency of each character in a string.
string = "automation"
def frquency(string):
    d = {}
    for item in string:
        d[item]=d.get(item,0)+1
    return d
print("frequency of each character in a string:", frquency(string))    

# Check whether two strings are anagrams.
string1 = "eat"
string2 = "ate"
if sorted(string1)==sorted(string2):
    print("strings are anagrams")
else:
    print("strings are not anagrams")    

# Find the longest word in a sentence.
sentence = "python is automation"
def longestword(sentence):
    result = sentence.split()
    longest = ""
    for i in result:
        if len(i)> len(longest):
            longest = i
    return longest 
print("longest word in a sentence:",longestword(sentence))        


# Find the longest substring without repeating characters.
s = "abcabcbb"
def longestsubstring(s):
    longest = ""
    result = []
    for i in s:
        if i in result:
            result = result[result.index(i)+1:]
        result.append(i)
        if len(result)> len(longest):
            longest = "".join(result)
    return longest   
print("longest substring without repeating characters:",longestsubstring(s))    

# Find the longest palindromic substring.
string = "hellisannasmith"
def longestpalindrome(string):
    longest = ""
    for i in range(len(string)):
        for j in range(i,len(string)):
            substring = string[i:j+1]
            if substring == substring[::-1]:
                if len(substring)>len(longest):
                    longest = substring
    return longest            
print("Longest substring:",longestpalindrome(string))                    

# Find the missing number in a list from 1 to N.
numbers = [1,2,3,5]
n = len(numbers)+1
expected = n*(n+1)//2
total = sum(numbers)
Missing = expected-total
print(Missing)

# Find common elements between two lists.
list1 = [10,5,3]
list2 = [10,5,2]
def common(list1,list2):
    result = []
    for i in list1:
        for j in list2:
            if i ==j:
                result.append(i)
    return result
print("common elements:",common(list1,list2))            

# Find pairs whose sum equals a target value.
list1 = [5,4,10,6,2]
target = 9
def equals(list1,target):
    result = []
    seen = {}
    for i,j in enumerate(list1):
        comp = target -j
        if comp in seen:
            result.append((comp,j))
        seen[j]=i    
    return result
print(equals(list1,target)) 

# Find the maximum and minimum numbers in a list.



# Sort a list without using sort() or sorted().



# Move all zeros to the end of a list.



# Rotate a list by K positions.



# Find the intersection of two lists.



# Count vowels and consonants in a string.



# Reverse each word in a sentence.



# Reverse the order of words in a sentence.



# Find the first repeated character in a string.



# Check whether a number is an Armstrong number.



# Check whether a number is prime.



# Print all prime numbers between 1 and 100.



# Find the factorial of a number.



# Print the Fibonacci series.



# Check whether a number is a perfect number.



# Find the GCD of two numbers.



# Find the LCM of two numbers.



# Check whether a number is a palindrome.



# Find the sum of digits of a number.



# Reverse an integer without converting it into a string.



# Find the power of a number without using **.



# Print the multiplication table of a number.



# Print a right-angle triangle star pattern.



# Print a pyramid star pattern.
#n = 5

# Upper pyramid
for i in range(1, 10):
    for j in range(10-i):
        print(" ", end="")
    for k in range(2*i-1):
        print("*", end="")
    print()


# Print a diamond star pattern.



# Print Floyd's triangle.



# Find the largest and smallest word in a sentence.



# Count the number of words in a sentence.



# Find elements that appear only once in a list.



# Merge two sorted lists.



# Flatten a nested list.



# Find the maximum sum of a contiguous subarray.



# Find the most frequent element in a list.



# Convert two lists into a dictionary.



# Group anagrams from a list of words.

# What is a list in Python? Explain its characteristics.



# What is the difference between a list and a tuple?



# What is the difference between append() and extend()?



# What is the difference between insert() and append()?



# What is the difference between remove(), pop(), and del?



# What is the difference between sort() and sorted()?



# How do you reverse a list in Python?



# What is list slicing? Explain with examples.



# # What is the difference between shallow copy and deep copy?
# Any change happens to outer list will effect to inner list.
# deep copy is fully independently..Even if there is any change ntg will effect inner list.


# How do you remove duplicates from a list?
numbers = [10,2,2,5,10,6]
dup = []
for i in numbers:
    if i not in dup:
        dup.append(i)
print(dup)        

# # Can a list contain different data types?
# List, Tuple, Dictionaries, strings

# # Are Python lists mutable or immutable?
# Tuples, strings are immutable.
# lists are mutable


# # What is list comprehension? Explain with an example.
# list comprehension is writing code in one line.
# list = [i for i in range(1,8) if i%2==0]
# print(list)
# 
# Find prime numbers from 1to 100
total=0
for i in range(1,101):
    if i>1:
        for j in range(2, i):
            if i %j ==0:
                break
        else:
            total+=i
            print(total)








