from tkinter import *
from tkinter import messagebox
import time

window = Tk()
window.geometry("400x400")

hour = StringVar()
minute = StringVar()
second = StringVar()

hour.set("00")
minute.set("00")
second.set("00")

hourbox = Entry(window,width=3,font=("Arial",16,""),textvariable=hour)
minutebox = Entry(window,width=3,font=("Arial",16,""),textvariable=minute)
secondbox = Entry(window,width=3,font=("Arial",16,""),textvariable=second)

hourbox.place(x=100,y=40)
minutebox.place(x=200,y=40)
secondbox.place(x=300,y=40)

def start_timer():
    try:
        
        temp = int(hour.get()) * 3600 + int(minute.get()) * 60 + int(second.get())
    except:
        print("please input the right value")

    while temp > -1:
        mins,secs = divmod(temp,60)

        hours = 00
        if mins > 60:
            hours,mins = divmod(mins,60)

        hour.set("{00:2d}".format(hours))
        minute.set("{00:2d}".format(mins))
        second.set("{00:2d}".format(secs))
        window.update()


        time.sleep(1)

        if temp == 00:
            messagebox.showinfo("Timer","Times up !")
        temp -= 1        

timer_button = Button(width=15,height=3,fg="white",bg="black",text="set timer",font=("Arial",16),command=start_timer)

timer_button.place(x=115,y=198)

window.mainloop()
