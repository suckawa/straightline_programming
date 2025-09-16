import math
import stdio
import sys

# Receive r and t
r = float(sys.argv[1])
t = float(sys.argv[2])

# Change degrees to radians
t = math.radians(t)

# Set x and y to cartesian values
x = r * math.cos(t)
y = r * math.sin(t)

# Construct the message
message = str(x) + " " + str(y)

# Print
stdio.writeln(message)