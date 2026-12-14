from tkinter import *
import speedtest 
# to install speedtest module use -->   python -m pip install speedtest-cli


def speed_test():
    speed=speedtest.Speedtest()
    speed.get_best_server()
    down_speed=str(round(speed.download()/(10**6),3))+ " Mbps"
    upload_speed=str(round(speed.upload()/(10**6),3))+ " Mbps"
    lab_download_text.config(text=down_speed)
    lab_upload_text.config(text=upload_speed)


speed=Tk()
speed.title("Internet Speed Test")
speed.geometry("500x600")
speed.config(bg="black")


lab=Label(speed,
          text="Internet Speed Test",
          font=("Times New Roman",30,"bold"),
          bg="black",
          fg="#2CBBAB"
        )
lab.place(x=60,y=40,height=40,width=380)




lab_download=Label(speed,
          text="Download Speed",
          font=("Times New Roman",30,"bold"),
          bg="black",
          fg='#FF5C00'
        )
lab_download.place(x=60,y=130,height=50,width=380)

lab_download_text=Label(speed,
          text="00",
          font=("Times New Roman",30,"bold"),
          bg="black",
          fg='#04D9FF'
        )
lab_download_text.place(x=60,y=200,height=50,width=380)



lab_upload=Label(speed,
          text="Upload Speed",
          font=("Times New Roman",30,"bold"),
          bg="black",
          fg='#FF5C00'
        )
lab_upload.place(x=60,y=290,height=50,width=380)

lab_upload_text=Label(speed,
          text="00",
          font=("Times New Roman",30,"bold"),
          bg="black",
          fg='#04D9FF'
        )
lab_upload_text.place(x=60,y=360,height=50,width=380)


button=Button(speed,
              text='Check',
              font=("Times New Roman",30,"bold"),
              bg="#00FF80",
              fg="#3E47C0",
              relief=RAISED,
              command=speed_test
              )
button.place(x=60,y=460,height=50,width=380)


speed.mainloop()