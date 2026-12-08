from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json


# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    #for char in range(nr_letters):
    #  password_list.append(random.choice(letters))

    #for char in range(nr_symbols):
    #  password_list += random.choice(symbols)

    #for char in range(nr_numbers):
    #  password_list += random.choice(numbers)

    password_letters = [random.choice(letters) for i  in range (random.randint(8, 10))]
    password_symbols= [random.choice(symbols) for i  in range (random.randint(2, 4))]
    password_numbers = [random.choice(numbers) for i  in range (random.randint(2, 4))]
    password_list = password_letters + password_symbols + password_numbers

    random.shuffle(password_list)

    password = "".join(password_list)

    password_field.insert(0, password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = website_field.get()
    email = email_field.get()
    password = password_field.get()
    new_data = {
        website: {
            "email": email,
            "password": password
        }
    }

    if len(website) == 0 or  len(password) == 0:
        messagebox.showerror("Error", "Please fill all fields")
    else:
        try:
            with open("data.json", "r") as f:
                #reading
                data = json.load(f)
        except FileNotFoundError:
            json.dump(new_data, f, indent=4)
        else:
            # updating
            data.update(new_data)
            with open("data.json", "w") as f:
                #saving
                json.dump(data, f, indent=4)

        finally:
            website_field.delete(0, END)
            password_field.delete(0, END)

# ---------------------------- SEARCH ------------------------------- #
def search():
    website = website_field.get()
    try:
        with open("data.json", "r") as f:
            # reading
            data = json.load(f)
    except FileNotFoundError:
        messagebox.showerror("Error", "There is no data.")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo("website", f"Email. {email}\nPassword: {password}")
        else:
            messagebox.showerror("Error", "There is no data.")


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(width=200, height=200)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1)

#Label
website_label = Label(text="Website:")
website_label.grid(row=1, column=0)

email_label = Label(text="Email/Usename:")
email_label.grid(row=2, column=0)

password_label = Label(text="Password:")
password_label.grid(row=3, column=0)

#Entry
website_field = Entry(width=44)
website_field.grid(row=1, column=1, columnspan=2)
website_field.focus()

email_field = Entry(width=44)
email_field.grid(row=2, column=1, columnspan=2)
email_field.insert(0, "erika@email.com")

password_field = Entry(width=28)
password_field.grid(row=3, column=1)



#Button
generate_button = Button(text="Generate Password", width=16, font=("Ariel", 8), command=generate_password)
generate_button.grid(row=3, column=2)

add_button = Button(text="Add", width=40, command=save)
add_button.grid(row=4, column=1, columnspan=2)

search_button = Button(text="Search", width=10, font=("Ariel", 8), command=search)
search_button.grid(row=1, column=2)



window.mainloop()