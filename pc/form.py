import tkinter as tk
import getpass
import calc


def on_calculate():
    schet = entry_schet.get().strip()
    area_text = entry_area.get().strip()
    people_text = entry_people.get().strip()
    employee = entry_employee.get().strip()

    if schet == '' or area_text == '' or people_text == '':
        result_label.config(text='Ввод не принят')
        return

    try:
        area = float(area_text)
        people = int(people_text)
    except ValueError:
        result_label.config(text='Ввод не принят')
        return

    calc.calculate(schet, area, people, employee)
    if calc.history:
        history_text.set('\n'.join(calc.history))
        result_label.config(text='')
    else:
        history_text.set('История пуста')


def on_clear():
    calc.history.clear()
    history_text.set('История пуста')
    result_label.config(text='')


root = tk.Tk()
root.title('Биллинг дома "Квартплата"')
root.geometry('650x450')

tk.Label(root, text='Биллинг дома "Квартплата"', font=("Arial", 16)).pack(pady=5)

frame = tk.Frame(root)
frame.pack(pady=5)

tk.Label(frame, text='Счёт:').grid(row=0, column=0, sticky='e')
entry_schet = tk.Entry(frame, width=25)
entry_schet.grid(row=0, column=1, pady=2)

tk.Label(frame, text='Площадь:').grid(row=1, column=0, sticky='e')
entry_area = tk.Entry(frame, width=25)
entry_area.grid(row=1, column=1, pady=2)

tk.Label(frame, text='Жильцы:').grid(row=2, column=0, sticky='e')
entry_people = tk.Entry(frame, width=25)
entry_people.grid(row=2, column=1, pady=2)

tk.Label(frame, text='Сотрудник:').grid(row=3, column=0, sticky='e')
entry_employee = tk.Entry(frame, width=25)
entry_employee.grid(row=3, column=1, pady=2)
entry_employee.insert(0, getpass.getuser())

tk.Button(root, text='Рассчитать', command=on_calculate).pack(pady=5)

result_label = tk.Label(root, text='', font=("Arial", 11))
result_label.pack(pady=2)

tk.Label(root, text='История:').pack(pady=(10, 0))
history_text = tk.StringVar()
tk.Label(root, textvariable=history_text, justify='left').pack(pady=5)

tk.Button(root, text='Очистить', command=on_clear).pack(pady=5)

root.mainloop()