import tkinter as tk

root=tk.Tk()
root.title("Guess the Number")
root.geometry("300x400")

frame=tk.Frame(root,width=400,height=300, bg="gray", padx=20,pady=30)
frame.pack(pady=10)
import random
randi=tk.IntVar(value=random.randint(1,100))
entry1=tk.Entry(frame,fg="black",width=30)
entry1.pack()
entry11=tk.IntVar(entry1)
label1=tk.Label(frame,fg="Red",text="Ju lutem Sheno nje numer") 
label1.pack() 
def gjej():
    if(randi.get()>entry11.get()):
        label1.config(text="Ju lutem shenoni nje numer me te madh")
    elif(randi.get()<entry11.get()):
        label1.config(text="shenoni nje numer me te vogel")
    else:
        label1.config(text="ju keni qelluar numrin e sakt") 
buttoni=tk.Button(frame,text="Guess",command=gjej,fg="Red",width=10,height=1,bg="white",padx=0,pady=0)
buttoni.pack()        
       

  
root.mainloop()