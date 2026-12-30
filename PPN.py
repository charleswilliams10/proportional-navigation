import vpython as vp

vp.scene.forward = vp.vector(-0.5,-0.5,-1)

target = vp.sphere(pos=vp.vector(-200,200,0), radius=2, color=vp.color.blue, make_trail=True)
pursuer = vp.sphere(pos=vp.vector(0,1,0), radius=1, color=vp.color.red, make_trail=True)
platform = vp.box(pos=vp.vector(0,0,0), size=vp.vector(400,0.5,400), color=vp.color.green)

target_vel = vp.vector(80,-20,160)  #Target will fly in a straight line
pursuer_vel = vp.vector(0,220,0)    #Pursuer will launch upwards

constant = 5    # N proportionality constant (~3-5)
dt = 0.01       # Time step

relative_target_pos = target.pos - pursuer.pos      #Line of sight
dist = vp.mag(relative_target_pos)                  #Distance between target and pursuer

#Running the simulation
# a = N*cross(V_r, Omega)
# Omega = cross(R, V_r)/dot(R,R)
#dot(R,R) = |R|^2

while vp.mag(relative_target_pos) > 2 and pursuer.pos.y > 0.25:
    vp.rate(50)
    target.pos = target.pos + (target_vel*dt)
    pursuer.pos = pursuer.pos + (pursuer_vel*dt)

    relative_target_pos = target.pos - pursuer.pos
    dist = vp.mag(relative_target_pos)

    relative_target_vel = target_vel - pursuer_vel

    LOS_rotate_vec = (vp.cross(relative_target_pos, relative_target_vel))/dist**2

    lateral_acc = constant*(vp.cross(LOS_rotate_vec, pursuer_vel))

    pursuer_vel = pursuer_vel + lateral_acc*dt

#Explosion animation to show impact was successful

explosion = vp.sphere(pos=pursuer.pos, radius=5, color=vp.color.yellow)
while True:
    vp.sleep(0.1)
    explosion.visible = False
    vp.sleep(0.1)
    explosion.visible = True