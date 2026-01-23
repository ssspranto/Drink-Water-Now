import time as t
import tkinter as tk
import sys
import winsound as ws
import threading as th

water_intake = 0
prompt = tk.Tk()
prompt_var = tk.StringVar()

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
    button.config(text="I just drank water", command=window.destroy)
    window.mainloop()

def submit():
    global water_intake
    water_intake = int(prompt_var.get())
    prompt.destroy()

def initial_run():
    prompt.title("Current Water Intake")
    prompt.geometry("300x100")
    
    water_label = tk.Label(prompt, text="Enter your current water intake (ml):", font=('calibre',10, 'bold'))
    water_entry = tk.Entry(prompt, textvariable = prompt_var, font=('calibre',10,'normal'))
    sub_btn = tk.Button(prompt, text="Submit", command=submit)
    water_label.pack()
    water_entry.pack()
    sub_btn.pack()
    prompt.mainloop()


def main():
    initial_run()
    while(True):
        nt = th.Thread(name="Play sound", target=alert_beep, daemon=True)
        nt.start()
        drink_water()
        global water_intake
        water_intake += 250
        t.sleep(5400)

if __name__ == "__main__":
    main()