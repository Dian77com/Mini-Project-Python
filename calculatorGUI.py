import tkinter as tk

root=tk.Tk()
root.title("Calculator")
root.geometry("300x400")
frame=tk.Frame(root, bg="orange", padx=10,pady=10)
frame.pack()

entry1=tk.Entry(frame,bg="white",fg="black")
entry1.pack()
entry2=tk.Entry(frame,bg="white",fg="black")
entry2.pack()



def Mbledh():
    f=int(entry1.get())+int(entry2.get())
    label.config(text=f"your result is: {f}")
def Zbrit():
    f=int(entry1.get())-int(entry2.get())
    label.config(text=f"your result is: {f}")
def Shumzo():
    f=int(entry1.get())*int(entry2.get())
    label.config(text=f"your result is: {f}")
def Pjesto():
    f=int(entry1.get())/int(entry2.get())
    label.config(text=f"your result is: {f}")
def Reset():
    entry1.delete(0,tk.END)
    entry2.delete(0,tk.END)

ButtoniM=tk.Button(frame, bg="white", text="+" ,command=Mbledh)
ButtoniM.pack()
ButtoniZ=tk.Button(frame, bg="white", text="-" ,command=Zbrit)
ButtoniZ.pack()
ButtoniSh=tk.Button(frame, bg="white", text="*" ,command=Shumzo)
ButtoniSh.pack()
ButtoniP=tk.Button(frame, bg="white", text="/" ,command=Pjesto)
ButtoniP.pack()
ButtoniR=tk.Button(frame, bg="white", text="Reset" ,command=Reset)
ButtoniR.pack()

label=tk.Label(frame,text=f"your result: ")
label.pack()


root.mainloop()