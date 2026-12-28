import tkinter as tk
from PIL import Image, ImageTk
from tkinter import messagebox

def handle_login():
    email=email_label.get()
    password_input=password.get()

    if email=="arpan@gmail.com" and password_input=="1234":
        messagebox.showinfo("success","Login success")
    else:
        messagebox.showerror("error!","Incorrect username or password")  

def clear_email(event):
    if email_label.get()=='Enter your email':
        email_label.delete(0,tk.END)
    elif email_label.get()=="":
        email_label.insert(0,"Enter your email")   

def clear_password(event):
    if password.get()=="Password":
        password.delete(0,tk.END)
    elif password.get()=="":
        password.insert(0,"Password")    

root=tk.Tk()
root.title("Flipcart Login page")
root.config(bg="#1F74BA")
root.geometry("390x500")
root.minsize(390,500)
root.maxsize(390,500)
root.iconbitmap("C:\\Users\\Lenovo\\OneDrive\\Desktop\\flipcart logo.png")

img=Image.open("C:\\Users\\Lenovo\\OneDrive\\Desktop\\flipcart logo.png")
resized_img=img.resize((50,50))
photo=ImageTk.PhotoImage(resized_img)
photo_label=tk.Label(root,image=photo,bg="#1f74ba")
photo_label.pack(padx=10,pady=(100,0))

text=tk.Label(root,text="Flipcart",font=("verdana",12),bg="#1f74ba",fg="white")
text.pack()

email_label=tk.Entry(root,font=("Times new roman",10),bg="white",fg="black",width=30)
email_label.insert(0,"Enter your email")
email_label.bind("<FocusIn>",clear_email)
email_label.bind("<FocusOut>",clear_email)
email_label.pack(pady=(30,0),anchor="center")

password=tk.Entry(root,font=("Times new roman",10),bg="white",fg="black",width=25)
password.insert(0,"Password")
password.bind("<FocusIn>",clear_password)
password.bind("<FocusOut>",clear_password)
password.pack(anchor="w",pady=(2,0),padx=(103,0))


login_button=tk.Button(root,text="Click to login",font=("Times new roman",12),fg="black",bg="white",command=handle_login)
login_button.pack(pady=(30,0),padx=(0,0),ipady=0)
root.mainloop()