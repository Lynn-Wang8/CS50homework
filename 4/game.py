import random
while True:
    x=input("Level: ")
    if x.isdigit() and int(x) > 0:
        break
    else:
        continue
n=random.randint(1,int(x))
while True:
    y=input("Guess: ")
    if y.isdigit() and int(y)>0:
        y=int(y)
        if y<n:
            print("Too small!")
            continue
        elif y>n:
            print("Too large!")
            continue
        else:
            print("Just right!")
            break
    else:
        continue