# A gardener plant trees in a square arrangement if the numnber of trees in each rows is equal to the number of trees forms a square number. write a python programme
# to display the total number of trees required for square arrangement of sides 1 to n.
n =int(input("Enter the number of sides"))
for i in range(1, n+1):
    for j in range(1, n+1):
        print("*", end=" ")
    print()