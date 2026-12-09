from tkinter import *
Window = Tk()
Window.title("Root Window")
Window.geometry("400x400")
def Topwin():
    Top_window = Toplevel()
    Top_window.geometry("400x400")
    Top_window.title("Top level window")

button_master = Button(master=Window, text = "Open Top level window:", fg = "blue", bg = "white", command = Topwin)
button_master.pack()
Window.mainloop()
