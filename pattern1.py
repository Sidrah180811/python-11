print("Half pyramid pattern")
row= int(input("Enter the amnt of rows"))
for i in range (row):
    for j in range (i+1):
        print("*", end="  ")
    print()