import time as t
import tkinter as tk
import sys

def close_program():
    sys.exit()

def drink_water():
    window = tk.Tk()
    window.title("Drink Water Now")
    window.geometry("500x500")
    window.protocol("WM_DELETE_WINDOW", close_program)
    button = tk.Button()
    button.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
    button.config(text="I drank water", command=window.destroy)
    window.mainloop()

def main():
    while(True):
        drink_water()
        t.sleep(5400)

if __name__ == "__main__":
    main()