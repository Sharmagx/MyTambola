#tambola game
import tkinter as tk
from tkinter import messagebox
import random

class TambolaGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Tambola Game")
        self.numbers = list(range(1, 101))
        self.selected_numbers = []
        self.create_widgets()

    def create_widgets(self):
        self.label = tk.Label(self.master, text="Tambola Game", font=("Arial", 24))
        self.label.pack()

        self.button = tk.Button(self.master, text="Draw Number", command=self.draw_number, font=("Arial", 16))
        self.button.pack()

        self.result_label = tk.Label(self.master, text="", font=("Arial", 16))
        self.result_label.pack()

      

    def draw_number(self):
        if len(self.selected_numbers) < 101:
            number = random.choice([n for n in self.numbers if n not in self.selected_numbers])
            self.selected_numbers.append(number)
            self.result_label.config(text=f"Number Drawn: {number}")
           #create a grid of entry boxes 10 x 10 with number in the center
            if not hasattr(self, 'entries'):
                self.entries = []
                self.entries_frame = tk.Frame(self.master)
                self.entries_frame.pack()
                for i in range(10):
                    for j in range(10):
                        entry = tk.Entry(self.entries_frame, width=5, font=("Arial", 16), justify='center')
                        entry.grid(row=i, column=j, padx=5, pady=5)
                        self.entries.append(entry)
            #fill the entry boxes with the drawn number in the designated box
            #insert the number in same row and column as the drawn number
            row = (number - 1) // 10
            col = (number - 1) % 10
            entry_index = row * 10 + col
            if self.entries[entry_index].get() == "":
                self.entries[entry_index].insert(0, str(number))
            else:
                messagebox.showinfo("Already Filled", f"Number {number} is already filled in the box!")
            
            


           
           
        else:
            messagebox.showinfo("Game Over", "All numbers have been drawn!")    


root = tk.Tk()
game = TambolaGame(root)
root.mainloop()                                                                