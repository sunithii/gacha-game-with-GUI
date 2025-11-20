#เกมสุ่มกาชา เริ่มจากการหา JEM โดยใช้ปุ่ม ATTAC 1 ครั้งจะได้ 1 JEM ใช้ปุ่ม SKIL 1 ครั้งจะได้ 5 JEM แต่ต้องกด ATTAC 5 ก่อนถึงครั้งจะกด SKIL ได้ 1 ครั้ง และการสุ่ม 1 ครั้งใช้ 10 JEM มีโอกาส 5% ที่จะได้ตัวละคร SCALAMUDหรือNAHIHI ซึ่งแต่ละตัวจะกดครั้งเดียวได้ถึง 2 JEM หากสุ่มได้ซ้ำจะนำไปเพิ่ม Level หนึ่งเลเวลเพิ่มJEMที่ได้ต่อการกดหนึ่งครั้งไปอีกหนึ่ง

#สมาชิก นายสุนิธิ พวงทองทิพย์ ม.4/4 เลขที่ 1 นายศุภฤกษ์ ไมตรีมิตร ม.4/14 เลขที่ 9 นายศักดิพัฒน์ วิเทหะโยธิน ม.4/14 เลขที่ 8
from tkinter import *
from tkinter import ttk
import random

character_pool = ["Chara1","Chara2","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"]
jem=0
level=0
level2=0
click = 0
chara1_click = 0
chara2_click = 0

def gacha():
    global jem, level, level2
    if jem >= 10:
        characters = random.choice(character_pool)
        jem -= 10
        jem_label.config(text=f"JEMS = {jem}")
        if characters == "Chara1":
          btn_extraskill.place(height=35, width=75, x=500, y=80)
          level_up("chara1")
        elif characters == "Chara2":
          btn_extraskill2.place(height=35, width=75, x=500, y=175)
          level_up("chara2")
        else:
            pass
        return characters
    else:
        return "NO JEM"

def level_up(chara_name):
    global level, level2
    if chara_name == "chara1":
      level += 1
      chara1_level_label.config(text=f"Chara1 is level {level}")
    elif chara_name == "chara2":
        level2 += 1
        chara2_level_label.config(text=f"Chara2 is level {level2}")

def btnclick():
  characters = gacha()
  result_label.config(text=f'You have drawn: {characters}')
  jem_label.config(text=f"JEMS = {jem}")
  
def chara1():
  global jem, click, level, chara1_click
  jem += 1 + level
  chara1_click += 1
  if chara1_click % 10 == 0:
    level += 1
    chara1_level_label.config(text=f"Chara1 is level {level}")
  jem_label.config(text=f"JEMS = {jem}")

def chara2():
  global jem, click, level2, chara2_click
  jem += 1 + level2
  chara2_click += 1
  if chara2_click % 10 == 0:
    level2 += 1
    chara2_level_label.config(text=f"Chara2 is level {level2}")
  jem_label.config(text=f"JEMS = {jem}")

def attack():
  global jem, click
  jem += 1
  click += 1
  jem_label.config(text=f"JEMS = {jem}")

def skill():
  global jem, click
  if click >= 5:
    jem += 5
    click = 0
  jem_label.config(text=f"JEMS = {jem}")

frame = Tk() 
frame.title("Untitled Gacha Game") 
ttk.Frame(height=200,width=600).pack() 
title_label = ttk.Label(frame,text="WELCOME TO UNTITLED GACHA GAME") 
title_label.pack(pady=5) 
draw_btn = ttk.Button(frame,text="DRAW 5% Chance",command=btnclick) 
draw_btn.pack() 
result_label = ttk.Label(frame, text="") 
result_label.pack(pady=5) 
jem_label = ttk.Label(frame,text=f"JEMS = {jem}") 
jem_label.pack(pady=5) 
btn_attack=ttk.Button(frame,text="ATTAC",command=attack) 
btn_attack.place(height=30,width=70,x=265,y=65) 
btn_skill=ttk.Button(frame,text="SKIL",command=skill) 
btn_skill.place(height=30,width=70,x=265,y=100) 

btn_extraskill = ttk.Button(frame, text="Chara1", command=chara1)
btn_extraskill2 = ttk.Button(frame, text="Chara2", command=chara2)

chara1_level_label = ttk.Label(frame, text="")
chara1_level_label.place(x=470, y=125)

chara2_level_label = ttk.Label(frame, text="")
chara2_level_label.place(x=470, y=220)

frame.update() 
frame.mainloop()