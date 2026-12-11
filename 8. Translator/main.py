from tkinter import *
from tkinter import ttk
from googletrans import Translator, LANGUAGES
# python -m pip install googletrans==4.0.0-rc1


def change(text="type",src="en",dest="hi"):
    trans=Translator()
    trans1=trans.translate(text,src=src,dest=dest)
    return trans1.text


def data():
    s = combo_box_source.get()
    d = combo_box_destination.get()

    msg = source_text.get(1.0, END).strip()

    if not msg:
        destination_text.delete(1.0, END)
        destination_text.insert(END, "Please enter text to translate.")
        return

    # Convert language names into language codes
    src_code = next((code for code, name in LANGUAGES.items()
                     if name == s.lower()), None)

    dest_code = next((code for code, name in LANGUAGES.items()
                      if name == d.lower()), None)

    try:
        text_get = change(text=msg, src=src_code, dest=dest_code)

        destination_text.delete(1.0, END)
        destination_text.insert(END, text_get)

    except Exception as e:
        destination_text.delete(1.0, END)
        destination_text.insert(END, "Translation Error: " + str(e))
    


root=Tk()
root.title("Translator")
root.geometry("500x700")
root.config(bg="Green")

label_text=Label(root,text="Translator",font=("Time New Roman",25,"bold"),bg="Red")
label_text.place(x=100,y=40,height=50,width=300)


frame=Frame(root).pack(side=BOTTOM)

label_text=Label(root,text="Source Text",font=("Time New Roman",20,"bold"),fg="White",bg="Black")
label_text.place(x=100,y=100,height=20,width=300)


source_text=Text(frame,font=("Time New Roman",25,"bold"),wrap=WORD)
source_text.place(x=10,y=130,height=150,width=480)



list_text=list(LANGUAGES.values())

combo_box_source=ttk.Combobox(frame,value=list_text)
combo_box_source.place(x=10,y=300,height=40,width=150)
combo_box_source.set("english")

button_change=Button(frame,text="Translate",relief=RAISED,command=data)
button_change.place(x=170,y=300,height=40,width=150)



combo_box_destination=ttk.Combobox(frame,value=list_text)
combo_box_destination.place(x=330,y=300,height=40,width=150)
combo_box_destination.set("hindi")


label_text=Label(root,text="Destination Text",font=("Time New Roman",25,"bold"),bg="Red")
label_text.place(x=100,y=360,height=30,width=300)

destination_text=Text(frame,font=("Time New Roman",25,"bold"),wrap=WORD)
destination_text.place(x=10,y=400,height=150,width=480)


root.mainloop()