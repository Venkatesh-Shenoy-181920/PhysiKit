class mirror:
    @staticmethod
    def concave_f(u, v):
        u = abs(u)
        v = abs(v)
        return ((u) * v / -(v + u))