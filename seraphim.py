import customtkinter as ctk
import os
import datetime
import time

#screen
root = ctk.CTk()
root.title("Seraphim")
root.attributes("-topmost",True)
root.attributes("-alpha",0.85)
root.attributes("-transparentcolor","#242424")
root.overrideredirect(True)

sh = root.winfo_screenheight()
sw = root.winfo_screenwidth()
h = 70
loc_y = (sh-h)//7

#input box
def_col = "#ffffff"
color = None
if color is None:
    color = def_col

frame = None
sbox = None
w = None
    #border
def cnt():
    w = 850
    #screen dimensions
    loc_x = (sw-w)//2     
    root.geometry(f"{w}x{h}+{loc_x}+{loc_y}")

    global frame
    global sbox 
    global color

    frame = ctk.CTkFrame(
        root,
        border_width= 2,
        border_color=color,
        corner_radius=13
    )

    #text_box
    sbox = ctk.CTkEntry(
        frame,
        height=50,
        width=50,
        font=("Copperplate Gothic Light",17),
        placeholder_text="Search Utilities",
        placeholder_text_color= color,
        bg_color="transparent",
        text_color=color,
        border_width = 0,
        fg_color="transparent"
        )

    #icon
    lab = ctk.CTkLabel(
        frame,
        text = "\|/",
        bg_color="transparent",
        text_color=color
    )
    frame.pack(pady=5)
    lab.grid(row = 0,column = 0, padx = (10,3), pady =3)
    sbox.grid(row = 0, column = 1,pady = 3,padx=6)
cnt()

#animation logic ==>opening
j = 0
def exp():
    global sbox
    global j

    for i in range(10):
        
        w = j*80
        loc_x = (sw-w)//2

        j +=1
        sbox.configure(width = int(j*70))
        root.geometry(f"{75*j}x70+{loc_x}+{loc_y}")
        root.after(1)
        root.update()
    sbox.after(700, lambda: sbox.focus())
exp()


#animation logic ==> closing
def close(event=None):
    frame.pack(pady=5)
    sbox.grid(row = 0, column = 1,pady = 3,padx=6)
    global j

    w = 0
    for i in range(10):
        
        w = j*80
        loc_x = (sw-w)//2

        j -=1
        sbox.configure(width = int(j*70))
        root.geometry(f"{75*j}x70+{loc_x}+{loc_y}")
        root.after(1)
        root.update()
    if j< 10: root.destroy()

root.bind("<Escape>",close)


def enter(event=None):
    query =sbox.get().lower()
    que = query.split()
    print(que)
    sbox.delete(0,'end')

    for i in range(len(que)):
        if(que[i] == "snotes"):
            snotes()

        elif(que[i] == "clock"):
            clock()

        elif(que[i] == "setting" or que[i] =="config"):
            setting()

#config setting part ======================================================================================================================================================
bdr_o = None

def setting(master = None):
    global bdr_o

    colors = { 
        'White': '#ffffff',
        'Orange': '#ff4d00',
        'Red': '#ff0000',
        'Cyan': '#7ca2c1'
    }

    brd_c = color
    x = ("CopperPlate Gothic Light",-16)
    lay = None

    #con = ctk.CTk()
    con = ctk.CTkToplevel(master)
    con.configure(fg_color = "#020202")
    con.title("Settings Menu")
    con.attributes("-alpha", 0.89)
    con.geometry("450x400+200+200")

    top = ctk.CTkLabel(
            con,
            text = "SE TTI NGS",
            font = ("Anurati", -34),
            fg_color="transparent"
        )
    top.pack(anchor ='nw',padx = 10,pady = 10)

    def redraw():
        nonlocal lay
        nonlocal brd_c
        global bdr_o

        print( brd_c)
        lay  = ctk.CTkFrame(
            con,
            border_width=3,
            border_color = brd_c,
            fg_color="transparent"
        )
        lay.pack(padx = 10,pady = 10, fill = "both", expand = True)

        colr = ctk.CTkLabel(
            lay,
            text = "Themes",
            font = ("CopperPlate Gothic Light", -26)
        )
        colr.grid(padx = 8,pady = 10)

        bdr = ctk.CTkLabel(
            lay,
            text = "Border color",
            font = x
        )
        bdr.grid(row =1,column = 0,padx = 10)


        bdr_o = ctk.CTkOptionMenu(
            lay,
            values=list(colors.keys()),
            command= bdrc,
            fg_color = color ,
            button_color="#3b4252"
        )
        if (color =="#ffffff"):
                bdr_o.configure(text_color ="#001030")

        bdr_o.grid(row=1,column = 1,padx = (100,10))

    def bdrc(option):
        nonlocal lay
        nonlocal brd_c
        global color
        global bdr_o
        global frame
        global w

        brd_c = colors[option] 
        color = colors[option]
        print(brd_c)
        lay.destroy()    # ]     config part
        redraw()         # ]
        if (option =="White"):
                bdr_o.configure(text_color ="#001030")

        frame.destroy()
        cnt() 
        w = 845
        sbox.configure(width = 700)

        bdr_o.set(option)

    redraw()

#notepad section ========================================================================================================

ct = 0 #Magic stuff dont touch it !!!

def snotes(master =None):
    global color
    #window_attributes_start
    nroot = ctk.CTkToplevel(master)

    nroot.title("Notes")
    nroot.attributes("-topmost",True)
    nroot.attributes("-alpha",0.89)
    nroot.overrideredirect(True)
    nroot.attributes("-transparentcolor","#262626")
    nroot.configure(fg_color="#262626") 
    x_ax = (nroot.winfo_screenwidth()-380)
    nroot.geometry(f"360x350+{x_ax}+200")
    #Window_attribute_end

    #ui
    canvas = ctk.CTkFrame(
        nroot,
        border_width=3,
        corner_radius= 25,
        fg_color="#262626",
        border_color=color
    )
    canvas.pack(fill = "both", expand = True)

    #top title_start
    title = ctk.CTkLabel(canvas,
    text = "Seraph-Notes",
    font=("Anurati",26,"underline"),
    text_color=color
    )
    title.pack(padx=12,pady=14)
    #top title_end

    #workspace_start
    space = ctk.CTkScrollableFrame(
        canvas,
        scrollbar_fg_color="transparent",
        scrollbar_button_hover_color=color,
        border_width=2,
        corner_radius= 25,
        fg_color="#0d0e0e",
        border_color= color

    )   
    area = ctk.CTkFrame(                   # border
        space,
        border_width = 2,
        border_color = color, 
        corner_radius = 15,
        fg_color="#0d0e0e"

    )
    area.columnconfigure(1,weight=1)

    space.pack(expand = True, fill = "both")
    area.pack(fill = "both",expand = True,pady =(10,5))

    #btn_area_start    
    def btn():
        global ct
        global color
        i = ct+1
        ct +=1
        print(f"btn clicked {ct} times")
        
        def cbtick():
            tb.delete(0.0,"end")
            tb.configure(height= 35)
            time.sleep(0.3)
            cb.deselect()     

            if (ct >1): 
                cb.destroy()
                tb.destroy()

        cb = ctk.CTkCheckBox(
        area,
        text= "",
        width=1,
        border_color=color,
        corner_radius = 15,
        command=cbtick
        )
        cb.grid(row=i, column=0, padx=(10,2), pady=10, sticky='w')

        tb = ctk.CTkTextbox(
            area,
            height=35,
            text_color=color
        )
        tb.configure(font=("Lucida Calligraphy", 16, "bold"))
        tb.grid(row =i, column=1, padx=(0,7), pady=5, sticky = 'ew')
            
        def multi(event=None):
            loc = event.widget
            ch = tb.cget("height")
            nh = ch +27
            tb.configure(height = nh)
           # print(ch)
           # print(nh)
            
        tb.bind("<Return>",multi)

    addbtn = ctk.CTkButton(
        area,
        text="+",
        text_color=color,
        corner_radius=50,
        width=15,
        fg_color="#1b1b1b",
        command = btn
    )
    addbtn.grid(row=0,column=0, sticky='w')

    if (ct <=1) : btn()
    #btn_area_end
    #workspace_end

    #keybinds functions
    def close(event=None):
        nroot.destroy()

    #window keybinds
    nroot.bind("<Escape>",close)

    #clock part ================================================================================================================

def clock(master = None):#master = None):
    global color
  #  clock = ctk.CTkToplevel(master)
    clock = ctk.CTkToplevel(master)
    clock.overrideredirect(True)
    clock.attributes("-topmost",True)
    clock.attributes("-alpha",0.85)
    clock.attributes("-transparentcolor", "#242424")
    clock.geometry("350x250+50+350")

    ui = ctk.CTkFrame(
        clock,
        border_width= 5,
        border_color=color,
        corner_radius= 30
    )
    ui.pack(fill = "both",expand = True, padx = 5, pady =5)
    
    fr= ctk.CTkFrame(
        ui,
        fg_color="transparent"
    )
    fr.pack(fill = "both",expand = True,padx = 40)

    week = ctk.CTkLabel(
        fr,
        text = "DAY",
        font=("Anurati",-20),
        text_color=color
    )
    week.pack(padx = 40, pady =(40,10), anchor = "e")

    time = ctk.CTkLabel(
        fr,
        text = "00:00",
        font = ("Digit Tech 9",-78,),
        text_color= color
    )
    time.pack(anchor = "w")

    col = ctk.CTkLabel(
        fr,
        text = ":",
        font = ("Blackbones DEMO", -77),
        text_color=color
    )
    col.place(relx = 0.46, rely = 0.3)

    apm = ctk.CTkLabel(
        fr,
        text = "AM/PM",
        font = ("Anurati",-20),
        text_color="#04d9ff"
    )
    apm.pack(padx = 40, pady =(10,10), anchor = "se")

    def update():
        dat = datetime.datetime.now()
        tim = dat.strftime("%I:%M")
        #print(tim)
        sec = int(dat.strftime("%S"))
        #print(sec)
        day = dat.strftime("%a").upper()
        #print(day)
        mon = dat.strftime("%b")
        #print(mon)
        amp = dat.strftime("%p")
    # print(amp)
        week.configure(text = day)
        time.configure(text = tim)
        apm.configure(text = amp)
        
        if (sec %2 == 0):
            col.configure(text = " ")
        else:
            col.configure(text = ":")

        clock.after(1000,update)

    clock.after(350,lambda: fr.forget()) 
    clock.after(500,lambda: fr.pack(padx = 40,fill = "both", expand = True))
    clock.after(500,update)

#2nd frame config
    stwh = ctk.CTkFrame(
        ui,
        fg_color = "transparent"
    )

    title = ctk.CTkLabel(
        stwh,
        text="T I ME R",
        text_color=color,
        font = ("Anurati",15)
    )
    title.pack()

#minute logic
    hrs = 0                                                   #hrs = minute but it seems like hour here soo ---> 00:00
    hr = ctk.CTkLabel(
        stwh,
        text = f"{hrs:02d}",
        font = ("Digit Tech 9",-84,),
        text_color= color
    )
    hr.place(relx =0,rely = 0.3)

#seconds config 
    min = 0                                                     #min = second but 00:00<--- here it looks like min soo 
    minu = ctk.CTkLabel(
        stwh,
        text = f"{min:02d}",
        font = ("Digit Tech 9",-84,),
        text_color= color
    )
    minu.place(relx = 0.6,rely =0.3)

    coln = ctk.CTkLabel(
        stwh,
        text = ":",
        font = ("Blackbones DEMO", -77),
        text_color=color
    )
    coln.place(relx = 0.46, rely = 0.3)

    #tab switching logic and keybinds       
    i= 0
    list = [fr, stwh]
    def tab (event = None):
        nonlocal i
        list[i].forget()
        i = (i+1)%len(list)
        list[i].pack(fill = "both", expand = True,padx = 40)
    clock.bind("<Tab>",tab)                                     #changing tab keybind

# setting timer logic
    def hwheel(event = None):                                    #hwheel for min 
        nonlocal hrs
        if (event.delta <0):
            hrs += 1
            hr.configure(text = f"{hrs:02d}")
            print(f"hrs:{hrs}")

        elif (event.delta >0):
            if (hrs !=0):
                hrs -=1
                hr.configure(text = f"{hrs:02d}")
                print(f"hrs :{hrs}")

    def wheel(event = None):                                  #wheel for second 
        nonlocal min
        if (event.delta <0):
            min += 1
            minu.configure(text = f"{min:02d}")
            print(min)

        elif (event.delta >0):
            if (min !=0):
                min -=1
                minu.configure(text = f"{min:02d}")
                print(min)
    
       
    hr.bind("<MouseWheel>", hwheel)              #min timer keybind
    minu.bind("<MouseWheel>",wheel)              #sec timer keybind
    
    tmr = False
    #countdown logic
    loop = None
    def cd(event = None):
            nonlocal tmr, hrs, min, loop
            tmr = True
            tt = (hrs *60)+min

            hr.unbind("<MouseWheel>")
            minu.unbind("<MouseWheel>")
            stwh.unbind("<Return>")

            if tt >0:
                tt-= 1
                hrs = tt //60
                hr.configure(text = f"{hrs:02d}")            # ticking output                
                min = tt %60
                minu.configure(text = f"{min:02d}")          # ticking output      
            
            if tt < 15:
                ui.configure(border_color = "#ff0000")
                coln.configure(text_color = "#ff0000")
            
            if tt < 10:
                ui.configure (border_color = "red")
                hr.configure(text_color = "red")
                minu.configure(text_color = "red")
                coln.configure(text_color = "red")

            if tt ==0:          
                rst()                                       # unlocking keybinds
                return
            print(tt)

            loop =stwh.after(1000,cd)                       # looping logic 
    stwh.bind("<Return>",cd)                                #countdown keybind

#play pause logic 
    pause = False
    def plpa(event = None):

        nonlocal tmr, pause, loop

        if tmr == True:
            if pause == False:
                pause = True
                stwh.after_cancel(loop)

            else:
                loop = stwh.after(1000,cd)
                pause = False

    stwh.bind("<space>", plpa)

    def rst():  
            tmr = False
            hr.bind("<MouseWheel>", hwheel)
            minu.bind("<MouseWheel>",wheel)
            stwh.bind("<Return>",cd)

            ui.configure(border_color = color)
            hr.configure(text_color = color)
            minu.configure(text_color = color)
            coln.configure(text_color = color)

            return

#exit logic
    def esc (event=None):
        clock.destroy()
    clock.bind("<Escape>",esc)                   # exit keybind

root.bind("<Return>",enter)

root.mainloop() 