import math;
def printPS(s,ssize):
    PSsize=(int)(math.pow(2,ssize))
    o=0
    i=0
    for o in range(0,PSsize):
        for i in range(0,ssize):
            if ((o&(1<<i))>0):
                print(s[i],end=" ")
        print("")
sz=int(input("Input Array Size:"))
s=[]
for j in range(0,sz):
    n= int(input("Input Array Element:"))
    s.append(n)
printPS(s,len(s))