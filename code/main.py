
# Storage System by Felix & Jonas

# Importing Libraries and Files
from stepper_control import move_mm
from stepper_control import cleanup
from homing import home_axis
from homing import pos
print("Loaded libraries")



try:
    move_mm("X", 10) #try moving the motor to the right by 10mm

finally:
    cleanup() #cleanup pins 
    print("Program ended") #print sucess message