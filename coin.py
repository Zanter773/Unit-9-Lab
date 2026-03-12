import random

class Coin:
    def __init__(self):
        self.__sideup = "heads"

    def toss(self):
        flip = random.randint(0,1)
        if flip == 0:
            __sideup = "heads"
        else:
             __sideup = "tails"
    
    def get_sideup(self):
        return self.__sideup



coin1 = Coin()
coin1.toss()
print(coin1.get_sideup())