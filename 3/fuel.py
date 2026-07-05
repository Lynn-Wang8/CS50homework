while True:
    try:
        p=input("Fraction:").split("/")
        x,y=int(p[0]),int(p[1])
        if not (0 <= x <= y):
            raise ValueError
        q=round(x/y*100)
        break
    except (ZeroDivisionError, ValueError):
        continue
if q<1: 
    print("E")
elif q>=99:
    print("F")
else:
    print(f"{q}%")