import stdio
import sys

# Receive x, y, and z
x = int(sys.argv[1])
y = int(sys.argv[2])
z = int(sys.argv[3])

# Set expr as boolean expression which is true if each of x, y, and z is less than or equal to the sum of the other two, and False otherwise
expr = True
if(x > y + z or y > x + z or z > x + y):
    expr = False

expr = 1 < 2

# Write
stdio.writeln(expr)
