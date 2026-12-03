import tkinter as tk

window = tk.Tk()
window.title("Крестики нолики")
window.geometry("300x300")
window.resizable(False, False)

area = []

for row in range(3):
    area.append([])
    for cell in range(3):
        button = tk.Button(window, text = f"Строка: {row + 1} \nКолонка: {cell + 1}", width = 13, height = 6)
        area[row].append(button)
        area[row][cell].place(x = 100 * cell, y = 100 * row)



print(area)

window.mainloop()