for i in range(5):
    for j in range(5):
        if j <= i:
            print("*", end=" ")
    print("\n")

for i in range(5):
    for j in range(5):
        if j <= i:
            print(i, end=" ")
    print("\n")

for i in range(5):
    for j in range(5):
        if j <= i:
            print(j, end=" ")
    print("\n")

for i in range(1,6):
    for j in range(1,i+1):
        print("*", end=" ")
    print()

for i in range(1,6):
    for j in range(1,i+1):
        print(j, end=" ")
    print()

for i in range(1,6):
    for j in range(1,i+1):
        print(i, end=" ")
    print()

# for i in range(5):
#     print(i)