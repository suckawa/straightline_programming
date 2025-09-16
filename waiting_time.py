import math
import stdio
import sys

# Declare L and T
l = float(sys.argv[1])
t = float(sys.argv[2])

# Set p as probability value
p = math.e**(-l*t)

# Print
stdio.writeln(p)
