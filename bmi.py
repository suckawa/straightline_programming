import stdio
import sys

# Receive weight and height
w = float(sys.argv[1])
h = float(sys.argv[2])

# Calculate BMI
bmi =  w//(h **2 )

# Print
stdio.writeln(bmi)
