# AI 1 — ChatGPT

- AI: ChatGPT
- Model/version: ChatGPT 6
- Date: 2026-12-15

## Prompt

Би Python хэл дээр бичсэн calc.py файлын автомат тест үүсгэх
лабораторийн ажил хийж байна.

calc.py файлын функцүүдийг уншаад pytest ашиглан тест бич.

Дараах функцүүдийг шалга:
1. letter_grade(score)
2. gpa(scores)
3. scholarship(gpa_val, credits, has_violation)
4. total_score(att, lab, quiz1, quiz2, exam)

Тестүүдэд дараах нөхцөлүүдийг хамруул:
- Энгийн зөв оролтууд
- Хязгаарын утгууд
- Буруу оролтууд
- ValueError үүсэх ёстой нөхцөлүүд
- Функцийн буцаах утгын зөв эсэх

total_score функцийн спецификацийн дагуу:
att 0-10, lab 0-40, quiz1 0-10,
quiz2 0-10, exam 0-30 байх ёстой.

Тестүүдийг pytest ашиглан ажиллуулах боломжтой Python файл хэлбэрээр гарга.
Эх кодыг өөрчлөхгүй. Зөвхөн тест бич.
EOF