import tkinter as tk
from tkinter import messagebox,ttk,filedialog
import os

 
 
root = tk.Tk()
 
root.geometry("420x420")
tk.Label(root, text="Editor")
 
txt = tk.Text(root, height=20, width=50)
txt.grid(row=8, columnspan=4, sticky="new")

status_bar = tk.Label(root, text="Ready", anchor="w")
status_bar.grid(row=9, columnspan=4, sticky="ew")
root.columnconfigure(0, weight=1)
root.rowconfigure(8, weight=1)



def open_file():
    file_path = filedialog.askopenfilename(title="Open Text File", initialdir="/", filetypes=(("Text File","*.txt"),("CSV","*.csv")))
    print(file_path)
    try:
        with open(file_path, "r") as f:
           content = f.read()
           txt.insert("1.0",content)

        status_bar.config(text=f"File opened: {os.path.basename(file_path)}")
    except Exception as e:
       print(e)
    save_path = filedialog.asksaveasfilename(title="Save File As", defaultextension=".txt", filetypes=(("Text File","*.txt"),("CSV","*.csv")))
    with open(save_path, "w") as f:
        f.write(txt.get("1.0",tk.END))
 
def exco():
    root.destroy()
 
def save_file():
    file_path = filedialog.asksaveasfilename(title="Save Text File",defaultextension=".txt", initialdir="/", filetypes=(("Text File", "*.txt"),("CSV","*.csv")))
    if file_path:
        try:
            with open(file_path, "w") as f:
                f.write(txt.get("1.0", tk.END))
            status_bar.config(text=f"File saved successfully: {os.path.basename(file_path)}")
        except Exception as e:
            print(e)

def new_file():
    file_path = filedialog.asksaveasfilename(title="Create New File", defaultextension=".txt", filetypes=(("Text File", "*.txt"),("CSV", "*.csv")))

    if file_path:
        try:
            with open(file_path, "w") as f:
                f.write("")

            txt.delete("1.0", tk.END)
            status_bar.config(text=f"New File made: {os.path.basename(file_path)}")

        except Exception as e:
            print(e)


def show_about():
    messagebox.showinfo(title="About this Editor", message="This is my first Editor for '.txt' and '.csv' files\n\n"
                        "Version: 1.0.0\n"
                        "Author: Mirko Krull\n\n"
                        "2026 All rights reserved")


 
menu_bar = tk.Menu(root)


 
filemenu = tk.Menu(menu_bar, tearoff=0)
 
filemenu.add_command(label="New", command=new_file)
filemenu.add_separator()
filemenu.add_command(label="Open", command=open_file)
filemenu.add_command(label="Save", command=save_file)
filemenu.add_separator()
filemenu.add_command(label="Exit", command=exco)
 
menu_bar.add_cascade(label="File", menu= filemenu)
help_bar = tk.Menu(menu_bar, tearoff=0)
help_bar.add_command(label="About", command=show_about)
menu_bar.add_cascade(label="Help", menu=help_bar,)
root.config(menu=menu_bar)
 
root.mainloop()