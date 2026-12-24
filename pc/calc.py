import datetime
from rates import RATE_AREA, RATE_PEOPLE

JOURNAL_FILE = 'journal.txt'

history = []


def make_result(area, people):
    total = area * RATE_AREA + people * RATE_PEOPLE
    if total == int(total):
        total = int(total)
    return f'Начисление по лицевому счёту: {total}'


def add_to_history(schet, area, people, employee, phrase):
    now = datetime.datetime.now().strftime('%H:%M:%S')
    record = f'{now} {employee}, ЛС-{schet}, {area}, {people} — {phrase}'
    if len(employee.replace(" ",''))==0:record=f'{now}  ЛС-{schet}, {area}, {people} — {phrase}'
    history.append(record)
    return record


def write_journal(record):
    with open(JOURNAL_FILE, 'a', encoding='utf-8') as f:
        f.write(record + '\n')


def calculate(schet, area, people, employee):
    phrase = make_result(area, people)
    record = add_to_history(schet, area, people, employee, phrase)
    write_journal(record)
    return record