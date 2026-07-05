a=0
while a<50:
    c=int(input("Insert Coin: "))
    if c in [25, 10, 5]:
        a += c
        if a < 50:
            print("Amount Due:",50-a)
        else:
            print("Change Owed:",a-50)
    else:
        print("Amount Due:",50-a)   