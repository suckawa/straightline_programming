import stdio
import sys

# Receive the T and the V
m1 = float(sys.argv[1])
m2 = float(sys.argv[2])
r = float(sys.argv[3])

# Set G value
g = 6.674 * 10**-11

# Compute gravitational force
f = g*(m1*m2//r**2)

# Print
stdio.writeln(f)

