ku={}
while True:
    try:
        a=input()
        a=a.upper()
        ku.setdefault(a,0)
        ku[a]+=1
    except EOFError:
        break
for item in sorted(ku):
    print(f"{ku[item]} {item}")