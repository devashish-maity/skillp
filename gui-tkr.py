from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image


def handle_login():
    email = email_input.get()
    password = password_input.get()

    if email == '1235' and password == 'dfssgw':
        messagebox.showinfo('Yay', 'Login successful')
    else:
        messagebox.showerror('Error', 'Login failed')


root = Tk()
root.title('Login Form')
#root.iconbitmap('favicon.ico')
root.geometry('400x500')
root.configure(bg='lightblue')

pil_img = Image.open('logflipkart.jpg').resize((70, 70))
img = ImageTk.PhotoImage(pil_img)
img_label = Label(root, image=img)
img_label.pack(pady=(10, 10))

text_label = Label(root, text='flipkart', fg='white', bg='#0096DC')
text_label.pack()
text_label.config(font=('verdana', 24))

email_label = Label(root, text='Email', fg='white', bg='#0096DC')
email_label.pack(pady=(20, 5))
email_label.config(font=('verdana', 12))

email_input = Entry(root, width=50)
email_input.pack(ipady=4, pady=(1, 15))

password_label = Label(root, text='Password', fg='white', bg='#0096DC')
password_label.pack(pady=(20, 5))
password_label.config(font=('verdana', 12))

password_input = Entry(root, width=50, show='*')
password_input.pack(ipady=4, pady=(1, 15))

login_btn = Button(root, text='Login', fg='black', bg='white',
                   width=20, height=3, command=handle_login)
login_btn.pack(pady=(10, 20))
login_btn.config(font=('verdana', 12))

root.mainloop()

