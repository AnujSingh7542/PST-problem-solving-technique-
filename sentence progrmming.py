# A Teacher wants to help children to learn alphabet by displaying them in a programing triangular pattern.
#  Write a python program to print alphabet from A in each rows, increasing the number of alphabet in every sufficiant rows
n =int(input("Enter the no of rows:"))
for i in range(1,n+1):
    ch = 65
    for j in range(i):
        print(chr(ch), end=" ")
        ch = ch + 1
    print()