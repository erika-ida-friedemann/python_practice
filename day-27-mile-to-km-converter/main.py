from tkinter import *

def button_clicked():
    new_km = int(input.get())*1.609344
    label4["text"] = new_km

window = Tk()
window.title("Mile to Km Converter")
window.minsize(width=500, height=300)
window.config(padx=50, pady=50)

#Label
label1 = Label(text = "Miles", font=("Arial", 25, "bold"))
label1.grid(column=2, row=0)
label1.config(padx=20, pady=20)

label2 = Label(text = "is equal to", font=("Arial", 25))
label2.grid(column=0, row=1)
label2.config(padx=20, pady=20)

label3 = Label(text = "Km", font=("Arial", 25, "bold"))
label3.grid(column=2, row=1)
label3.config(padx=20, pady=20)

label4 = Label(text = "0", font=("Arial", 25, "bold"))
label4.grid(column=1, row=1)
label4.config(padx=20, pady=20)

#Button
button = Button(text="Calculate", command=button_clicked)
button.grid(column=1, row=2)


#Entry
input = Entry(width=10)
input.grid(column=1, row=0)





window.mainloop()

