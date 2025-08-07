import numpy as np
import matplotlib.pyplot as plt
import matplotlib.figure, matplotlib.axes
from matplotlib.animation import FuncAnimation
import matplotlib.patches as patches


class DoublePendulum:
    def __init__(self, theta1 : float, theta2 : float, l1 : float = 1, l2 : float = 1, m1 : float = 1, m2 : float = 1,
                 dt = 0.01):
        

        self.theta1 = theta1  # angle of the first pendulum
        self.theta2 = theta2      # angle of the second pendulum
        self.l1 = l1        # length of the first pendulum
        self.l2 = l2        # length of the second pendulum
        self.m1 = m1        # mass of the first pendulum
        self.m2 = m2        # mass of the second pendulum

        self.dt = dt        # time step for simulation
        self.g = 9.81      # acceleration due to gravity

        self.p1 = 0.0       #momentum of the first pendulum
        self.p2 = 0.0       # momentum of the second pendulum

        self.path = [self.get_position()]  # to store the path of the pendulum

    
    def get_position(self) -> tuple:
        x1 = self.l1 * np.sin(self.theta1)
        y1 = -self.l1 * np.cos(self.theta1)
        x2 = x1 + self.l2 * np.sin(self.theta2)
        y2 = y1 - self.l2 * np.cos(self.theta2)
        return (0,0), (x1, y1), (x2, y2)

    def step(self):
        theta1 = self.theta1
        theta2 = self.theta2
        p1 = self.p1
        p2 = self.p2

        d_theta1 = ((self.l2 * p1 - self.l1 * p2 * np.cos(theta1 - theta2)) / 
                                    (self.l1**2*self.l2*(self.m1 + self.m2 * np.sin(theta1-theta2)**2)))
        self.theta1 += (self.dt * d_theta1)

        d_theta2 = ((self.l1 * (self.m1 + self.m2) * p2 - self.l2 * self.m2 * p1 * np.cos(theta1 - theta2)) /
                                    (self.l1 * self.l2 **2 *self.m2 * (self.m1 + self.m2 * np.sin(theta1-theta2)**2)) )
        self.theta2 += (self.dt * d_theta2)
        

        A = p1*p2*np.sin(theta1 - theta2) / (self.l1 * self.l2 * (self.m1 + self.m2 * np.sin(theta1 - theta2)**2))
        B = ((self.l2**2 * self.m2 * p1**2 + self.l1**2 * (self.m1 + self.m2) * p2**2 - self.l1 * self.l2 * self.m2 * p2 * p1 * np.cos(theta1-theta2)) / 
            (2 * self.l1**2 * self.l2**2 *(self.m1 + self.m2 * np.sin(theta1-theta2)**2)**2) * np.sin(2*(theta1-theta2)))
        
        d_p1 = -(self.m1 + self.m2) * self.g * self.l1 * np.sin(theta1) - A + B

        self.p1 += (self.dt * d_p1)
        d_p2 = -self.m2 * self.g * self.l2 * np.sin(theta2) + A - B
        self.p2 += (self.dt * d_p2)

        position = self.get_position()
        self.path.append(position)
        return position
    

# class Animator:
#     def __init__(self, pendulum: DoublePendulum):
#         self.pendulum = pendulum
#         self.fig, self.axis = plt.subplots()
#         self.axis.set_xlim(-2, 2)
#         self.axis.set_ylim(-2, 2)
#         self.axis.set_aspect('equal')
#         self.plot, = self.axis.plot([], [])




def run(theta1=np.pi, theta2= np.pi+0.001, dt=0.001, l1= 1, l2 = 1, m1 = 1, m2=1):
    pendulum = DoublePendulum(theta1, theta2,  dt=dt, l1=l1, m1 = m1, l2 = l2, m2 = m2)

    fig , axis = plt.subplots()

    axis.set_xlim(-2, 2)
    axis.set_ylim(-2, 2)
    axis.set_aspect('equal')
    axis.axis("off")

    fig.text(0.02, 0.98 , f"theta1 = {(pendulum.theta1 * 180 / np.pi):.5f} \ntheta2 = {(pendulum.theta2 * 180 / np.pi):.5f} \nl1 = {pendulum.l1} \nl2 = {pendulum.l2} \nm1 = {pendulum.m1} \nm2 = {pendulum.m2}", ha='left', va='top')

    big_circle = patches.Circle((0, 0), radius=pendulum.l1+pendulum.l2, color='silver', zorder=0) 
    
    axis.add_patch(big_circle)

    pos0, pos1, pos2 = pendulum.get_position()

    def restructure_pos(pos):
        return tuple(zip(*pos))

    # plot1, = axis.plot(*pos1, color = "blue", marker = "o")

    # def update1(frame):
    #     plot1.set_data(pendulum.step()[1])
    #     return plot1
    
    # animation = FuncAnimation(fig, update1, frames=100, interval=100, blit=False)

   

    plot = axis.plot([0,0,0], [0,0,0], color = "grey", marker = "o", linestyle = "-", markerfacecolor = "black", markeredgecolor = "black")[0]
    trace2 = axis.plot([], [], color = "red", linestyle = "-",lw = 0.5 )[0]
    interval = 20
    dt = pendulum.dt 
    STEPS_PER_FRAME = int(interval / 1000 / dt)

    def update(frame):
        for _ in range(STEPS_PER_FRAME):
            pos = pendulum.step()   
            path = pendulum.path[-10000:]
        plot.set_data(restructure_pos(pos))
        ball2_path = [a[2] for a in path]
        trace2.set_data(restructure_pos(ball2_path))
        return plot
    
    animation = FuncAnimation(fig, update, frames=10000, interval=interval, blit=False)

    plt.show()


    # plot, = axis.im

    # animation = FuncAnimation(fig, lambda _: plot.set_data(*zip(*pendulum.step()[0])), frames= 100, interval = 100)

    # plt.show()





