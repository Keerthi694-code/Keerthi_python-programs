class HashTable:
    def __init__(self, size=7):
        self.data_map = [None]* size
        print("self.data_map:", self.data_map)

    def __hash(self, key):
        myhash = 0
        for letter in key:
            myhash = (myhash + ord(letter)*23)% len(self.data_map)
            print("insideforloop:",myhash)
        print("myhash:", myhash)    
        return myhash


    def printtable(self):
        for i, val in enumerate(self.data_map):
            print(i, ":", val)     

    def set(self,key,value):
        index = self.__hash(key)
        print("index:", index)
        if self.data_map[index] == None:
            self.data_map[index] = []
        self.data_map[index].append([key,value])

    def keys(self):
        Allkeys = []
        for i in range(len(self.data_map)):
            if  self.data_map[i] is not None:
                for j in range(len(self.data_map[i])):
                    Allkeys.append(self.data_map[i][j][0])        
        return Allkeys

hash1 = HashTable()
hash1.set('bolts', 1400)
hash1.set("screws", 900)
hash1.set("nuts", 200)
hash1.set("and", 400)
hash1.set("gliw", 500)
hash1.set("zzv", 800)
hash1.set("andqw", 700)
hash1.printtable()
print(hash1.keys())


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

#ANAGRAMS
def anagram(words):
    ana = {}
    for i in words:
        key = ''.join(sorted(words))
        if key not in ana:
            ana[key] = []
        ana[key].append(words)
    return list(ana.values())
words= ["eat", "bat", "bht", "tea"]
print(anagram(words))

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

def first_duplicate(nums):
    seen = {}

    for i in nums:
        if i in seen:
            return i
        else:
            seen[i] = 1

    return None

#Remove Duplicates While Preserving Order
nums = [1, 2, 2, 3, 4, 3, 5, 1]
k = nums.sort()
print(k)
#dup = []
