#testing the motor control on my old "Camjam Edukit 3" motors
#https://thepihut.com/products/camjam-edukit-3-robotics


# Import the Time library
import time  
# Import the GPIO Zero Library CamJam library
from gpiozero import CamJamKitRobot  

robot = CamJamKitRobot()

robot.forward()
time.sleep(1)

robot.backward()
time.sleep(1)

robot.left()
time.sleep(0.5)  

robot.right()
time.sleep(0.5)

robot.stop()
