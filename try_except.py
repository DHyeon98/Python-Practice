from tkinter import *

IVORY = '#FFE4C0'
PINK = '#FFC0CB'
BLUE = '#ADD8E6'
GREEN = '#90EE90'

def click_digit(digit):
    input_entry.insert(END, digit)



window = Tk()
window.title("계산기")
window.resizable(False, False)
window.config(padx=10, pady=10, bg=IVORY)

digits = [
    ['7', '8', '9', '+'],
    ['4', '5', '6', '/'],
    ['1', '2', '3', '-'],
    ['0', '.', '←', '+']
]

input_entry = Entry(window, width=30, font=('나눔바른펜', 20), bg=IVORY, justify='right')
input_entry.focus()
input_entry.grid(row=0, column=0, columnspan=4)




result_label = Label(window, text='test', width=20, font=('나눔바른펜', 30), bg=IVORY)
result_label.grid(row=1, column=0, columnspan=4, pady=15)

# lamda가 뭐임?


for r in range(4):
    for c in range(4):
        digit = digits[r][c]
        button = Button(window, text=digit, width=8, font=('나눔바른펜', 15), bg=PINK, command=lambda x=digit: click_digit(x))
        button.grid(row=r+2, column=c, pady=2)

clear_button = Button(window, text='C', width=17, font=('나눔바른펜', 15, 'bold'), bg=BLUE)
clear_button.grid(row=6, column=0, columnspan=2, pady=5)

cal_button = Button(window, text='=', width=17, font=('나눔바른펜', 15, 'bold'), bg=BLUE)
cal_button.grid(row=6, column=2, columnspan=2, pady=5)



window.mainloop()