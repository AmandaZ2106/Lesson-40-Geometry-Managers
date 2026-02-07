from tkinter import *
from datetime import date, datetime

root = Tk()
root.title("Age")
root.geometry("400x300")

frame = Frame(master=root, height=200, width=360, bg="#d0efff")
frame.place(x=20, y=0)

lbl1 = Label(frame, text="Name", bg="#3895D3", fg="white", width=12)
lbl1.place(x=20, y=20)

lbl2 = Label(frame, text="DOB", bg="#3895D3", fg="white", width=12)
lbl2.place(x=20, y=80)

name_entry = Entry(frame)
name_entry.place(x=150, y=20)

DOB_entry = Entry(frame)
DOB_entry.place(x=150, y=80)

textbox = Text(bg="#BEBEBE", fg="black", width=40, height=3)
textbox.place(x=20, y=250)

def display():
    textbox.delete("1.0", END)

    name = name_entry.get()
    dob_text = DOB_entry.get()

    try:
        DOB = datetime.strptime(dob_text, "%Y-%m-%d").date()
        today = date.today()

        age = today.year - DOB.year - ((today.month, today.day) < (DOB.month, DOB.day))

        greet = "Hey " + name + "\n"
        message = "Your age is: " + str(age) + "!"

        textbox.insert(END, greet)
        textbox.insert(END, message)

    except ValueError:
        textbox.insert(END, "Enter DOB as YYYY-MM-DD")

btn = Button(text="Find out!", command=display, bg="red")
btn.place(x=130, y=210)

root.mainloop()



