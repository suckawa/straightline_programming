import math
import stdio
import sys

# Receive t1, n1, and n2
t1 = float(sys.argv[1])
n1 = float(sys.argv[2])
n2 = float(sys.argv[3])

# Convert degrees to radians
t1 = math.radians(t1)

# Set t2 as angle of refraction 
t2 = math.asin((n1 / n2) * math.sin(t1))

# Convert radians to degrees
t2 = math.degrees(t2)

# Print
stdio.writeln(t2)
