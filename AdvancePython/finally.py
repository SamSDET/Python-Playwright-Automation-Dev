def division(x,y):
    try:
        c =x/y
        print(c)
    except Exception as e:
        print(e)
    finally:
        print("System is performing Division")

a = int(input("Enter Number 1: "))
b = int(input("Enter Number 2: "))
division(a,b)
