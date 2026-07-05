import random
def main():
    a=get_level()
    score=0
    for i in range(10):
        x=generate_integer(a)
        y=generate_integer(a)
        got_correct = False
        for j in range(3):
            try:
                answer=int(input(f"{x} + {y} = "))
            except ValueError:
                print("EEE")
                continue
            if answer==x+y:
                got_correct = True
                break
            else:
                print("EEE")
                continue
        if not got_correct:
            print(f"{x} + {y} = {x+y}")
        else:
            score += 1
    print(f"Score: {score}")
def get_level():
    while True:
        x=input("Level: ")
        if x.isdigit() and x in ["1","2","3"]:
            return int(x)
def generate_integer(level):
    return random.randint(10**(level-1), 10**level - 1)
if __name__ == "__main__":
    main()