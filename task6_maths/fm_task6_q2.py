#question2
import numpy as np
from scipy.optimize import minimize
position=np.array([0.1,3.1])
print("Position of car is", position)
previous=np.array([0.9,3.0])
next=np.array([1.0,4.1])
current_vel=5.5
des_vel=10.0
ini_heading=np.pi/2
a=1.3
yaw_rate=0.23
dt=0.02
N=3
dx=next[0]-previous[0]
dy=next[1]-previous[1]
des_heading=np.arctan2(dx,dy)
print("Desired heading is", des_heading)
w_heading=0.7
w_cross_track=1
w_velocity=0.1

def calculate_cost(controls):
    a=controls[0]
    yaw_rate=controls[1]
    predicted_pos=position.copy()
    predicted_vel=current_vel
    predicted_heading=ini_heading
    cost=0
    x1=previous[0]
    y1=previous[1]
    x2=next[0]
    y2=next[1]
    for i in range(N):
        predicted_vel=predicted_vel+a*dt
        predicted_heading=predicted_heading+yaw_rate*dt
        predicted_pos[0]+=predicted_vel*np.sin(predicted_heading)*dt
        predicted_pos[1]+=predicted_vel*np.cos(predicted_heading)*dt

        heading_error=np.arctan2(np.sin(des_heading-predicted_heading), np.cos(des_heading-predicted_heading))

        x=predicted_pos[0]
        y=predicted_pos[1]
        cross_track_error=abs((x2-x1)*(y-y1)-(y2-y1)*(x-x1))/np.sqrt((x2 - x1)**2+(y2 - y1)**2)

        vel_error=des_vel-predicted_vel
        cost += (w_heading * heading_error**2 +
         w_cross_track * cross_track_error**2 +
         w_velocity * vel_error**2)
    return cost
initial_guess = [1.3, 0.23]
initial_cost=calculate_cost(initial_guess)
print("Initial cost is", initial_cost)

bounds=[(0,20), (-2,2)]
result=minimize(calculate_cost, initial_guess, bounds=bounds)
print("Optimal acceleration is", result.x[0])
print("Optimal yaw rate is", result.x[1])
print("Minimum cost is", result.fun)