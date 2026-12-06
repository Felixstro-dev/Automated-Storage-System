# Made by Felix & Jonas
#https://felixstro.dev
#https://joplay.xyz or his 13 other domains

# Notes

# The Program uses linux timings that CAN be inconsistent (next time make real step impulses)

# Import
from gpiozero import DigitalOutputDevice #for rpi pins
from time import sleep 
from math import sqrt #quadratwurzel


print("Imported Libaries")

# Configurations

#Stepper

MOTOR_STEPS = 200 # steps per round
MICROSTEPS = 16 # microstepping of driver
# Belt

BELT_TOOTH_SPACING = 2.0 #spacing between tooths
GEAR_TEETH = 20 #Count of tooth of the driving Gear
#Movement
MOVEMENT_SPEED = 20.0 #Speed in mm/s
ACCELERATION_SPEED = 100.0 # Acceleration in mm/s²

#Testing

MOVE_AXIS = "X"
MOVE_MM = 10 #here is the movement in mm. -10 is minus 1 centimeter leftmcause X motor.

#Pinout

#Stepper Y (2 on the same wire so they count as one cause they are managed together)

STEP1_PIN = 17
DIR1_PIN = 27
ENABLE1_PIN = 24

#Stepper 2 X (for the X axis)


STEP2_PIN = 22
DIR2_PIN = 23
ENABLE2_PIN = 25




#Calculations

#Belt movement

BELT_DISTANCE_PER_REVOLUTION = BELT_TOOTH_SPACING * GEAR_TEETH

# Motor Steps

STEPS_PER_REVOLUTION = MOTOR_STEPS * MICROSTEPS

# Steps/mm

STEPS_PER_MM = STEPS_PER_REVOLUTION / BELT_DISTANCE_PER_REVOLUTION


# Make completed Notification
print("Calculations completed")
print(f"Steps per mm: {STEPS_PER_MM}")

# Setup the GPIOS (bind them to raspi pins)


# GPIO Setup


# Y axis

step1 = DigitalOutputDevice(STEP1_PIN)
dir1 = DigitalOutputDevice(DIR1_PIN)
enable1 = DigitalOutputDevice(ENABLE1_PIN, active_high=False)

# X axis

step2 = DigitalOutputDevice(STEP2_PIN)
dir2 = DigitalOutputDevice(DIR2_PIN)
enable2 = DigitalOutputDevice(ENABLE2_PIN, active_high=False)




# Setup Movement functions 


def move_mm(axis, distance_mm, stop_condition=None):
    # Motor selector

    if axis == "X":
        step = step2 #set step
        direction = dir2 # set direction
        enable = enable2


    
    elif axis == "Y":
        step = step1 #setting step for motor y
        direction = dir1
        enable = enable1

    else:
        raise ValueError("Unknown axis" + axis)


# Movee Motor after Command 

# Calculate Steps

    steps = round(abs(distance_mm) * STEPS_PER_MM)

# Settign the direction

    if distance_mm >= 0:
        direction.on()
    else:
        direction.off()

    enable.on() #enable driver
    sleep(0.01)

    for i in range(steps):



        if stop_condition is not None and stop_condition():
            print("Movement stopped due to stop condition")#stop condition for endstops addet
            break



        position_mm = (i + 0.5) / STEPS_PER_MM #calculate where the motor is
        remaining_mm = (steps - i - 0.5) / STEPS_PER_MM # calculate how much is left

        acceleration_velocity = sqrt(2 * ACCELERATION_SPEED * position_mm) 
        braking_velocity = sqrt(2 * ACCELERATION_SPEED * remaining_mm)

        velocity = min(
            MOVEMENT_SPEED,
            acceleration_velocity,
            braking_velocity
        )


        step_interval = 1 / (velocity * STEPS_PER_MM) #calciuatete time between steps



        step.on() #drier on
        sleep(0.00001)
        step.off()

        sleep(max(0, step_interval - 0.00001))




#Cleanup the Pins so the program can use it if not closed correctly 
def cleanup():
    print("Cleaning up...")

    #Closing all rpi pins
    #Motor 1
    step1.close()
    dir1.close()
    enable1.close()
   #  Motor 2
    step2.close()
    dir2.close()
    enable2.close()
    #Print sucess
    print("GPIO Cleanup Complete")