import tkinter as tk
from tkinter import messagebox


root=tk.Tk()
root.title("Calculator")
root.geometry("650x450")
root.configure(bg="white")
root.resizable(False,False)

#-------Functions-----------------
def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = eval(str(entry.get()))
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except Exception as e:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    elif text == "AC":
        entry.delete(0, tk.END)
    elif text == "⌫":
        current_text = entry.get()
        entry.delete(0, tk.END)
        entry.insert(0, current_text[:-1])
    else:
        entry.insert(tk.END, text)

#-------Frame-----------------
main_frame=tk.Frame(root,bg="grey",width=550,height=450,bd=2,relief="solid").pack(pady=40)

#-------Entry-----------------
entry = tk.Entry(main_frame, font=("Arial",25),bg="dodger blue4",fg="black",width=26)
entry.place(x=90,y=60)

#-------Buttons-----------------
button_frame = tk.Frame(main_frame)
button_frame.place(x=90,y=110)


buttons = [
    ["AC",".","⌫","/"],
    ["7","8","9","*"],
    ["4","5","6","-"],
    ["1","2","3","+"],
    ["=","0","(",")"]
]

for row in buttons:
    row_frame = tk.Frame(button_frame,bg="grey")
    row_frame.pack()
    for btn_text in row:
        btn = tk.Button(row_frame,bg="black",fg="white",activebackground="black",activeforeground="white",text=btn_text, font="Arial 18", width=7, height=1)
        btn.pack(side=tk.LEFT, padx=5, pady=5)
        btn.bind("<Button-1>",click)


root.mainloop()