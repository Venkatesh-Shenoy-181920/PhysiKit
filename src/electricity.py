import constants

class electrostatics:
    @staticmethod
    def force(epsilonr, q1, q2, dis):
        return (q1 * q2) / (constants.VACUUM_PERMITTIVITY * epsilonr * 4 * constants.PI * (dis ** 2))

    @staticmethod
    def field(epsilonr, q, dis):
            return q / (constants.VACUUM_PERMITTIVITY * epsilonr * 4 * constants.PI * (dis ** 2))

    @staticmethod
    def potential(epsilonr, q, dis):
         return q / (constants.VACUUM_PERMITTIVITY * epsilonr * 4 * constants.PI * dis)

    