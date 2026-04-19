import tkinter as tk

root=tk.Tk()
root.title("Translate money")
root.geometry("400x400")
fram=tk.Frame(root, bg="aqua",width=400,height=400)
fram.pack(pady=10)
Entry1=tk.Entry(fram,fg="blue",width=20)
Entry1.pack(padx=10,pady=10)



def dollar():
    value=float(Entry1.get())*1.16
    label1.config(text=f"Your result is: {value}")

buttoni1=tk.Button(fram,fg="black",bg="white",width=20,command=dollar,text="USD$")
buttoni1.pack(padx=10,pady=10)
def frang():
    value=float(Entry1.get())*0.928
    label1.config(text=f"Your result is: {value}CHF")

buttoni2=tk.Button(fram,fg="black",bg="white",width=20,command=frang,text="CHF")
buttoni2.pack(padx=10,pady=10)
def Lek():
    value=float(Entry1.get())*96.57
    label1.config(text=f"Your result is: {value}LEK")

buttoni3=tk.Button(fram,fg="black",bg="white",width=20,command=Lek,text="ALL")
buttoni3.pack(padx=10,pady=10)
def paund():
    value=float(Entry1.get())*0.87
    label1.config(text=f"Your result is: {value}£")

buttoni4=tk.Button(fram,fg="black",bg="white",width=20,command=paund,text="GBP")
buttoni4.pack(padx=10,pady=10)
def Lir():
    value=float(Entry1.get())*30.40
    label1.config(text=f"Your result is: {value}₺")

buttoni5=tk.Button(fram,fg="black",bg="white",width=20,command=Lir,text="TRY")
buttoni5.pack(padx=10,pady=10)
def Yen():
    value=float(Entry1.get())*159.5
    label1.config(text=f"Your result is: {value}¥")

buttoni6=tk.Button(fram,fg="black",bg="white",width=20,command=Yen,text="JPY")
buttoni6.pack(padx=10,pady=10)















label1=tk.Label(fram,text="Your result is: ",fg="red",font=("arial",15))    
label1.pack()
root.mainloop()
