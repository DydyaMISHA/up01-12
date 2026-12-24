RATE_AREA = 42
RATE_PEOPLE = 180

JOURNAL_FILE = 'journal.txt'

history = []


def make_result(schet, area, people):
    total = area * RATE_AREA + people * RATE_PEOPLE
    if total == int(total):
        total = int(total)
    return f'Начисление по лицевому счёту: {total}'


def add_to_history(schet, area, people, phrase):
    record = f'ЛС-{schet}, {area}, {people} — {phrase}'
    history.append(record)
    return record


def write_journal(record):
    with open(JOURNAL_FILE, 'a', encoding='utf-8') as f:
        f.write(record + '\n')


def calculate(schet, area, people):
    phrase = make_result(schet, area, people)
    record = add_to_history(schet, area, people, phrase)
    write_journal(record)
    return record


def read_journal():
    try:
        with open(JOURNAL_FILE, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []


def build_parts():
    """Собирает куски для передачи: начало, куски, конец."""
    pieces = []

    for record in history:
        pieces.append(record)

    for line in read_journal():
        pieces.append(line)

    total = len(pieces)
    parts = []

    # Начало
    parts.append({
        'type': 'begin',
        'text': f'НАЧАЛО;{total}',
        'label': 'Начало'
    })

    # Куски
    for i, piece in enumerate(pieces, start=1):
        parts.append({
            'type': 'piece',
            'text': f'КУСОК;{i};{total};{piece}',
            'label': f'Кусок {i} из {total}'
        })

    # Конец
    parts.append({
        'type': 'end',
        'text': 'КОНЕЦ',
        'label': 'Конец'
    })

    return parts