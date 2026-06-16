n = int(input("Value:"))
x = input("Unit [meters/inches]:")

if x == "meters":
    n = n*39.3700787
    print(n," inches")
elif x == "inches":
    n = n/39.3700787
    print(n," meters")
