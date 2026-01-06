def flip(x,y):
    f=0
    while(x>0 or y>0):
        a=x&1
        b=y&1
        if a!=b:
            f+=1
        x>>=1
        y>>=1
    return f
x=int(input("Enter number 1:"))
y=int(input("Enter number 2:"))
print(f"Number of flips needed is {flip(x,y)}.")