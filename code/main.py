
# Storage System by Felix & Jonas

# Importing Libraries and Files
from stepper_control import move_mm
from stepper_control import cleanup
from homing import home_axis
from homing import pos
from homing import goto
print("Loaded libraries")



try:
    # Homin axes, cause they need ti know where they are
    home_axis("X")
    home_axis("Y")
    # go to coordiante 10,10 for testing

    goto(10, 10) #try moving to coordinates (10, 10)


#cleanupgpios so it doesent give clonflic
finally:
    cleanup() #cleanup pins 
    print("Program ended") #print sucess message