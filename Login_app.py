from tkinter import *

root=Tk()
root.title('Login App')
root.geometry('400x400')

frame=Frame(master=root,height=200,width=360,bg='#d0efff')


lbl1=Label(frame,text='Full Name',bg='#3895D3',fg='white',width=12)
lbl2=Label(frame,text='Enter Emali-id',bg='#3895D3',fg='white',width=12)
lbl3=Label(frame,text='Enter your password',bg='#3895D3',fg='white',width=12)


name_entry=Entry(frame)
Email_entry=Entry(frame)
Password_entry=Entry(frame,show='*')


def display():

    name=name_entry.get()
    greet='Hey '+name
    message='\nCongratulation on your new account!'
    textbox.insert(END,greet)
    textbox.insert(END,message)

textbox=Text(bg='#BEBEBE', fg='Black')

btn=Button(text='Create account!',command=display,bg='red')

frame.place(x=20,y=0)
lbl1.place(x=20,y=20)
name_entry.place(x=150,y=20)
lbl2.place(x=20,y=80)
Email_entry.place(x=150,y=80)
lbl3.place(x=20,y=140)
Password_entry.place(x=140,y=140)
btn.place(x=130,y=210)
textbox.place(y=250)

root.mainloop()
