#question 1
import math
x=10
y=5
theta=30
v=5
a=1
t=0.2
yaw_rate=10
distance=v*t+0.5*a*t*t

new_x=x+distance*math.cos(math.radians(theta))
new_y=y+distance*math.sin(math.radians(theta))
new_theta=theta+yaw_rate*t

print("Initial car pose", (x, y, theta))
print("New car pose", (round(new_x, 4), round(new_y, 4), new_theta))

cones = {
    "B1":(12, 7),
    "B2":(8, 6),
    "Y1":(13, 4),
    "Y2":(9, 3)
}

def transform_cones(car_x, car_y, car_theta):
    angle=math.radians(car_theta)

    for name, coordinates in cones.items():
        cone_x=coordinates[0]
        cone_y=coordinates[1]

        dx=cone_x-car_x
        dy=cone_y-car_y

        local_x=math.cos(angle)*dx+math.sin(angle)*dy
        local_y=-math.sin(angle)*dx+math.cos(angle)*dy

        print(name , (round(local_x, 4), round(local_y, 4)))

print("Cone coordinates relative to initial position")
transform_cones(x, y, theta)

print("Cone coordinates relative to new position")
transform_cones(new_x, new_y, new_theta)
