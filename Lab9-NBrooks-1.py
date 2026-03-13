"""
Nathan Brooks
3/13/2026
The main code that actually allows the game to be played.
It uses player.py to make the players to allow the game to be played.
"""

from player import Player

def main():
    
    player1 = Player("Player 1")
    player2 = Player("Player 2")
    

    while True:
        answer = input("Do you wish to toss the coins? (y/n) ")
        if answer != 'y':
            break
        else:
            print("\nTossing...")
            player1.toss_coin()
            player2.toss_coin()
            print(f'{player1.get_name()} tossed {player1.get_coin_side()}.')
            print(f'{player2.get_name()} tossed {player2.get_coin_side()}.')
            
            player1Value = player1.get_coin_side()
            player2Value = player2.get_coin_side()

            if player1Value == player2Value:
                print("That's a match! Player 1 Wins!")
                player1.win_coin()
                player2.lose_coin()
                
            else:
                print("That's not a match! Player 2 Wins!")
                player2.win_coin()
                player1.lose_coin()
        print(f'\n{player1.get_name()} has {player1.get_wallet()} coins.')
        print(f'{player2.get_name()} has {player2.get_wallet()} coins.')


    player1_Final = player1.get_wallet()
    player2_Final = player2.get_wallet()
    if player1_Final > player2_Final:
        print(f"\n{player1.get_name()} wins!")
    elif player1_Final < player2_Final:
        print(f"\n{player2.get_name()} wins!")
    else:
        print("\nIt's a draw!")

    print("Final Scores\n---------------------")
    print(f'{player1.get_name()}: {player1.get_wallet()}')
    print(f'{player2.get_name()}: {player2.get_wallet()}')


            
if __name__ == '__main__':
    main()