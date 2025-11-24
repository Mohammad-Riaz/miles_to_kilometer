from tkinter import *

window = Tk()
window.title("Mile to Kilometer Converter")
window.config(padx=20, pady=20) # to add padding around the window

def calculate_kilometers():
    miles = float(input_entry.get())
    kilometers = round(miles * 1.609)
    calculated_answer_label.config(text=kilometers)

# Input Entry Box
input_entry = Entry(width=10)
input_entry.grid(column=1, row=0)
input_entry.insert(END, string="0")

# Text Labels
miles_label = Label(text="Miles")
miles_label.grid(column=2, row=0)

is_equal_label = Label(text="is equals to")
is_equal_label.grid(column=0, row=1)

kilometer_label = Label(text="Km")
kilometer_label.grid(column=2, row=1)

# Calculated Answer
calculated_answer_label = Label(text="0")
calculated_answer_label.grid(column=1, row=1)

# Calculate Button
calculate_button = Button(text="calculate", command=calculate_kilometers)
calculate_button.grid(column=1, row=2)



window.mainloop() # mainly at the end of your program