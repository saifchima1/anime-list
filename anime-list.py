import tkinter as tk 
import json
import os
domain =r"https://witanime.you/episode"
pics = os.path.abspath(r"./media")
datafile = os.path.abspath(r"./data.json")

with open(datafile,'r') as file:
    data =  json.load(file)

root = tk.Tk()
root.title("anime-list")

root.geometry("500x500")
title = tk.Label(root, text="anime-list",font=('Arial',18))
class ListTemplate:
    def __init__(self,anime):
        self.anime = anime
        self.creatbutton()
    def creatbutton(self):
        self.button = tk.Button(root, text=self.anime,font=('Arial',18))
button = ListTemplate("naruto")
title.pack()
button.button.pack()

add = tk.Button(root, text="+",font=('Arial',30))
add.pack()
root.mainloop()
