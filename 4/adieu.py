name=[]
while True:
    try:
        a=input()
        name.append(a)
    except EOFError:
        break
if len(name)==1:
    print(f"Adieu, adieu, to {name[0]}")
elif len(name)==2:
    print(f"Adieu, adieu, to {name[0]} and {name[1]}")
else:
    print(f"Adieu, adieu, to {', '.join(name[:-1])}, and {name[-1]}")