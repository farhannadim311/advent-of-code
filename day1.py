import math
start = 50
res = 0
count = 0
with open("test.txt", "r") as f:
    for line in f:
        dir = line[0]
        mag = int(line[1:])
        #Case 1
        if(dir == "L"):
            m = start + mag
            start -= mag
            if(start <= 0):
                res = res +  m // 100
                start = (100 + start) % 100
        elif(dir == "R"):
            start = start + mag
            res = res + start // 100
            start = start % 100
        count += 1
print(res)
