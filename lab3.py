# типові частоти букв в англійській мові (в Інтернеті )
ENG = {
    'A': 8.17, 'B': 1.49, 'C': 2.78, 'D': 4.25, 'E': 12.70, 'F': 2.23,
    'G': 2.02, 'H': 6.09, 'I': 6.97, 'J': 0.15, 'K': 0.77, 'L': 4.03,
    'M': 2.41, 'N': 6.75, 'O': 7.51, 'P': 1.93, 'Q': 0.10, 'R': 5.99,
    'S': 6.33, 'T': 9.06, 'U': 2.76, 'V': 0.98, 'W': 2.36, 'X': 0.15,
    'Y': 1.97, 'Z': 0.07,
}

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# зсуваю текст назад на shift... чіпаю тільки букви, регістр зберігаю
def shift_text(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            upper = ch.upper()
            pos = (ALPHABET.index(upper) - shift) % 26
            new = ALPHABET[pos]
            # якщо буква була маленька то робимо маленьку назад
            if ch.islower():
                new = new.lower()
            result += new
        else:
            result += ch  # пробіли цифри розділові лишаю як є
    return result


# оцінка наскільки частоти букв у тексті схожі на англійські
# по критерію хі-квадрат, відповідно чим менше, тим більше схоже на нормальний текст
def score(text):
    # рахую скільки яких букв
    counts = {c: 0 for c in ALPHABET}
    total = 0
    for ch in text:
        if ch.isalpha():
            counts[ch.upper()] += 1
            total += 1

    if total == 0:
        return 10 ** 9  # якщо букв нема... дуже погано

    s = 0.0
    for c in ALPHABET:
        expected = ENG[c] / 100 * total  # скільки таких букв мало б бути
        diff = counts[c] - expected
        s += diff * diff / expected
    return s


message = input()

# пробую всі зсуви від 0 до 25 і шукаю той, де score найменший
best_shift = 0
best_score = None
for shift in range(26):
    candidate = shift_text(message, shift)
    sc = score(candidate)
    if best_score is None or sc < best_score:
        best_score = sc
        best_shift = shift

# виводжу розшифрований текст з найкращим зсувом
print(shift_text(message, best_shift))
