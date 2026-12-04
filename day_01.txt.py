
buffer = [0]*1000
with open("input/i_d1.txt", "r") as f:
    for l in f:
        buffer[int(l)] += 1

print(buffer)
out = sorted(range(1000), key = lambda i:buffer[i], reverse=True)[:3]
print(out[0]*out[1]*out[2])