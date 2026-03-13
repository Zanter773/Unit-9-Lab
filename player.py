"""
Nathan Brooks
3/13/2026
The code that is used to make the players work in the lab.
It uses coin.py to make the coins to allow the game to be played.
"""


from coin import Coin

class Player:
    """Initializes the player class."""
    def __init__ (self, name):
        self.__name = name
        self.__wallet = 20
        self.__coin = Coin()

    """Actually tosses the coin and returns it."""
    def toss_coin(self):
        return self.__coin.toss()
    
    """Returns what side the coin was on"""
    def get_coin_side(self):
        return(self.__coin.get_sideup())
    
    """Adds a value to the wallet"""
    def win_coin(self):
        self.__wallet += 1
    
    """Loses a value to the wallet"""
    def lose_coin(self):
        self.__wallet -= 1

    """Returns how much is in the wallet"""
    def get_wallet(self):
        return self.__wallet
    
    """Returns the name of the player chosen."""
    def get_name(self):
        return self.__name
