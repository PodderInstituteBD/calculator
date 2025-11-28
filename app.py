from tkinter import *
from datetime import date

page = Tk()
page.title = ("A calculator")
page.geometry = ("300x200")

Label(page,text="Do a math with us.").pack(pady=3)
number_entry1 = Entry(page,width=35)
number_entry1.pack(pady=5)
number_entry2 = Entry(page,width=35)
number_entry2.pack(pady=5)
text_display = Text(page,height=6, width=26)
text_display.pack(pady=8)

def math ():
    number1 = float (number_entry1.get())
    number2 = float(number_entry2.get())
    text_display.delete(1.0,END)
    text_display.insert(END,f"The sum is: {number1 + number2}\n")
    text_display.insert(END,f"The minus is: {number1 - number2}\n")
    text_display.insert(END,f"The result is: {number1 * number2}\n")
    text_display.insert(END,f"The division is: {number1 / number2}\n")
Button(page,text="submit",command=math).pack(pady=8)
page.mainloop()
