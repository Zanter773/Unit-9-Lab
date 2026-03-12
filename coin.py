import random

class Coin:
    def __init__(self):
        self.__sideup = "heads"

    def toss(self):
        flip = random.randint(0,1)
        if flip != 0:
            self.__sideup = "heads"
        else:
            self.__sideup = "tails"
    
    def get_sideup(self):
        return self.__sideup
