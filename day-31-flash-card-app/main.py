from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"

current_card = {}
to_learn = {}

# ---------------------------- data folder ------------------------------- #

try:
    data = pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pandas.read_csv("data/french_words.csv")
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")

def next_card():
    global current_card
    current_card = random.choice(to_learn)
    word =  current_card["French"]
    canvas.itemconfig(canvas_image, image=front_image)
    canvas.itemconfig(title, text="French",fill="black")
    canvas.itemconfig(front_word, text=word, fill="black")
    window.after(3000, show_english)

def show_english():
    english_word = current_card["English"]
    canvas.itemconfig(canvas_image, image=back_image)
    canvas.itemconfig(title, text="English", fill="white")
    canvas.itemconfig(front_word, text=english_word, fill="white")

# ---------------------------- save data ------------------------------- #

def is_known():
    to_learn.remove(current_card)
    data = pandas.DataFrame(to_learn)
    data.to_csv("data/words_to_learn.csv", index = False)
    next_card()



# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("French Words")
window.configure(background=BACKGROUND_COLOR)
window.config(padx=50, pady=50)

#back
#canvas = Canvas(width=200, height=200)
#back_image = PhotoImage(file="images/card_back.png")
#canvas.create_image(100, 100, image=back_img)
#canvas.grid(row=0, column=0, columnspan=2)

#front and back
canvas = Canvas(width=800, height=530, background=BACKGROUND_COLOR, highlightthickness=0)
front_image = PhotoImage(file="images/card_front.png")
back_image = PhotoImage(file="images/card_back.png")

canvas_image = canvas.create_image(410, 263, image=front_image)

title = canvas.create_text(410, 130, text="Title", font=("Helvetica", 25))
front_word = canvas.create_text(410, 263, text="Word", font=("Helvetica", 50))
canvas.grid(row=0, column=0, columnspan=2)

#Button
right_image = PhotoImage(file="images/right.png")
right_button = Button(image=right_image, highlightthickness=0, command=is_known)
right_button.grid(row=1, column=1)

wrong_image = PhotoImage(file="images/wrong.png")
wrong_button = Button(image=wrong_image, highlightthickness=0,command=next_card)
wrong_button.grid(row=1, column=0)

next_card()

window.mainloop()



