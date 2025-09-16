import stdio
import sys

# Accept name (str) and age (str) as command-line arguments.
name = sys.argv[1]
age = sys.argv[2]

# Set message to "<name> is <age> years old.".
message = name + " is " + age + " years old."

#Write message to standard output.
stdio.writeln(message)