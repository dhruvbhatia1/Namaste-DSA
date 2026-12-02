def basic_grid(n):
    # Each row has n columns, so i controls rows and j controls columns.
    for i in range(n):
        for j in range(n):
            print("*", end=" ")
        print()  # Move to the next row after each complete line.

def basic_triangle(n):
    # Row i has i + 1 stars: the inner loop count grows with the row number.
    for i in range(n):
        for j in range(i + 1):
            print("*", end=" ")
        print()

def count(n):
    # Print 1 through i on row i. This is a row-wise growing number pattern.
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

def reverse_count(n):
    # The inner loop starts at 1 and ends at n + 1 - i, so row length shrinks.
    for i in range(1, n + 1):
        for j in range(1, n + 2 - i):
            print(j, end=" ")
        print()

def space_triangle(n):
    # Right-aligned pattern: print decreasing leading spaces, then increasing stars.
    for i in range(1, n + 1):
        for j in range(n - i + 1):
            print(" ", end="")
        for k in range(1, i + 1):
            print("*", end="")
        print()

def switch(n):
    # Alternate 1 and 0 independently inside each row.
    for i in range(n):
        switch = 1
        for j in range(i + 1):
            print(switch, end=" ")
            # Flip the current value for the next position in the row.
            switch = 1 - switch
        print()
n = 5
# basic_grid(n)
# basic_triangle(n)
# count(n) 
# reverse_count(n)
# space_triangle(5)
switch(5)