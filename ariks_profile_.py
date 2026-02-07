import tkinter as tk
from tkinter import *
import webbrowser

Windo = tk.Tk()

Windo.title('TAREK AMIN ARIK')
Windo.geometry('420x420')
Windo.config(bg = 'black')
window = Frame(Windo,bg = 'black',width = 420,height = 420)
window.pack(expand = True,fill = 'both')

#button activity in more page....
def streamlit():
    webbrowser.open('https://share.streamlit.io/?utm_source=streamlit&utm_medium=referral&utm_campaign=main&utm_content=-ss-streamlit-io-cloudpagehero')
def streamlit_profile():
        webbrowser.open('https://profilepy-3t8ez4hcjvvmwsczqmxnbz.streamlit.app/')

#tabs in contactinfoo page....
def facebook():
    def open_fb():
        webbrowser.open('https://www.facebook.com/tarekamin.arik')
    fb = Frame(frame_3,width = 269,height = 349,bg ="#ACACAC")
    fb.place(x=0,y=25)
    Button(fb,text = '📘 Facebook',font =('Times New Roman',25),bg ="#ACACAC",activebackground ='#6C6565',command = open_fb ).place(x = 45,y = 100)
def instagram():
    def open_insta():
        webbrowser.open('https://www.instagram.com/mr.arik7/?hl=en')
    insta = Frame(frame_3,width = 269,height = 349,bg ='#ACACAC')
    insta.place(x=0,y=25)
    Button(insta,text = '📸 Instagram',font =('Times New Roman',25),bg ="#ACACAC",command = open_insta).place(x = 45,y = 100)
def whatsapp():
    def open_wp():
        webbrowser.open('https://wa.me/8801327359596')
    wp = Frame(frame_3,width = 269,height = 349,bg ='#ACACAC')
    wp.place(x=0,y=25)
    Button(wp,text = '💬whatsapp',font =('Times New Roman',25),bg ="#ACACAC",command = open_wp).place(x = 45,y = 100)
def telegram():
    def open_tg():
        webbrowser.open('https://wa.me/8801327359596')
    tg = Frame(frame_3,width = 269,height = 349,bg ='#ACACAC')
    tg.place(x=0,y=25)
    Button(tg,text = '🤖Telegram',font =('Times New Roman',25),bg ="#ACACAC",command = open_tg).place(x = 45,y = 100)
def maintab():
    Frame(frame_3,width = 269,height = 349,bg ='green')

#clear method to refresh frames...
def clear():
    for all in frame_3.winfo_children():
        all.destroy()

#button activity in frame 2...
def home_page():
    clear()
    Label(frame_3,text = 'home page',font = ('Times New Roman',20,'bold'),bg = "#ACACAC").place(x =70,y =50 )
    Label(frame_3,text = 'Yooohh 👋😄\nI’m Arik 🌙✨ (AKA nothing… cuz I’m mysterious like that 👀)\nI made this GUI app so you can know me a tiny bit 💗\nFor now, my socials are here 📱💬\nMore cool stuff coming soon… maybe 😌💫\n🎉🎂10 oct ',font = ('Times New Roman',7),bg = "#ACACAC").place(x =2,y =135 )
    Label(frame_3,text = '--------------------------------------------------------------------------------------------',font = ('Times New Roman',10,''),bg = "#ACACAC").place(x =0,y =95)
    Label(frame_3,text = '--------------------------------------------------------------------------------------------',font = ('Times New Roman',10,''),bg = "#ACACAC").place(x =0,y =240)
def contact_info():
    main_tab =Frame(frame_3,width = 269,height = 349,bg ="#ACACAC")
    main_tab.place(x=0,y=0)
    Button(main_tab,text = 'facebook',command = facebook).place(x =0,y =0)
    Button(main_tab,text = 'instagram',command =instagram).place(x =60,y =0)
    Button(main_tab,text = 'whatsapp',command = whatsapp).place(x =124,y =0)
    Button(main_tab,text = 'telegram',command = telegram).place(x =186,y =0)
    Label(frame_3,text = '--------------------------------------------------------------------------------------------',font = ('Times New Roman',10,''),bg = "#ACACAC").place(x =0,y =85)
    Label(frame_3,text = '--------------------------------------------------------------------------------------------',font = ('Times New Roman',10,''),bg = "#ACACAC").place(x =0,y =260)
    Label(frame_3,text = 'contact info',font = ('Times New Roman',20,'bold'),bg = "#ACACAC").place(x =68,y =165 )
def more():
    clear()
    Label(frame_3,text = 'other frameworks(^///^)',font = ('Times New Roman',20),bg = "#ACACAC").place(x =0,y =180  )
    Label(frame_3,text = '--------------------------------------------------------------------------------------------',font = ('Times New Roman',10,''),bg = "#ACACAC").place(x =0,y =65)
    Label(frame_3,text = '--------------------------------------------------------------------------------------------',font = ('Times New Roman',10,''),bg = "#ACACAC").place(x =0,y =130)
    Button(frame_3,text = 'lets goo..',font =40,bg ="#6C6565",activebackground ='#ACACAC',command = streamlit).place(x =95,y=250)      
    Label(frame_3,text = '(^///^)profile on streamlit',font = ('Times New Roman',18),bg = "#ACACAC").place(x =0,y =25)
    Button(frame_3,text = 'lets goo..',font =40,bg ="#6C6565",activebackground ='#ACACAC',command = streamlit_profile).place(x =95,y=95)
    Label(frame_3,text = '--------------------------------------------------------------------------------------------',font = ('Times New Roman',10,''),bg = "#ACACAC").place(x =0,y =220)
    Label(frame_3,text = '--------------------------------------------------------------------------------------------',font = ('Times New Roman',10,''),bg = "#ACACAC").place(x =0,y =290)

# heading frame_1.............
frame_1 = Frame(window,
                bg = '#6C6565',
                width = 420,
                height =70)
frame_1.place(x=0 ,y=0)
Label (frame_1,text = '5th Semester\nComputer Science And Technology\nBrahmanbaria Polytechnic Institution',font =  ('Segoe UI',7),bg ='#6C6565',fg = 'white').place(x =250 ,y =15)
Label (frame_1,text = 'TAREK AMIN ARIK',font =  ('Segoe UI',20),bg ='#6C6565',fg = 'white').place(x =10 ,y =15 )

# menu Frame_2.............
frame_2 = Frame(window,
                bg = '#6C6565',
                width = 150,
                height =349)
frame_2.place(x =0,y = 71)
Label (frame_2,text = 'MENU',font =  ('Segoe UI',20,'bold'),bg ='#6C6565',fg = "#363636").place(x = 30,y = 10)
Label (frame_2,text = '-Arik',font =  ('',8,''),bg ='#6C6565',fg = "#363636").place(x = 100,y = 320)
Button(frame_2,text = 'HOME',font = ('Segoe UI',10),bg = '#ACACAC',activebackground = '#6C6565',activeforeground = '#ACACAC',command = home_page).place(x = 45,y = 100)
Button(frame_2,text = 'contact info',font = ('sins',10),bg = '#ACACAC',activebackground = '#6C6565',activeforeground = '#ACACAC',command = contact_info).place(x = 35,y = 141)
Button(frame_2,text = 'MORE',font = ('Segoe UI',10),bg = '#ACACAC',activebackground = '#6C6565',activeforeground = '#ACACAC',command = more).place(x = 45,y = 180)
# display frame_3.................

frame_3 = Frame(window,
                bg = "#ACACAC",
                width = 269,
                height =349)
frame_3.place(x =151,y = 71)
Label(frame_3,text = '“The world is cruel,\nbut also very beautiful.”',font = ('Times New Roman',15,'bold'),fg = '#363636',bg = "#ACACAC").place(x = 30,y =145 )
Label(frame_3,text = '-attack on titan',font = ('Times New Roman',10),fg = '#363636',bg = "#ACACAC").place(x = 150,y =195 )

tk.mainloop()