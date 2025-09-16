import math
import stdio
import stdrandom
import sys

# Receive a and b
a = int(sys.argv[1])
b = int(sys.argv[2])

# Set x1, x2, and x3 as random numbers drawn from the interval
x1 = stdrandom.uniformFloat(a, b)
x2 = stdrandom.uniformFloat(a, b)
x3 = stdrandom.uniformFloat(a, b)

# Define m, var, and std
m = (x1 + x2 + x3 ) / 3
var = ((x1 - m)**2 + (x2 - m)**2 + (x3 - m)**2) / 3
std = math.sqrt(var)

# Structure the message
message = str(m) + " " + str(var) + " " + str(std)

# Print
stdio.writeln(message)
 