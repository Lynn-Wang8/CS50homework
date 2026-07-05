a=input("Input:")
b=""
for i in a:
    if i not in ["A","E","I","O","U","a","e","i","o","u"]:
        b=b+i
print(b)