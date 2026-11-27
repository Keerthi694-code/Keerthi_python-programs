class cookie:
    def __init__(self, color):
        self.color=color

    def getcolor(self):
        return self.color

    def setcolor(self, color):
        self.color = color  
          

s = cookie("blue")
s1 = cookie("yellow")


print("cookie one is", s.getcolor())
print("cookie two is", s1.getcolor()) 

s.setcolor("green")
print("\ncookie one now is", s.getcolor())  

# LinkedList
head = {"value":11, "next":{"value":3, "next":{"value":23, "next":{"value":7, "next":"none"}}}}

print(head["next"]["next"]["next"]["value"])
#print(my_linked_list.head.next.next.value) 


class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class Linkedlist:
    def __init__(self,value):
        new_node = Node(value)   
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
            self.length+=1

    def pop(self):
        if self.length==0:
            return Node
        temp = self.head
        pre = self.tail
        while(temp.next):
            pre = temp
            temp = temp.next
        self.tail =   pre
        self.tail.next = None
        self.length-1
        if self.length ==0:
            self.head = Node
            self.tail = Node
        return temp  

    def prepend(self, value):
        new_node = Node(value)
        if self.length ==0:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.tail = new_node
            self.length +=1 
         




Linkedlist1 = Linkedlist(1) 
Linkedlist1.append(5)
Linkedlist1.prepend(10)
print(Linkedlist1.tail.value)  
print(Linkedlist1.pop())  
print(Linkedlist1.pop())
print(Linkedlist1.pop())  

#find median:
def median(arr1, arr2):
    arr = arr1 + arr2
    arr.sort()

    n = len(arr)

    if n % 2 == 1:
        return arr[n // 2]
    else:
        return (arr[n // 2 - 1] + arr[n // 2]) / 2
arr1 = [4,2,6]
arr2 = [5,8,3]        
print(median(arr1,arr2))        

    


