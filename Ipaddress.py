ip = input("Enter IP address: ")

parts = ip.split(".")

if len(parts) != 4:
    print("Invalid IP address")
else:
    valid = True

    for part in parts:
        if not part.isdigit():
            valid = False
            break 

        num = int(part)

        if num < 0 or num > 255:
            valid = False
            break

    if not valid:
        print("Invalid IP address")
    else:
        first = int(parts[0])

        if 1 <= first <= 126:
            print("Valid IP address")
            print("Class A")

        elif 128 <= first <= 191:
            print("Valid IP address")
            print("Class B")

        else:
            print("Valid IP address")
            print("Not Class A or Class B")


import re

ip = "192.168.1.10"

pattern = r"^(25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)(\.(25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)){3}$"

if re.fullmatch(pattern, ip):
    print("Valid IPv4 address")
else:
    print("Invalid IPv4 address")   


#new_vision
# reverse of alist
numbers = [10,5,7,1,2,6,9,6,4]
rev = []
for i in range(len(numbers)-1,-1,-1):
    rev.append(numbers[i])
print(rev) 

#first occurence of a string
string = "welcometwelcome"
def occurence(string):
    d = {}
    for i in string:
        d[i]=d.get(i,0)+1
    for i in string:
        if d[i]==1:
            return i
print(occurence(string)) 

#check whether string is present or not
string = "python is automation"
if "is" in string:
    print("present")
else:
    print("not present")

#reverse of string
string = "keerthi"
rev = ""
for i in string:
    rev = i + rev
print(rev) 

#wipro
#Find Repeated numbers in alist.
numbers = [1,3,2,2]
result = []
for i in numbers:
    if numbers.count(i)>1 and i not in result:
        result.append(i)
print(result)  

#Find unique numbers in a list.
numbers = [10,2,2,3,3,5,4,8,4,3]
result = []
for i in numbers:
    if numbers.count(i)==1:
        result.append(i)
print(result) 

#Techm
#fizzbuzz program 1 to 100
for i in range(1,101):
    if i % 3 ==0:
        print("Fizz")
    elif i % 5 ==0:
        print("Buzz")
    elif i % 3 ==0 and i % 5 ==0:
        print("FizzBuzz")
    else:
        print(i)  

#piramid 
n = 5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ", end="")
    for k in range(2*i-1):
        print("*", end="")
    print()
for i in range(n-1,0,-1):
    for j in range(n-i):
           print(" ", end="")
    for k in range(2*i-1):
           print("*", end="")
    print()  

#allowlyn
#Find longest substring of palindrome 
string = "hellisannasmith"
def palindrome(string):
    result = ""
    for i in range(len(string)):
        for j in range(i,len(string)):
            substring = string[i:j+1]
            if substring == substring[::-1]:
                if len(substring)> len(result):
                    result = substring
    return result
print(palindrome(string)) 

#ASM
s = "a3b2c5"
result = ""
for i in range(0,len(s),2):
    character = s[i]
    count = int(s[i + 1])
    result += character * count
print(result)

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

    

         




