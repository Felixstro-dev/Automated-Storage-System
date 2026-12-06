#Imports
from stepper_control import move_mm
from gpiozero import Button 


# Configurations

X_ENDSTOP_PIN = 5
Y_ENDSTOP_PIN = 6


# Define Max Travel Distance 
MOVING_DISTANCE_MM = 1000


# Hardware Configuration

y_endstop = Button(Y_ENDSTOP_PIN, pull_up=True)
x_endstop = Button(X_ENDSTOP_PIN, pull_up=True)

#Setup position to undefined for both axis, so it can be checked if they are homed or not
pos = {
    "X": None,
    "Y": None
}








#Checking if triggered and giving back y_endstop.is_pressed or x_endstop.is_pressed depending on the axis 



def is_endstop_triggered(axis):
    if axis == "X":
        return x_endstop.is_pressed
    elif axis == "Y":
        return y_endstop.is_pressed
    else:
        raise ValueError("Unknown axis:" + axis)




#defining the funcion for home_axis(x/y) it will check if endsstopp triggered and mve until its itrggered




def home_axis(axis):
    print("Homing axis: " + axis)
    # check if not already pressed



    if is_endstop_triggered(axis):
        print("Endstop already triggered for axis: " + axis)
        return False

    print(f"Moving axis {axis} towards endstop") #printing the log that axis is being moved towards the endstop
   
    # Move towards endstop until triggered


    move_mm(
    axis,
    -MOVING_DISTANCE_MM,
    lambda: is_endstop_triggered(axis)
)

    # Check if endstop was reached successfully
    if is_endstop_triggered(axis):
        print(f"Axis {axis} homed successfully")
        pos[axis] = 0.0
        return True

    print(f"Axis {axis} homing failed")
    return False


# def goto for moving to specific coord in the cooridinate system

def goto(x ,y):
    if pos ["X"] is None or pos["Y"] is None:
        raise ValueError("Both axes must be homed first before moving to a specific coordinate.")
    
    print(f"Moving to coordinates: X={x}, Y={y}")
    # calculating relative movement for each axis 


    dx = x - pos["X"]
    dy = y - pos["Y"]



    #MOVE X
    if dx != 0:
        move_mm("X", dx)
        pos["X"] = x  

    #MOVE Y
    if dy != 0:
        move_mm("Y", dy)
        pos["Y"] = y  

    print(f"Drove at coordinates: X={pos['X']}, Y={pos['Y']}")  

    