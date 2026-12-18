# AI 2 — Gemini

- AI: Google Gemini
- Model/version: Gemini 3.5 Flash-Lite
- Date: 2026-12-15

## Prompt

Би Python хэл дээрх calc.py програмд pytest ашиглан
автомат тест бичих гэж байна.

Файлын дараах функцүүдэд тест үүсгэ:
- letter_grade
- gpa
- scholarship
- total_score

Тестүүдэд:
1. Зөв оролтын утгууд
2. Заагийн утгууд
3. Буруу оролтын утгууд
4. ValueError-ийн нөхцөл
5. Буцаах утгын зөв байдал

зэргийг шалга.

total_score функцийн зөвшөөрөгдөх хязгаар:
- att: 0-10
- lab: 0-40
- quiz1: 0-10
- quiz2: 0-10
- exam: 0-30

Ялангуяа lab-ийн 40-өөс их утгуудыг шалга.
Буруу оролтод ValueError үүсэж байгаа эсэхийг pytest.raises ашиглан шалга.

Тестүүдийг тусдаа Python файлд бич.
calc.py эх кодыг өөрчилж болохгүй.
EOF