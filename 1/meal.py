def main():
    time=input("What time is it? ")
    if 7<=convert(time)<=8:
        print("breakfast time")
    elif 12<=convert(time)<=13:
        print("lunch time")
    elif 18<=convert(time)<=19:
        print("dinner time")

def convert(a):
    a=a.split(":")
    hours=int(a[0])
    minutes=int(a[1])
    return float(hours + minutes / 60)

main()