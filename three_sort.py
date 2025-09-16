import stdio
import sys

# Receive x, y, and z int
x = int(sys.argv[1])
y = int(sys.argv[2])
z = int(sys.argv[3])

# Sort the numbers from smallest to largest
first = min(x ,y, z)
last = max(x, y, z)
middle = x + y + z - first - last

# Print
stdio.writeln(str(first) + " " + str(middle) + " " + str(last))
