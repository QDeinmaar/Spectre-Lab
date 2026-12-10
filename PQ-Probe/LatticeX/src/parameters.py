from dataclasses import dataclass

@dataclass

class LWEParameters:
    n: int
    m: int
    q: int

    def __post_init__(self)-> None:

        if any(type(x) is not int for x in (self.n, self.m, self.q)):
            raise ValueError("n, m and q must be integers !")
                
        if not(self.n > 0 and self.m > 0 and self.q > 0):
            raise ValueError("n , m and q must be postive")

params = LWEParameters(256, 512, 4093)
print(params)


"""It Needs more cheking, I will add them later this is a first Version just for Testing"""
