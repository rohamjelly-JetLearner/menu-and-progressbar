from tkinter import *

root=Tk()
root.title('menu')
root.geometry('300x200')

menu=Menu(root)
file=Menu(menu,tearoff=0)
edit=Menu(menu,tearoff=0)
menu.add_cascade(label='File',menu=file)
menu.add_cascade(label='Edit',menu=edit)
file.add_command(label='New File',command=None)
file.add_command(label='New Folder',command=None)
file.add_command(label='Save File',command=None)
file.add_separator()
file.add_command(label='Exit',command=root.destroy)
edit.add_command(label='Undo',command=None)
edit.add_separator()
edit.add_command(label='Cut',command=None)











root.config(menu=menu)
root.mainloop()