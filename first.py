from tkinter  import *
from tkinter  import messagebox

from PIL import Image,ImageTk

window=Tk()

window.title("Denomination Calculator")

window.geometry("650x300")
upload=Image.open('art.jpg')
image=ImageTk.PhotoImage(upload)
Photo=ImageTk.PhotoImage(img)

Label(window,text("hey user Welcome to my denomination calculator").)
.place(relx=0.5,y=340,anchor=CENTER)
def msg():
    msgBox=messagebox.show info("Alert","do you want to calculate the denomination count")
    if msgbox =='ok':
        topwin()


def topwin():

    top=Toplevel()
        top.title("Denomination Calculator")
         top.configure(bg='light grey')
        top.geometry('600x300') 
    
    label=Label(top,text=("enter total amount",bg='light grey')
 entry=Entry(TOP)
 LBL=label(top,text="500",bg='light grey)
    l1=Label(top,text="2000",bg='light grey')
    l2=Label(top,text="500",bg='light grey)   
    l3=Label(top,text="100",bg='light grey)
             t1=Entry(top)
             t2=Entry(top)
             t3=Entry(top)
 def calculator():
        try:
        global amount
        amount=int(entry.get())
        note2000=amount//2000
        amount%=2000
        note50=amount// 500
    
        amount%= 500
        note100=amount//100

        t2.delete(0,END)
        t1.delete(0,END)
        t3.delete(0,END)


        t1.insert(END,str(note2000))
        t2.insert(END,str(note500))
        t3.insert(END,str(note100))
         except valueError:
           messagebox.showerror("Error","please enter a valid no")
 btn = Button(top, text='Calculate', command=calculator, bg='brown', fg='white')

    # Centering Widgets in the Top Window
    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)
    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)

    top.mainloop()

root.mainloop()
