import stdio
import sys

# Receive n1, n2, and p
n1 = int(sys.argv[1])
n2 = int(sys.argv[2])
p = float(sys.argv[3])

# Defining q
q = 1 - p

# Set p1 and p2 as probability values
p1 = (1 - (p/q)**n2) / (1 - (p/q)**(n1+n2))
p2 = (1 - (q/p)**n1) / (1 - (q/p)**(n1+n2))

# Seperate p1 and p2
message = str(p1) + " " + str(p2)

# Print money
stdio.writeln(message)