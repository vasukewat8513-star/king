import tkinter as tk
from tkinter import messagebox
window = tk.Tk()
window.geometry("1500x700")
window.config(background="#e7d5ac")
label1=tk.Label(text="WELCOME TO JIT APP",font=('HALLOWEEN',25),bg="#D8DE8D") 
label1.place(x=490,y=110)
entry1=tk.Entry(window,font=('HALLOWEEN',25),bg="#a280c5",fg='red')
entry1.place(x=500,y=200)
entry2=tk.Entry(window,font=('HALLOWEEN',25),bg="#ca92ab",fg='red')
entry2.place(x=500,y=280)
def display():
#     print(var.get())
# var=tk.StringVar()
# radio1=tk.Radiobutton(window,text='male',variable=var,value="hello",font=('BOLD',25),bg="#DBABDE")
# radio1.place(x=490,y=350)
# # radio1.pack(side='top')
# radio2=tk.Radiobutton(window,text='female',variable=var,value="bye",font=('BOLD',25),bg="#EDB9F0")
# radio2.place(x=680,y=350)
# # radio2.pack(side='top')
# def action1():
    n1=int(entry1.get())
    n2=int(entry2.get())
    reslut=n1+n2
    label3=tk.Label(text=f'your result is :{result}',font=('HALLOWEEN',25),bg="#59CBC4",command=action1)

    # messagebox.showinfo("sucess","button clicked")
    print("button cliked")
label2=tk.Label(text="welcome to jit complian box",font=('HALLOWEEN',25),bg='#67bed9') 
label2.grid(row=2,coloum=2)
button=tk.Button(text=int(),font=('HALLOWEEN',25),bg="#a280c5",command=action1)

button.place(x=600,y=350)
button1=tk.Button(text='submit',font=('HALLOWEEN',25),bg="#59CBC4",command=action1)
def action1():
    print(option1.get())
    print(option2.get())
option1=tk.BooleanVar()
option2=tk.BooleanVar()
check1=tk.Checkbutton(window,text="cse",variable=option1,font=('BOLD',25),bg="#DBABDE")
check1.pack()
check2=tk.Checkbutton(window,text="ai",variable=option2,font=('BOLD',25),bg="#DBABDE")
check2.pack()

# def action1():
#     n1=int(entry1.get())
#     n2=int(entry2.get())
#     reslut=n1+n2
#     label3=tk.Label(text=f'your result is :{result}',font=('HALLOWEEN',25),bg="#59CBC4",command=action1)

#     # messagebox.showinfo("sucess","button clicked")
    # print("button cliked")
# label2=tk.Label(text="welcome to jit complian box",font=('HALLOWEEN',25),bg='#67bed9') 
# label2.grid(row=2,coloum=2)
# button=tk.Button(text=int(),font=('HALLOWEEN',25),bg="#a280c5",command=action1)

# button.place(x=600,y=350)
# button1=tk.Button(text='submit',font=('HALLOWEEN',25),bg="#59CBC4",command=action1)

button1.place(x=600,y=450)
window.mainloop()

#er diagram
