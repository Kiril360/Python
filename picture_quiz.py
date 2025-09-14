from customtkinter import *
from PIL import Image, ImageTk
from  time import *
window=CTk()
window.geometry("700x700")
window.title("Вгадай картинку")
window.configure(fg_color="lightyellow")
start_time=time()
images_files=['Big-Ben.png','burj_khalifa.png','Eiffel_tower.png','koliseu.png','motherland.png','piza-bashnia.png',
             'Statue_of_Liberty.png']
image_pixel=['Big-Ben1.png','burj_khalifa1.png','Eiffel_tower1.png','koliseu1.png','motherland1.png','piza-bashnia1.png',
             'Statue_of_Liberty1.png']

option_list=[
    ['Біг-Бен','Бурдж-Халіфа','Хотинська фортеця'],
    ['Бурдж-Халіфа','Шанхайська вежа','Пізанська вежа'],
    ['Ейфелева вежа','Тадж-Махал','Палац Потоцьких'],
    ['Білий дім','Колізей','Золоті ворота'],
    ['Статуя свободи','Статуя Давида','Батьківщина мати'],
    ['Острозький замок','Пізанська вежа','Вежа Дракона'],
    ['Статуя Зевса','Статуя свободи','Статуя Будди'],
]
answers=['Біг-Бен','Бурдж-Халіфа','Ейфелева вежа','Колізей','Батьківщина мати','Пізанська вежа','Статуя свободи']
current_index=0
photo_pixel=None
photo_original=None
image_label=CTkLabel(window,text="")
image_label.pack(pady=10)

def question():
    global photo_pixel, photo_original
    original_img = Image.open(images_files[current_index])
    original_img = original_img.resize((500, 400))

    pixel_img = Image.open(image_pixel[current_index])
    pixel_img = pixel_img.resize((500, 400))

    photo_original = ImageTk.PhotoImage(original_img)
    photo_pixel = ImageTk.PhotoImage(pixel_img)

    image_label.configure(image=photo_pixel)

    button1.configure(text=option_list[current_index][0], fg_color="lightblue")
    button2.configure(text=option_list[current_index][1], fg_color="lightblue")
    button3.configure(text=option_list[current_index][2], fg_color="lightblue")
    
    image_label.configure(text="")
    next_button.place_forget()

def check_answer(select):
    global current_index
    if select == answers[current_index]:
        result_label.configure(text="Правильно",fg_color="green")
        image_label.configure(image=photo_original)
        next_button.place(x=290,y=410) 
    else:
        result_label.configure(text="Неравильно",fg_color="red")

def check_button1():
    check_answer(option_list[current_index][0])

def check_button2():
    check_answer(option_list[current_index][1])

def check_button3():
    check_answer(option_list[current_index][2])

def next_question():
    global current_index
    current_index+=1
    if current_index < len(images_files):
        question()
    else:
        second=int(time()-start_time)
        result_label.configure(text="Вікторина завершена!")
        label_time.configure(text=f"Ви витратили на вікторину:{second} секунд")
        button1.place_forget()
        button2.place_forget()
        button3.place_forget()
        image_label.configure(image="")
        next_button.place_forget()
button1=CTkButton(window,width=130,height=70,fg_color="lightblue",text_color="black",command=check_button1)
button1.place(x=100,y=500)

button2=CTkButton(window,width=130,height=70,fg_color="lightblue",text_color="black",command=check_button2)
button2.place(x=285,y=500)

button3=CTkButton(window,width=130,height=70,fg_color="lightblue",text_color="black",command=check_button3)
button3.place(x=470,y=500)

next_button=CTkButton(window,width=120,height=60,text="Далі",text_color="black",command=next_question)
next_button.pack_forget()
label_time=CTkLabel(window,text="",font=("Arial",20))
label_time.place(x=20,y=140)

result_label=CTkLabel(window,text="",font=("Arial",17))
result_label.pack(pady=10)
question()
window.mainloop()