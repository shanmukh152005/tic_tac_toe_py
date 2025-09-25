
# Simple Tic-Tac-Toe (Tkinter)
# Two-player local game (X and O). Ready to run in PyCharm or any Python 3 environment with tkinter.
# Save this file as main.py and run.

import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, master):
        self.master = master
        master.title("Tic-Tac-Toe")
        self.current_player = "X"
        self.board = [None] * 9
        self.buttons = []
        self.build_ui()

    def build_ui(self):
        frame = tk.Frame(self.master, padx=10, pady=10)
        frame.pack()
        for i in range(9):
            b = tk.Button(frame, text=" ", font=("Helvetica", 24), width=5, height=2,
                          command=lambda i=i: self.on_click(i))
            b.grid(row=i//3, column=i%3, padx=5, pady=5)
            self.buttons.append(b)

        control = tk.Frame(self.master, pady=10)
        control.pack()
        self.status_label = tk.Label(control, text=f"Turn: {self.current_player}", font=("Helvetica", 14))
        self.status_label.pack(side=tk.LEFT, padx=8)
        restart_btn = tk.Button(control, text="Restart", command=self.restart)
        restart_btn.pack(side=tk.LEFT, padx=8)
        quit_btn = tk.Button(control, text="Quit", command=self.master.quit)
        quit_btn.pack(side=tk.LEFT, padx=8)

    def on_click(self, idx):
        if self.board[idx] is not None:
            return
        self.board[idx] = self.current_player
        self.buttons[idx].config(text=self.current_player, state=tk.DISABLED)
        winner = self.check_winner()
        if winner:
            self.end_game(winner)
            return
        if all(cell is not None for cell in self.board):
            self.end_game(None)  # Draw
            return
        self.current_player = "O" if self.current_player == "X" else "X"
        self.status_label.config(text=f"Turn: {self.current_player}")

    def check_winner(self):
        b = self.board
        lines = [
            (0,1,2), (3,4,5), (6,7,8),  # rows
            (0,3,6), (1,4,7), (2,5,8),  # cols
            (0,4,8), (2,4,6)            # diagonals
        ]
        for (i,j,k) in lines:
            if b[i] and b[i] == b[j] == b[k]:
                return b[i]
        return None

    def end_game(self, winner):
        if winner:
            messagebox.showinfo("Game Over", f"Player {winner} wins!")
        else:
            messagebox.showinfo("Game Over", "It's a draw!")
        # Disable all buttons after game ends
        for btn in self.buttons:
            btn.config(state=tk.DISABLED)
        self.status_label.config(text="Game finished")

    def restart(self):
        self.current_player = "X"
        self.board = [None] * 9
        for btn in self.buttons:
            btn.config(text=" ", state=tk.NORMAL)
        self.status_label.config(text=f"Turn: {self.current_player}")

if __name__ == '__main__':
    root = tk.Tk()
    app = TicTacToe(root)
    root.mainloop()
