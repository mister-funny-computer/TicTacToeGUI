import tkinter as tk

window = tk.Tk()
window.title("Крестики нолики")
window.geometry("300x300")
window.resizable(False, False)

area = []
turn = 1

def push(button):
    global turn
    print(turn)
    if turn % 2 == 0:
        print("Сейчас ход нолики")
    else:
        print("Сейчас ход крестики")
    button["text"] = "*"
    turn += 1

for row in range(3):
    area.append([])
    for cell in range(3):
        debug_text = f"Строка: {row + 1} \nКолонка: {cell + 1}"
        button = tk.Button(window, text = "", width = 13, height = 6)
        area[row].append(button)
        area[row][cell].place(x = 100 * cell, y = 100 * row)
        area[row][cell]["command"] = lambda selected_button = button: push(selected_button)



print(area)

window.mainloop()