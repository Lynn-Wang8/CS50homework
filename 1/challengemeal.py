def main():
    time=input("What time is it? ")
    if 7<=convert(time)<=8:
        print("breakfast time")
    elif 12<=convert(time)<=13:
        print("lunch time")
    elif 18<=convert(time)<=19:
        print("dinner time")


def convert(a):
    if a.endswith("a.m.") or a.endswith("p.m."):
        m = a[:-4]
        m = m.strip().split(":")
        hours = int(m[0])
        minutes = int(m[1])
        if a.endswith("p.m."):
            hours = hours + 12
        elif a.endswith("a.m."):
            hours = hours
        return float(hours + minutes / 60)
    else:
        a=a.split(":")
        hours=int(a[0])
        minutes=int(a[1])
        return float(hours + minutes / 60)
main()