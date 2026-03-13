"""
Nathan Brooks
3/13/2026
The code that actually allows the coins to exist.
"""


import random

class Coin:
    """Initializes coin class. Has a default case of heads"""
    def __init__(self):
        self.__sideup = "heads"

    """Tosses the coin, determining if it is heads or tails with a random number"""
    def toss(self):
        flip = random.randint(0,1)
        if flip != 0:
            self.__sideup = "heads"
        else:
            self.__sideup = "tails"
    
    """Returns the side the coin was on"""
    def get_sideup(self):
        return self.__sideup
