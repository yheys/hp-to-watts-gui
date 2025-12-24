from tkinter import *


window=Tk()
window.minsize(300,200)
window.title("Change The Hrsepoer(HP) to watt ")
window.config(padx=100,pady=50)

input=Entry()
input.get()
input.grid(column=2,row=1)

HP=Label(text="HP")
HP.grid(column=3,row=1)

is_equal=Label(text="is equal to")
is_equal.grid(column=1,row=2)

result=Label(text=0)
result.grid(column=2,row=2)

W=Label(text="watt")
W.grid(column=3,row=2)

def given():
    geven=int(input.get())*746
    result.config(text=geven)


button=Button(text="Calculate",command=given)
button.grid(column=2,row=3)










window.mainloop()













