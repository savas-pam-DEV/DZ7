text = input('Введіть текст: ')

count = 0

for ch in text:
    if ch == '.' or ch == '!' or ch == '?':
        count += 1

print('Кількість речень:', count)



s = input('Введіть рядок: ')

s = s.lower()
s = s.replace(' ', '')

rev = ''

for i in range(len(s) - 1, -1, -1):
    rev += s[i]

if s == rev:
    print('Паліндром')
else:
    print('Не паліндром')



text = input('Введіть текст: ')

reserved = ['for', 'while', 'if', 'else', 'break', 'continue']

words = text.split()

for i in range(len(words)):
    for r in reserved:
        if words[i].lower() == r:
            words[i] = words[i].upper()

result = ''

for w in words:
    result += w + ' '

print(result)



s = input('Введіть рядок: ')
c1 = input('Перший символ: ')
c2 = input('Другий символ: ')

i1 = s.find(c1)
i2 = s.find(c2)

if i1 != -1 and i2 != -1 and i2 > i1:
    left = ''
    right = ''

    for i in range(i1):
        left += s[i]

    for i in range(i2 + 1, len(s)):
        right += s[i]

    s = left + right

print(s)



text = input('Введіть текст: ')
bad = input('Введіть символи: ')

words = text.split()

result = []

for w in words:
    delete_word = False

    for c in bad:
        if c in w:
            delete_word = True

    if delete_word == False:
        result.append(w)

out = ''

for w in result:
    out += w + ' '

print(out)



text = input('Введіть текст: ')

words = text.split()

rev_words = []

for i in range(len(words) - 1, -1, -1):
    rev_words.append(words[i])

out = ''

for w in rev_words:
    out += w + ' '

print(out)
