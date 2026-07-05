menu={
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

b=0
while True:
    try:
        p=input("Item: ").lower().title()
        b+=float(menu[p])
        print(f"Total: ${b:.2f}")
    except EOFError:
        break
    except KeyError:
        continue
