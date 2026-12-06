#File for the Homing functions used for The X and Y axis in min.py

#importing Libraries and Files
from stepper_control import move_mm
from gpiozero import Button 
from time import sleep

#Define Pins

X_ENDSTOP_PIN = 5
Y_ENDSTOP_PIN = 6


# set current pos to 0,0

pos = {
    "X": 0.0,
    "Y": 0.0
}


#define max movment at endstop
MOVING_DISTANCE_MM = 1000

#Setup Endstop Pins pullup

y_endstop = Button(Y_ENDSTOP_PIN, pull_up=True)
x_endstop = Button(X_ENDSTOP_PIN, pull_up=True)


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
# def goto for moving to specific coord in the cooridinate system

def goto(x ,y):
    print(f"Moving to coordinates: X={x}, Y={y}")
    # calculating relative movement for each axis 
    dx = x - pos["X"]
    dy = y - pos["Y"]



    #MOVE X
    if dx != 0:
        move_mm("X", dx)
        pos["X"] = x  # Update the current position after moving

    #MOVE Y
    if dy != 0:
        move_mm("Y", dy)
        pos["Y"] = y  # Update the current position after moving

    print(f"Drove at coordinates: X={pos['X']}, Y={pos['Y']}")  # Log the update postion

    #move towards endstop




    move_mm(
        axis,
        -MOVING_DISTANCE_MM,
        lambda: is_endstop_triggered(axis)

    )
    # check if entstop was reached sucessful

    if is_endstop_triggered(axis):
        print(f"Axis {axis} homed successfully")
        #updateing pos so the axis is now at 0.0
        pos[axis] = 0.0

        return True
    

    print(f"Axis {axis} homing failed")
    return False

    