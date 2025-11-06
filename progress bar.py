from tkinter import *
from random import randint
from tkinter.ttk import *
import time

root=Tk()
root.geometry('300x100')
pb=Progressbar(root,orient=HORIZONTAL,length=250,mode='determinate')

def start():
    pb['value']=randint(10,30)
    root.update_idletasks()
    time.sleep(1)
    pb['value']=randint(30,65)
    root.update_idletasks()
    time.sleep(1)
    pb['value']=randint(65,85)
    root.update_idletasks()
    time.sleep(1)
    pb['value']=100
    root.update_idletasks()


button=Button(root,text='Start',command=start)
pb.place(x=25,y=15)
button.place(x=115,y=45)














root.mainloop()