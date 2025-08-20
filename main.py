from tkinter import *

window = Tk()
window.title('Mile to Km Converter')
window.minsize(width=200, height=100)
window.config(padx=30, pady=30)

miles_label = Label(text='Miles', font=('Arial', 8, 'normal'))
miles_label.grid(column=2, row=0)

km_label = Label(text='Km', font=('Arial', 8, 'normal'))
km_label.grid(column=2, row=1)


equal_label = Label(text='is equal to', font=('Arial', 8, 'normal'))
equal_label.grid(column=0, row=1)

miles_entry = Entry(width=10)
miles_entry.grid(column=1, row=0)


km_output = Label(text='0')
km_output.grid(column=1, row=1)

def convert():
    new_input = float(miles_entry.get())
    new_km_output = round(new_input * 1.609,2)
    km_output.config(text=f"{new_km_output}")

button = Button(text="Calculate", width=8, command=convert)
button.grid(column=1, row=2)
























window.mainloop()
