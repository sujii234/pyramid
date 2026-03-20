rows = int(input("Enter number of rows: "))
for i in range(1, rows + 1):
    # spaces
    print(" " * (rows - i), end="")
    
    # stars
    print("*" * (2 * i - 1))
