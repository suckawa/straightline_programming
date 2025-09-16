import stdio
import sys

# Receive the T and the V
t = float(sys.argv[1])
v = float(sys.argv[2])

# Calculate the wind chill
w = 35.74 + 0.6215*t + (0.4275*t - 35.75)*v ** 0.16

# Write
stdio.writeln(w)