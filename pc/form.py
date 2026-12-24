import tkinter as tk
import calc
import qrcode
from PIL import Image, ImageTk


def on_calculate():
    line = entry.get().strip()
    parts = line.split(';')

    if len(parts) != 3:
        result_label.config(text='Ввод не принят')
        return

    schet = parts[0].strip()
    try:
        area = float(parts[1])
        people = int(parts[2])
    except ValueError:
        result_label.config(text='Ввод не принят')
        return

    if schet == '':
        result_label.config(text='Ввод не принят')
        return

    record = calc.calculate(schet, area, people)

    history_text.set('\n'.join(calc.history))
    result_label.config(text=record)


def on_clear():
    calc.history.clear()
    history_text.set('')
    result_label.config(text='')


# --- Передача по QR ---
qr_parts = []
qr_index = 0
qr_timer = None
qr_photo = None
qr_image_label = None
qr_caption_label = None


def show_part(part):
    global qr_photo

    qr = qrcode.QRCode(box_size=6, border=2)
    qr.add_data(part['text'])
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    qr_photo = ImageTk.PhotoImage(img)

    qr_image_label.config(image=qr_photo)
    qr_caption_label.config(text=part['label'])


def next_part():
    global qr_index, qr_timer
    if not qr_parts:
        return

    show_part(qr_parts[qr_index])
    qr_index = (qr_index + 1) % len(qr_parts)

    qr_timer = root.after(2000, next_part)


def on_send():
    global qr_parts, qr_index, qr_timer

    if qr_timer is not None:
        return

    qr_parts = calc.build_parts()
    qr_index = 0
    next_part()


def on_stop():
    global qr_timer
    if qr_timer is not None:
        root.after_cancel(qr_timer)
        qr_timer = None


root = tk.Tk()
root.title('Биллинг дома "Квартплата"')
root.geometry('600x700')

label = tk.Label(root, text='Биллинг дома "Квартплата"', font=("Arial", 16))
label.pack(pady=5)

entry = tk.Entry(root, width=35)
entry.pack(pady=5)
entry.insert(0, '12;50;3')

btn = tk.Button(root, text='Рассчитать', command=on_calculate)
btn.pack(pady=5)

result_label = tk.Label(root, text='', font=("Arial", 11))
result_label.pack(pady=5)

tk.Label(root, text='История:').pack(pady=(10, 0))
history_text = tk.StringVar()
history_label = tk.Label(root, textvariable=history_text, justify='left', anchor='w')
history_label.pack(pady=5, padx=10, fill='x')

btn_clear = tk.Button(root, text='Очистить', command=on_clear)
btn_clear.pack(pady=5)

# Кнопки передачи
btn_send = tk.Button(root, text='Передать на телефон', command=on_send)
btn_send.pack(pady=5)

btn_stop = tk.Button(root, text='Остановить', command=on_stop)
btn_stop.pack(pady=5)

# Место для QR
qr_image_label = tk.Label(root)
qr_image_label.pack(pady=10)

qr_caption_label = tk.Label(root, text='', font=("Arial", 14, "bold"))
qr_caption_label.pack(pady=5)

root.mainloop()