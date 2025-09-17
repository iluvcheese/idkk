from tkinter import *

window = Tk()
window.title("superior celcius to amerima units")
window.geometry("400x130")
window.configure(background = "SteelBlue2")

def hhhhjj():
    si = userinput.get()
    ev = (float(si)*9/5) + 32
    title3.config(text = ev)

title1 = Label(window, text = "idk why u use dis")
title1.place(x = 155,  y = 0)
title2 = Label(window, text = "put like celcius mhm")
title2.place(x = 145, y = 20)
title3 = Label(window, text = "output")
title3.pack(side = BOTTOM)

button = Button(window, text = "convert", command = hhhhjj)
button.place(x = 175, y = 75)

userinput = Entry(window)
userinput.place(x = 140, y = 50)


window.mainloop()
