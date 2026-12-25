import constants, math
#===============================================================
#KINEMATICS
#===============================================================
class kinematics:
    @staticmethod
    def velocity(displacement, time):
        return displacement / time
    
    @staticmethod
    def speed(distance, time):
        return distance / time
    
    @staticmethod
    def acceleration(velocity, time):
        return velocity / time
    
    @staticmethod
    def force(mass, acceleration):
        return mass * acceleration
    
    @staticmethod
    def momentum(mass, velocity):
        return mass * velocity
    
    @staticmethod
    def kin_potential(mass, velocity):
        return (mass * velocity ** 2) / 2
#===============================================================
#PROJECTILE MOTION
#===============================================================
class projectile_motion:
    @staticmethod
    def time_of_flight(u, theta):
        return 2 * u * math.sin(theta) / constants.STANDARD_GRAVITY

    @staticmethod
    def h_range(u, theta):
        return u * u * math.sin(2 * theta) / constants.STANDARD_GRAVITY

    @staticmethod
    def max_height(u, theta):
        return u * u * math.sin(theta) * math.sin(theta) / (2 * constants.STANDARD_GRAVITY)

    @staticmethod
    def max_height_time(u, theta):
        return u * math.sin(theta) / constants.STANDARD_GRAVITY

#===============================================================
#GRAVITATION
#===============================================================
class gravitation:
    @staticmethod
    def grav_force(m1, m2, dis):
        return constants.GRAVITATIONAL_CONSTANT * m1 * m2 / dis ** 2

    @staticmethod
    def weight(mass):
        return mass * constants.STANDARD_GRAVITY

    @staticmethod    
    def grav_potential(mass, dis):
        return -(constants.GRAVITATIONAL_CONSTANT * mass / dis)

    @staticmethod
    def grav_potentialenergy(m1, m2, dis):
        return -(constants.GRAVITATIONAL_CONSTANT * m1 * m2 / dis)