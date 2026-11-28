from tkinter import*
window=Tk()
window.title("toplevel window access")
window.geometry("500x600")

def toplevel():
    top=Toplevel()
    top.title("this is toplevel window")
    top.geometry("200x300")
    l=Label(top,text="this is a toplevel window")
    l.pack()
    l.mainloop()
l1=Label(window,text="this is the main level window")
l1.pack()
btn=Button(window,text="click",command=toplevel)
btn.pack()
mainloop()