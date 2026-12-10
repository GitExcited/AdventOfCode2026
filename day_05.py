
with open("input/d5.txt") as f:
    for l in f:
        line = l.strip().split(" ")
        input = [el for el in line]
    print(input)
keys = ['[0->7]', '[/2]', '[1]', '[*8]', '[1->9]', '[oct]', '[*7]', '[bksp]', '[3]']

#start 9:15
#pause 9:27. Continue 12:00. Done 12:18. breal 12:33
#Idea: Only 3 keys can be chosen, every key is valid for each order.
# Idea: Find all numbers that can be got with 1 press (some are repeats). Then for each of those, find
#which numbs can be found with one more press ( some are repeats). That gives a new non repeating set
#run one more time.

#operate function returns the number after the operation
def operate(num,key) -> int:
    match key:
        case '[0->7]':
            return int(str(num).replace("0","7"))
        case '[/2]':
            return int(num//2)
        case '[1]':
            return int(num*10 +1)
        case '[3]':
            return int(num*10+3)
        case '[*8]':
            return int(num*8)
        case '[1->9]':
            return int(str(num).replace("1","9"))
        case '[*7]':
            return int(num*7)
        case '[bksp]':
            return int(num//10)
        case '[oct]':
            return int(format(num,'o'))
    return -1


# Function that finds all nums that you can reach from nums using one key :
def reaches (nums):
    reachable = set()
    for num in nums:
        for key in keys:
            out = int(operate(int(num),key))
            #part II only
            if out<=9999:
                reachable.add(out)
    return reachable


# PART I
# it1 = reaches([0])
# it2 = reaches(it1)
# it3 =reaches (it2)
# print()
# print(sum(int(x) for x in it3))


#PART II
it1 = reaches([0])
while True:
    it2 = reaches(it1)
    if it2 ==it1:
        break
    it1 = it2
print(sum(it2))

