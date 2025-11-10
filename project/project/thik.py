import tkinter as tk
window = tk.Tk()
window.geometry("1500x700")
window.config(background='red')
label1=tk.Label(text="welcome to my app",font=('HALLOWEEN',25),BG='red')
label1.pack(X=500,Y=150)
window.mainloop()