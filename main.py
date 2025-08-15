from tkinter import *
from tkinter import messagebox
from PIL import ImageTk  # only if you have jpg image else not required

def login():
    if usernameEntry.get() == '' or passwordEntry.get() == '':
        messagebox.showerror('Error', 'Fields cannot be empty')
    elif usernameEntry.get() == 'Saqib' and passwordEntry.get() == '1234':
        messagebox.showinfo('success', 'Welcome')
        import sms
        saqib.destroy()
    else:
        messagebox.showerror('Error', 'Please enter correct credentials')

saqib = Tk()
saqib.geometry('1280x700+0+0')
saqib.title('Login System of Student Management System')
saqib.resizable(False, False)

try:
    backgroundImage = ImageTk.PhotoImage(file='bg.png')
    bgLabel = Label(saqib, image=backgroundImage)
    bgLabel.place(x=0, y=0)
except:
    # Fallback if image not found
    bgLabel = Label(saqib, bg='lightblue')
    bgLabel.place(x=0, y=0, relwidth=1, relheight=1)

loginFrame = Frame(saqib, bg='white')
loginFrame.place(x=400, y=150)

# Logo image (you can add your own image file)
try:
    logoImage = PhotoImage(file='profile.png')
    logoLabel = Label(loginFrame, image=logoImage)
    logoLabel.grid(row=0, column=0, columnspan=2, pady=10)
except:
    # Fallback if image not found
    logoLabel = Label(loginFrame, text='SMS', font=('times new roman', 30, 'bold'), bg='white')
    logoLabel.grid(row=0, column=0, columnspan=2, pady=10)

# Username section
usernameLabel = Label(loginFrame, text='Username', font=('times new roman', 20, 'bold'), bg='white')
usernameLabel.grid(row=1, column=0, pady=20, padx=20)

usernameEntry = Entry(loginFrame, font=('times new roman', 20, 'bold'), bd=5, fg='royalblue')
usernameEntry.grid(row=1, column=1, pady=10, padx=20)

# Password section
passwordLabel = Label(loginFrame, text='Password', font=('times new roman', 20, 'bold'), bg='white')
passwordLabel.grid(row=2, column=0, pady=20, padx=20)

passwordEntry = Entry(loginFrame, font=('times new roman', 20, 'bold'), bd=5, fg='royalblue', show='*')
passwordEntry.grid(row=2, column=1, pady=10, padx=20)

# Login button
loginButton = Button(loginFrame, text='Login', font=('times new roman', 14, 'bold'), width=15,
                     fg='white', bg='cornflowerblue', activebackground='cornflowerblue',
                     activeforeground='white', cursor='hand2', command=login)
loginButton.grid(row=3, column=1, pady=10)

saqib.mainloop()