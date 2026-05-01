import math

G = 6.67430e-11 #gravitational constant

class Planet:
    def __init__(self, name:str, mass:float, x:float, y:float, z:float, vx:float, vy:float, vz:float): #this is for initialising the objects required attributes
        self.name = name
        self.mass = mass
        self.x = x
        self.y = y
        self.z = z
        self.vx = vx
        self.vy = vy
        self.vz = vz


    def __str__(self):
        return f"name: {self.name} mass: {self.mass} kg\n x coordinate: {self.x}\n y coordinate: {self.y}\n z coordinate: {self.z}\n x velocity: {self.vx}m/s\n y velocity: {self.vy}m/s\n z velocity: {self.vz}m/s\n"


    def distance_finder(self, other): #this is for the distance between two planets or bodies
        dx = other.x - self.x
        dy = other.y - self.y
        dz = other.z - self.z

        r = math.sqrt(dx **2 + dy**2 + dz**2)

        return r


    def find_gravitational_force_magnitude(self, other): #this is for the size of the force

        r = self.distance_finder(other)

        F = G * self.mass * other.mass / r**2

        return F


    def find_gravitational_force_vector(self, other): #this is for the direction of the force
        dx = other.x - self.x
        dy = other.y - self.y
        dz = other.z - self.z

        F = self.find_gravitational_force_magnitude(other)
        r = self.distance_finder(other)

        Fx = F * dx / r
        Fy = F * dy / r
        Fz = F * dz / r

        return Fx, Fy, Fz


    def find_acceleration_vector(self, other): #this is for finding the acceleration of a planet caused by another planets gravity
        dx = other.x - self.x
        dy = other.y - self.y
        dz = other.z - self.z

        F = self.find_gravitational_force_magnitude(other)
        r = self.distance_finder(other)

        Fx = F * dx / r
        Fy = F * dy / r
        Fz = F * dz / r

        ax = Fx / self.mass
        ay = Fy / self.mass
        az = Fz / self.mass

        return ax, ay, az


    def update_velocity(self, ax, ay, az, dt): #this updates the velocity of each vector based on its corresponding acceleration vector where dt is the time step
        self.vx += ax * dt
        self.vy += ay * dt
        self.vz += az * dt


    def update_position(self, dt): #this updates  the planets position based on the vectors current position and the displacement (displacement = velocity * dt)
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.z += self.vz * dt


    def find_total_acceleration(self,other_planets:list): #this calculates the total acceleration of a planet caused by the gravity of every other planet in the system
        total_ax = 0
        total_ay = 0
        total_az = 0

        for planet in other_planets:
            if planet is not self:
                ax, ay, az = self.find_acceleration_vector(planet)
                total_ax += ax
                total_ay += ay
                total_az += az

        return total_ax, total_ay, total_az


def main():
    sun = Planet("Sun", 1.989e30, 0, 0, 0, 0, 0, 0)
    mercury = Planet("Mercury", 3.3011e23, 5.79e10, 0, 0, 0, 47360, 0)
    venus = Planet("Venus", 4.8675e24, 1.082e11, 0, 0, 0, 35020, 0)
    earth = Planet("Earth", 5.972e24, 1.496e11, 0, 0, 0, 29780, 0)
    mars = Planet("Mars", 6.4171e23, 2.279e11, 0, 0, 0, 24077, 0)
    jupiter = Planet("Jupiter", 1.8982e27, 7.785e11, 0, 0, 0, 13070, 0)
    saturn = Planet("Saturn", 5.6834e26, 1.433e12, 0, 0, 0, 9690, 0)
    uranus = Planet("Uranus", 8.6810e25, 2.877e12,0, 0, 0, 6810, 0)
    neptune = Planet("Neptune", 1.02413e26, 4.503e12, 0, 0, 0, 5430, 0)

    solar_system = [sun, mercury, venus, earth, mars, jupiter, saturn, uranus, neptune]

    return solar_system


def run_simulation(planets:list, total_time, dt):
    time_elapsed = 0
    step = 0

    while time_elapsed < total_time:

        for planet in planets:
            ax, ay, az = planet.find_total_acceleration(planets)
            planet.update_velocity(ax, ay, az, dt)

        for planet in planets:
            planet.update_position(dt)

        if step % 1000 == 0:
            print(f"Time: {time_elapsed:.2f}s")
            for planet in planets:
                print(f"{planet.name}: ({planet.x:.2e}, {planet.y:.2e}, {planet.z:.2e})")
                print("-" * 50)
        time_elapsed += dt
        step += 1

if __name__ == "__main__":
    planets = main()
    run_simulation(planets,total_time=60*60*24*365, dt=60) #this is to simulate 1 year in 60 second steps

