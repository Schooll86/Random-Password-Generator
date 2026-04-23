import tkinter as tk, random, string, json, os

file="p.json"; hist=[]

def gen():
    l=int(scale.get())
    chars=""
    if v1.get(): chars+=string.ascii_letters
    if v2.get(): chars+=string.digits
    if v3.get(): chars+=string.punctuation
    p="".join(random.choice(chars) for _ in range(l))
    hist.append(p); lb.insert(tk.END,p)

def save(): json.dump(hist,open(file,"w"))

root=tk.Tk()
scale=tk.Scale(root,from_=4,to=20,orient="horizontal"); scale.pack()
v1,v2,v3=tk.IntVar(value=1),tk.IntVar(),tk.IntVar()
tk.Checkbutton(root,text="Буквы",variable=v1).pack()
tk.Checkbutton(root,text="Цифры",variable=v2).pack()
tk.Checkbutton(root,text="Символы",variable=v3).pack()

tk.Button(root,text="Генерировать",command=gen).pack()
lb=tk.Listbox(root); lb.pack()

root.protocol("WM_DELETE_WINDOW",lambda:(save(),root.destroy()))
root.mainloop()
