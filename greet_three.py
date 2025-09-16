import stdio
import sys

# Accept 3 names as command-line arguments.
name1 = sys.argv[1]
name2 = sys.argv[2]
name3 = sys.argv[3]

# Set message to greet 3 people
message =  "Hi " + name3 + ", " + name2 + ", " + "and " + name1 + "."

# Write message yes
stdio.writeln(message)