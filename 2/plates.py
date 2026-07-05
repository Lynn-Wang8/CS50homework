def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    s=list(s)
    if len(s)<2 or len(s)>6:
        return False
    if not s[0].isalpha() or not s[1].isalpha():
        return False
    for i in s:
        if not i.isalpha() and not i.isdigit():
            return False
    q=[]
    p=0
    for idx,j in enumerate(s):
        if j.isalpha():
            p=idx
        elif j.isdigit():
            q.append(idx)
    if not q:
        return True
    if p>min(q) or s[min(q)]=="0":
        return False
    else:
        return True
main()