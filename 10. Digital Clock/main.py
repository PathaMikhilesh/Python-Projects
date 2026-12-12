from tkinter import *
import datetime




def date_time():
    time=datetime.datetime.now()
    hrs=time.strftime('%I')  # generates Hour
    mins=time.strftime('%M') # generates Min
    secs=time.strftime('%S') # generates Seconds
    indicator=time.strftime('%p')  # generates Am / Pm
    date=time.strftime('%d') # generates date
    month=time.strftime('%b') # generates month or else use %m we get as month digits like june=6
    year=time.strftime('%Y') # generates year in 0000 format or else use %y then we get in 00(last two digits) format
    day=time.strftime('%a') # generates day
    
    
    label_hour.config(text=hrs)
    label_minute.config(text=mins)
    label_second.config(text=secs)
    label_indicator.config(text=indicator)
    label_date.config(text=date)
    label_month.config(text=month)
    label_year.config(text=year)
    label_day.config(text=day)
    
    label_hour.after(1000,date_time)
    
    


clock=Tk()
clock.title("Clock")
clock.geometry("1000x500")
clock.config(bg="white")


label_hour=Label(clock,text="00",
                 font=("Victor Mono",60,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_hour.place(x=120,y=50,height=110,width=100)

label_minute=Label(clock,text="00",
                 font=("Victor Mono",60,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_minute.place(x=340,y=50,height=110,width=100)

label_second=Label(clock,text="00",
                 font=("Victor Mono",60,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_second.place(x=560,y=50,height=110,width=100)

label_indicator=Label(clock,text="00",
                 font=("Victor Mono",50,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )

label_indicator.place(x=780,y=50,height=110,width=100)







label_hour_text=Label(clock,text="Hr",
                 font=("Victor Mono",20,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_hour_text.place(x=120,y=190,height=40,width=100)

label_minute_text=Label(clock,text="Min",
                 font=("Victor Mono",20,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_minute_text.place(x=340,y=190,height=40,width=100)

label_second_text=Label(clock,text="Sec",
                 font=("Victor Mono",20,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_second_text.place(x=560,y=190,height=40,width=100)

label_indicator_text=Label(clock,text="Am/Pm",
                 font=("Victor Mono",20,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_indicator_text.place(x=780,y=190,height=40,width=100)








label_date=Label(clock,text="00",
                 font=("Victor Mono",60,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_date.place(x=120,y=270,height=110,width=100)

label_month=Label(clock,text="00",
                 font=("Victor Mono",40,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_month.place(x=340,y=270,height=110,width=100)

label_year=Label(clock,text="00",
                 font=("Victor Mono",30,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_year.place(x=560,y=270,height=110,width=100)

label_day=Label(clock,text="00",
                 font=("Victor Mono",45,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_day.place(x=780,y=270,height=110,width=100)







label_date_text=Label(clock,text="Date",
                 font=("Victor Mono",20,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_date_text.place(x=120,y=410,height=40,width=100)

label_month_text=Label(clock,text="Month",
                 font=("Victor Mono",20,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_month_text.place(x=340,y=410,height=40,width=100)

label_year_text=Label(clock,text="Year",
                 font=("Victor Mono",20,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_year_text.place(x=560,y=410,height=40,width=100)

label_day_text=Label(clock,text="Day",
                 font=("Victor Mono",20,"bold"),
                 bg="#000000",fg="#04D9FF"
                 )
label_day_text.place(x=780,y=410,height=40,width=100)



date_time()


clock.mainloop()