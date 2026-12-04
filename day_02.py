
#r -> o -> y -> g -> b -> v
# red to red is 6  so if    r = 0 then  final-start mod 6
waypoints = { "r":0, "o":1, "y":2, "g":3, "b":4,"v":5}
def dist(start,end):
    if end>start:
        return end-start
    else:
        return 6-start+end
with open("input/i_d2.txt") as f:
    instructions = [ ]
    for line in f:
        for el in line.strip():
            instructions.append(el)
    sum=0
    instructions = ["r",*instructions] # Used AI. forgot that you start at r 
    for i in range(0,len(instructions)-1):
        sum+= dist(waypoints[instructions[i]],waypoints[instructions[i+1]])
        print(sum)

print(sum)

