from tkinter import *
Window = Tk()
Window.title("Root Window")
Window.geometry("400x400")
label_master = Label(master=Window, text = "Welcome to the denomination calculator.", fg = "white", bg="blue")
label_master.pack()
def Topwin():
    Top_window = Toplevel()
    Top_window.geometry("400x400")
    Top_window.title("Denomination Calculator")
    l_info = Label(text = "Enter the amount to be calculated:", fg = "white", bg = "blue") 
    l_info.pack()
    entry1 = Entry(master=Top_window, width = 20)
    entry1.pack()
    Calculate = Button(master=Top_window, text = "Calculate", fg = "blue", bg = "white", command = lambda: calculate_denominations(entry1.get(), e1, e2, e3))
    Calculate.pack()
    l_start = Label(master=Top_window, text = "The denominations are:", fg = "white", bg = "blue")
    l_start.place(x = 10, y = 100)
    l1 = Label(master=Top_window, text = "500: ", fg = "white", bg = "blue")
    l1.place(x = 10, y = 130)
    l2 = Label(master=Top_window, text = "100: ", fg = "white", bg = "blue")
    l2.place(x = 10, y = 160)
    l3 = Label(master=Top_window, text = "50: ", fg = "white", bg = "blue")
    l3.place(x = 10, y = 190)
    e1 = Entry(master=Top_window, width = 20)
    e1.place(x = 100, y = 130)
    e2 = Entry(master=Top_window, width = 20)
    e2.place(x = 100, y = 160)
    e3 = Entry(master=Top_window, width = 20)
    e3.place(x = 100, y = 190)
    def calculate_denominations(amount, e1, e2, e3):
        try:
            amount = int(amount)
            if amount < 0:
                raise ValueError("Amount cannot be negative.")
            denominations = [500, 100, 50]
            counts = []
            for denom in denominations:
                count = amount // denom
                counts.append(count)
                amount -= count * denom
            e1.delete(0, END)
            e2.delete(0, END)
            e3.delete(0, END)
            e1.insert(0, str(counts[0]))
            e2.insert(0, str(counts[1]))
            e3.insert(0, str(counts[2]))
        except ValueError as ve:
            error_window = Toplevel()
            error_window.title("Error")
            error_label = Label(error_window, text=str(ve), fg="red")
            error_label.pack()

    



button_master = Button(master=Window, text = "Open Denomination calculator:", fg = "blue", bg = "white", command = Topwin)

button_master.pack()
Window.mainloop()