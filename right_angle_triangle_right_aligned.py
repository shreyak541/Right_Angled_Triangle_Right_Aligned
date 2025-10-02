print("          Right Angled Triangle - Right Aligned            ")
print("------------------------------------------------------------")

n = int(input("\nEnter number of rows: "))

for i in range(1, n+1):
    print(" " * (n-i) + "*" * i)
