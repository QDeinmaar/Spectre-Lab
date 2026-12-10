from dataclasses import dataclass

@dataclass

class LWEParameters:
    n: int
    m: int
    q: int
    sigma: float

    def __post_init__(self)-> None:

        if any(type(x) is not int for x in (self.n, self.m, self.q)):
            raise ValueError("n, m and q must be integers !")

        if isinstance(self.sigma, bool) or not isinstance(self.sigma, (int, float)):
            raise TypeError("Sigma must be a numeric !")
                
        if not(self.n > 0 and self.m > 0 and self.q > 0):
            raise ValueError("n , m and q must be postive")

        if self.sigma <= 0:
            raise ValueError("Sigma must be positive")

params = LWEParameters(256, 512, 4093, 1.2)
print(params)


"""It Needs more cheking, I will add them later this is a first Version just for Testing"""
