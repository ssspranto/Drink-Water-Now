import time as t
import tkinter as tk
import sys
import winsound as ws
import threading as th

water_intake = 0
def alert_beep():
    ws.PlaySound("audio/alert.wav", flags=ws.SND_FILENAME)    

def close_program():
    sys.exit()

def drink_water():
    window = tk.Tk()
    window.title("Drink Water Now")
    window.geometry("500x500")
    lbl = tk.Label(window, text=f"You have drunk {water_intake} ml water.", font=("Arial", 15))
    lbl.pack()
    window.protocol("WM_DELETE_WINDOW", close_program)
    button = tk.Button()
    button.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
    button.config(text="I drank water", command=window.destroy)
    window.mainloop()

def main():
    while(True):
        nt = th.Thread(name="Play sound", target=alert_beep, daemon=True)
        nt.start()
        drink_water()
        global water_intake
        water_intake += 250
        t.sleep(5400)

if __name__ == "__main__":
    main()