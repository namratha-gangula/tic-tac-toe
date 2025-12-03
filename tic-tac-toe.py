class TicTacToe:
    def __init__(self):
        self.current_player = 'X'
        self.board = [
                 ['', '',''],
                 ['', '',''],
                 ['', '','']
                ]
        #user should not enter the same row, col values again
    
    def check_if_game_over(self):
        winner = self.check_winner()
        if winner:
            print(f"Player {winner} wins!")
        elif winner is None:
            pass
    def update_user_input(self):
        if self.current_player == 'X':
            self.current_player = 'O'
        else:
            self.current_player = 'X'

    def user_input(self):# --> 3
        print(f'player {self.current_player}, Enter your move (row and column): ')
        move = input().split(' ')
        row, col = int(move[0]), int(move[1])
        self.update_board(row, col, self.current_player)
        print(f'updated board: {self.board}')
        self.update_user_input()
    def update_board(self, row, col, player):
        self.board[row][col] = player

    def display_board(self): #--> 2
        print(self.board)
    def check_winner(self):
        for i in range(3):
            #horizontal match
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != '':
                return self.board[i][0]
            #vertical match
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != '':
                return self.board[0][i]
            #diagonal match
            if self.board[0][0] == self.board[1][1] == self.board[2][2] and self.board[0][0] != '': 
                return self.board[0][0]
            if self.board[0][2] == self.board[1][1] == self.board[2][0] and self.board[0][2] != '':
                return self.board[0][2]
        return None
    
    def main(self):
        for turn in range(9):
            self.display_board()
            self.user_input()
            if self.check_winner():
                break
        self.check_if_game_over()
        print('The game is a draw!')
            

if __name__ == "__main__":
    game = TicTacToe()
    print("Welcome to Tic Tac Toe!")
    print("Player X goes first.")
    print(f'Initial board: {game.board}')
    game.main()