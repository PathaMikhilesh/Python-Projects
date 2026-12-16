from tkinter import *
import os


def restart():
    os.system("shutdown /r /t 1")

def restart_time():
    os.system("shutdown /r /t 20")

def logout():
    os.system("shutdown /l")

def sleep():
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

def shutdown():
    os.system("shutdown /s /t 1")



# ------------------------------ GUI------------------------------
st=Tk()
st.title("Shutdown App")
st.geometry("600x600")
st.config(bg='black')


restart_button=Button(st,
                      text="Restart",
                      font=("Times New Roman",30,"bold"),
                      fg="#04D9FF",
                      bg="#FF5C00",
                      relief=RAISED,
                      cursor="plus",
                      command=restart)

restart_button.place(x=200,y=60,height=50,width=200)



restart_time_button=Button(st,
                      text="Restart Time",
                      font=("Times New Roman",25,"bold"),
                      fg="#04D9FF",
                      bg="#FF5C00",
                      relief=RAISED,
                      cursor="plus",
                      command=restart_time)

restart_time_button.place(x=200,y=170,height=50,width=200)



logout_button=Button(st,
                      text="Log-Out",
                      font=("Times New Roman",30,"bold"),
                      fg="#04D9FF",
                      bg="#FF5C00",
                      relief=RAISED,
                      cursor="plus",
                      command=logout)

logout_button.place(x=200,y=280,height=50,width=200)



sleep_button=Button(st,
                      text="Sleep",
                      font=("Times New Roman",30,"bold"),
                      fg="#04D9FF",
                      bg="#FF5C00",
                      relief=RAISED,
                      cursor="plus",
                      command=sleep)

sleep_button.place(x=200,y=390,height=50,width=200)



shutdown_button=Button(st,
                      text="Shutdown",
                      font=("Times New Roman",30,"bold"),
                      fg="#04D9FF",
                      bg="#FF5C00",
                      relief=RAISED,
                      cursor="plus",
                      command=shutdown)

shutdown_button.place(x=200,y=500,height=50,width=200)



st.mainloop()