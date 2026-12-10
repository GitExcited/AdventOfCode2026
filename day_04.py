#start 5:48 ->6:58 holy sh** ONE STAR
#star 2: 6:58 -> 7:05 wow much faster
#idea: remove all ?? at the end
#
inputs = []
input_part_2 = ""
count = 0
with open("input/d4.txt", "r") as f:
    for line in f:
        instruction = line.strip('\n')
        input_part_2+=instruction
        instruction = instruction.rstrip('?')
        if instruction == "" or len(instruction)==1:
            count+=1
            continue
        seen = set()
        for char in instruction:
            if char not in seen and char !="?":
                seen.add(char)
        if len(seen) ==1:
            count+=1
            continue
        inputs.append(instruction)

#Idea: can we start with the shortest that would allow us to repeat the LEAST, and go backwards
# example [ a ? c ?] we begin by trying  asubstirng of length 1 = a fails.
#any length two fails, cause a? can never be c ?
# length 3 would be a ? c which compared to ? matches

def can_be_equal(substrings):
    # print(f"I received substrings {substrings}")
    positions = [[] for _ in range(len(substrings[0]))]
    length = len(substrings[0])
    for i in range(length):
        for s in substrings:
            #I need to check each position in the substring and create an array for each position.
            #If for position 1: the aray is empty,a dd it. if not, check if the element is the same.
            # if not the same. return false.
            # if ? , ignore
            current_s = s[i]
            if current_s =="?":
                continue
            current_pos = positions[i]
            if len(current_pos) ==0:
                positions[i].append(current_s)
            elif current_pos[0] != current_s:

                # print(f"{i}, {current_s} ,{positions}")
                return False
    return True

def helper(string_length, line):
    for i in range(1,string_length+1):
        wild_needed = i - string_length % i
        wild_line = line + "?" * wild_needed
        total_substrings = len(wild_line) / i
        possibly_equal_substrings = []
        # print(f"trying length{i}")
        for j in range(int(total_substrings)):
            possibly_equal_substrings.append(wild_line[j*i:(j+1)*i])
            # print(f"These can be possibly equal : {possibly_equal_substrings}")

        if can_be_equal(possibly_equal_substrings):
            # print(f"yes equal {i}")
            return  i
    return string_length


for line in inputs:
    # try substring 1, I need a functions that takes any number of strings and checks if they CAN
    # be equal to each other.
    sl = len(line) # line = '??y' string_length = 3
    # print(f"trying line {line}")
    addition = 0
    count += helper( string_length=sl, line=line)

print(count)

print(f"part 2 output {helper(len(input_part_2),input_part_2)}")

# print(can_be_equal(["?bcf","b???f","b?c??"]))




