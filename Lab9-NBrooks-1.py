from player import Player
import coin

def main():
    
    player1 = Player("Player 1")
    player2 = Player("Player 2")
    

    while True:
        answer = input("Do you wish to toss the coins? (y/n) ")
        if answer != 'y':
            break
        else:
            print("Tossing...")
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
                print(player1.get_wallet())
                print(player2.get_wallet())
            else:
                print("That's not a match! Player 2 Wins!")
                player2.win_coin()
                player1.lose_coin()
                print(player1.get_wallet())
                print(player2.get_wallet())

        player1_Final = player1.get_wallet()
        player2_Final = player2.get_wallet()
        if player1_Final > player2_Final:
            print(f"{player1.get_name()} wins!")
        elif player1_Final == player2_Final:
            print(f"{player2.get_name()} wins!")
        else:
            print("It's a draw!")


            
if __name__ == '__main__':
    main()