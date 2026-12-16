x, v, dt = 0, 0 ,0.1
target = 10
u = 0
kp = 0.5
for i in range(600):
    error = target - x
    u = kp * error
    v = v + u * dt 
    x = x + v * dt
    print(f"{x},{v},{u},{error}")
#day1 lol pretty unmotivated wtf