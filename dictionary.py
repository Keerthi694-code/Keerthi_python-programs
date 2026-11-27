# dict1 = {"apple":20 , "cherry":30, "kiwi":50}
# s = dict1.get("kiwi")
# print(dict1["kiwi"])
# print(s)

dict2 = {"kee":20 , "sai": 30} 
dict2["kee"] = 50
print(dict2) 
print (len(dict2))


def num():
    for i in range(0,101):
        print(i)
num() 

# # Function call with both types of arguments
# myFun(name='dandu', mid='sai',last="keerthi")

# s = lambda x,y: x+y
# print(s(1,2))

# lambda argumetns:expression

s = lambda:(1,2,3,4,5)
print(s())

d = {1 : "zamun", 2 : "kiwi", 3 : "orange", "banana":9}
print(d)
d[1]="laddu"
print(d)
d["age"] =10
print(d)
print(d.get(1))
print(d[2])
print(len(d))
print(d["banana"])

import operator
k = {"orange":5, "laddu":2, "apple":10}
s = dict(sorted(k.items()))
print(s)


a = {"name":"kee", "name":"anbu"}
b = {"na":"sa", "me":"an"}
c = a | b
print(c)


keys = ["a", "b", "c"]
values = [1, 2, 3]
d = dict(zip(keys, values))
print(d)

d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}
d1.update(d2)


4

list1 = [("keerthi",20) ,("sai",10)]
def search():
    inputvalue = int(input("enter the serach value:"))
    for k,v in list1:
        if v == inputvalue:
            return k
    return None
print(search())                



 

