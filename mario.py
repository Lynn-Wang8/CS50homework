def main():
    a=int(input("Enter the width of the square: "))
    b=int(input("Enter the height of the square: "))
    print_square(a,b)
def print_square(width,height):
    for i in range(height):
        for j in range(width):
            print("#", end="")
        print()
main()