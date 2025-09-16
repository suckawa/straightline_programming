import stdio
import stdrandom
import sys

# Receive n 
n = int(sys.argv[1])

# Set die1 and die2 as random integers
die1 = stdrandom.uniformInt(1, n)
die2 = stdrandom.uniformInt(1, n)

# Add die1 and die2 together
sum = die1 + die2

# Print
stdio.writeln(sum)
