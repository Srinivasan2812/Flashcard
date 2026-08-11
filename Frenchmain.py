BACKGROUND_COLOR = "#B1DDC6"
from tkinter import *
import pandas
import random
current_card={}
try:
    data=pandas.read_csv("data/french_words_to_learn.csv")
except FileNotFoundError:
    original_data=pandas.read_csv("data/french_words.csv")
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn=data.to_dict(orient="records")
#.............to show card..............#
def show_card():
    global current_card,flip_timer
    window.after_cancel(flip_timer)
    current_card=random.choice(to_learn)
    card_canvas.itemconfig(card_title, text="French",fill="black")
    card_canvas.itemconfig(card_content,text=current_card["French"],fill="black")
    card_canvas.itemconfig(card_image,image=card_front_image)
    flip_timer=window.after(3000, func=flip_card)
#..............to flip the card..............#
def flip_card():
    card_canvas.itemconfig(card_image,image=card_back_image)
    card_canvas.itemconfig(card_title,text="English",fill="white")
    card_canvas.itemconfig(card_content,text=current_card["English"],fill="white")
#..............to store the known word card...........#
def known_card():
    to_learn.remove(current_card)
    unknown_word=pandas.DataFrame(to_learn)
    unknown_word.to_csv("data/french_words_to_learn.csv",index=False)
    show_card()



#........................UI.......................#
window=Tk()
window.title("Flash card")
window.config(bg=BACKGROUND_COLOR,padx=50,pady=50)

flip_timer=window.after(3000, func=flip_card)
right_image=PhotoImage(file="images/right.png")
wrong_image=PhotoImage(file="images/wrong.png")
card_back_image=PhotoImage(file="images/card_back.png")


card_canvas=Canvas(width=800,height=526,highlightthickness=0)
card_front_image=PhotoImage(file="images/card_front.png")
card_image=card_canvas.create_image(400,263,image=card_front_image)
card_title=card_canvas.create_text(400,140,text="Title",font=("Ariel",40,"italic"))
card_content=card_canvas.create_text(400,300,text="Content",font=("Ariel",40,"bold"))
card_canvas.config(bg=BACKGROUND_COLOR)
card_canvas.grid(row=0,column=0,columnspan=2)

known_button=Button(image=right_image, highlightthickness=0, command=known_card)
known_button.grid(row=1,column=1)

unknown_button=Button(image=wrong_image, highlightthickness=0, command=show_card)
unknown_button.grid(row=1,column=0)

show_card()





window.mainloop()