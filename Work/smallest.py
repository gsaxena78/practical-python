a=1
b=3
c=2

if(a < b):
    if(a < c):
        print(f"Smallest = {a}")
    else:
        print(f"Smallest = {c}")
else:
    if(b < c):
        print(f"Smallest = {b}")
    else:
        print(f"Smallest = {c}")
