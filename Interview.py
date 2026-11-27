#NewVision
#Reverse of a list.
numbers = [10,5,2,4,3,8,7]
result = []
for i in range(len(numbers)-1,-1,-1):
    result.append(numbers[i])
print(result)  

#Reverse of a string.
string = "keerthi"
result = ""
for i in string:
    result = i+result
print(result)  

#check if string present or not
string = "python is automation"
if "automation" in string:
    print("yes present")
else:
    print("not present") 

#First oocurrence
string = "welcometwelcome"
def occurence(string):
    d = {}
    for i in string:
        d[i]=d.get(i,0)+1
    for i in string:
        if d[i]==1:
            return i
print(occurence(string))

#Remove duplicates in alist.
numbers = [10,2,10,3,10,5,3]
remove = []
for i in numbers:
    if i not in remove:
        remove .append(i)
print(remove)   

#Wipro
#Find repeated elements in alist.
numbers = [3,1,2,2]
result = []
for i in numbers:
    if numbers.count(i)>1 and i not in result:
        result.append(i)
print(result)

#Find unique elements in a list.
numbers = [10,2,10,2,5]
unique = []
for i in numbers:
    if numbers.count(i)==1:
        unique.append(i)
print(unique)

#Techm
#fizzprogrom from 1 to 100
for i in range(1,101):
    if i%3==0 and i%5==0:
        print("FizzBuzz")
    elif i%3==0:
        print("Fizz")
    elif i %5 ==0:
        print("Buzz")
    else:
        print(i) 

#piramid program
n= 5
n+=1
for i in range(1,n+1):
    for j in range(i,n):
        print(" ",end="")
    for k in range(2*i-1):
        print(k, end="")
    print()
for i in range(n-1,0,-1):
    for j in range(i,n):
        print(" ",end="")
    for k in range(2*i-1):
        print(k, end="")
    print()

#== operator 
list1 =[1,2,3]
list2 = [1,2,3]
print(list1==list2)   

#allowyn
string = "hallisannasmith"
def palindrome(string):
    longest = ""
    for i in range(len(string)):
        for j in range(i,len(string)):
            substring = string[i:j+1]
            if substring == substring[::-1]:
                if len(substring)>len(longest):
                    longest = substring
    return longest
print(palindrome(string)) 

cmd:python -m venv test





                
