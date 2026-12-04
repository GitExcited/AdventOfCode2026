from operator import indexOf

buffer = [0]*1000
with open("input/i_d1.txt", "r") as f:
    for l in f:
        buffer[int(l)] += 1

out = sorted(range(1000), key = lambda i:buffer[i], reverse=True)
end = out.index(0)
last_elements = out[500-3:500]
print(last_elements[0]*last_elements[1]*last_elements[2])