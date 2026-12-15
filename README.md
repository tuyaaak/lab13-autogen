# Лаборатори №13 — Automated Test Generation

**Оюутны нэр:** С.Туяацэцэг

**Оюутны код:** B210910804

## 1. Зорилго

Энэ лабораторийн ажлаар Python програмын тестийг автомат аргаар үүсгэх болон өөр өөр тест үүсгэх аргуудын үр дүнг харьцуулан шалгалаа.

Pynguin, Hypothesis болон AI ашиглан тест үүсгэж, тестийн ажиллагаа, Line Coverage, Branch Coverage үзүүлэлтүүдийг хэмжсэн. Мөн Hypothesis ашиглан програмын хязгаарын нөхцөлтэй холбоотой алдааг илрүүлж, туршилтын үр дүнг харьцуулсан.

## 2. Ашигласан орчин

| Хэрэгсэл | Хувилбар |
|---|---|
| Үйлдлийн систем | Linux (WSL2) |
| Python | 3.12.16 |
| uv | 0.13.15 |
| Pynguin | 0.48.0 |
| Hypothesis | 6.170.36 |
| Pytest | 8.4.2 |
| Coverage | 7.18.0 |
| pytest-cov | 7.1.0 |
| Black | 25.12.0 |
| Mutmut | 3.10.0 |
| Git | GitHub |

### Python хувилбарын гаралт

```text
Python 3.12.16
```

### uv хувилбарын гаралт

```text
uv 0.13.15 (x86_64-unknown-linux-gnu)
```

### Python орчны сангууд

Туршилтад ашигласан Python сангуудын хувилбарыг `results/environment.txt` файлд хадгалсан.

| Сан | Хувилбар |
|---|---|
| black | 25.12.0 |
| bytecode | 0.17.0 |
| click | 8.5.1 |
| coverage | 7.18.0 |
| dill | 0.4.1 |
| docstring-parser | 0.18.0 |
| hypothesis | 6.170.36 |
| iniconfig | 2.3.1 |
| jinja2 | 3.1.6 |
| libcst | 1.9.0 |
| linkify-it-py | 2.2.1 |
| markdown-it-py | 4.3.0 |
| markupsafe | 3.0.4 |
| mdit-py-plugins | 0.7.0 |
| mdurl | 0.1.2 |
| multiprocess | 0.70.19 |
| mutmut | 3.10.0 |
| mypy-extensions | 1.2.0 |
| networkx | 3.7 |
| packaging | 26.4 |
| pathspec | 1.1.1 |
| platformdirs | 4.15.1 |
| pluggy | 1.7.0 |
| psutil | 7.2.2 |
| pygments | 2.21.0 |
| pynguin | 0.48.0 |
| pytest | 8.4.2 |
| pytest-cov | 7.1.0 |
| pytokens | 0.4.1 |
| pyyaml | 6.0.5 |
| rich | 14.3.4 |
| rstr | 3.2.2 |
| setproctitle | 1.3.8 |
| setuptools | 80.10.2 |
| simple-parsing | 0.1.9 |
| sortedcontainers | 2.4.0 |
| textual | 8.2.8 |
| toml | 0.10.2 |
| typeshed-client | 2.15.0 |
| typing-extensions | 4.16.0 |

## 3. Төслийн файлууд

Төслийн үндсэн файлууд:

| Файл | Зориулалт |
|---|---|
| `calc.py` | Тест хийх Python эх код |
| `requirements.txt` | Шаардлагатай сангууд |
| `pyproject.toml` | Python төслийн тохиргоо |
| `covpct.py` | Coverage үр дүнг тооцоолох скрипт |
| `.gitignore` | Git-д оруулахгүй файлууд |
| `results/environment.txt` | Python орчин болон сангуудын хувилбар |
| `results/hypothesis-bug.txt` | Hypothesis тестээр илэрсэн алдааны мэдээлэл |
| `results/cov-ai1-before.json` | AI1 тестийн эхний Coverage үр дүн |
| `results/cov-ai1-after.json` | AI1 тестийн сайжруулсан Coverage үр дүн |
| `results/cov-ai2-before.json` | AI2 тестийн эхний Coverage үр дүн |
| `results/cov-ai2-after.json` | AI2 тестийн сайжруулсан Coverage үр дүн |

## A. Pynguin ашиглан автомат тест үүсгэх

Pynguin ашиглан `calc.py` програмын автомат тест үүсгэж, тестийн ажиллагаа болон кодын хамрах хүрээг шалгалаа.

### A1. Туршилтын үр дүн

| Үзүүлэлт | Үр дүн |
|---|---:|
| Passed | 26 |
| XFailed | 1 |
| Line Coverage | 97.4% |
| Branch Coverage | 96.7% |

Pynguin ашигласан туршилтаар 26 тест амжилттай ажиллаж, 1 тест XFailed төлөвтэй гарсан. Кодын Line Coverage 97.4%, Branch Coverage 96.7% байлаа.

## B. Hypothesis ашиглан Property-Based Testing хийх

Hypothesis ашиглан Property-Based Testing хийлээ. Энэ аргаар функцүүдэд олон төрлийн оролтын утга өгч, програмын ажиллагаа болон хязгаарын нөхцөлийг шалгасан.

### B1. Туршилтын үр дүн

| Үзүүлэлт | Үр дүн |
|---|---:|
| Passed | 14 |
| XFailed | 1 |
| Line Coverage | 89.7% |
| Branch Coverage | 86.7% |

### B2. Илэрсэн алдаа

Hypothesis тестийн явцад `calc.py` файлын 64-р мөртэй холбоотой алдаа илэрсэн.

Алдааны оролтын мэдээлэл:

```text
field='lab'
max_value=40
side='above'
gap=1
```

Тестийн үр дүн:

```text
DID NOT RAISE ValueError
```

`lab` утга 40-өөс их буюу 41 болсон үед `ValueError` үүсэх ёстой байсан боловч алдаа үүсээгүй.

Энэ алдааны мэдээллийг `results/hypothesis-bug.txt` файлд хадгалсан.

### B3. Үр дүн

Hypothesis ашигласнаар энгийн тестийн жишээнүүдээр илрүүлэхэд хүндрэлтэй хязгаарын нөхцөлтэй холбоотой алдааг илрүүллээ. Энэ нь Property-Based Testing-ийн ач холбогдлыг харуулсан.

## C. AI ашиглан тест үүсгэх

AI ашиглан хоёр өөр хувилбарын тест үүсгэж, эхний болон сайжруулсан хувилбарын үр дүнг харьцууллаа.

### C1. AI1 тестийн үр дүн

| Үзүүлэлт | Before | After |
|---|---:|---:|
| Line Coverage | 84.6% | 100% |
| Branch Coverage | 80.0% | 100% |

AI1-ийн эхний тестийн Line Coverage 84.6%, Branch Coverage 80% байсан. Тестийг сайжруулсны дараа хоёр үзүүлэлт хоёулаа 100%-д хүрсэн.

### C2. AI2 тестийн үр дүн

| Үзүүлэлт | Before | After |
|---|---:|---:|
| Line Coverage | 100% | 100% |
| Branch Coverage | 100% | 100% |

AI2-ийн эхний хувилбар Line болон Branch Coverage-ийн аль алинд 100%-ийн үзүүлэлттэй байсан. Сайжруулсан хувилбарын дараа үзүүлэлт өөрчлөгдөөгүй.

### C3. Coverage үр дүнг шалгах

AI1 болон AI2 тестийн эхний болон сайжруулсан хувилбарын Coverage мэдээллийг JSON файлаар хадгалж, `covpct.py` скриптээр шалгалаа.

Ажиллуулсан командууд:

```bash
python covpct.py results/cov-ai1-before.json
python covpct.py results/cov-ai1-after.json

python covpct.py results/cov-ai2-before.json
python covpct.py results/cov-ai2-after.json
```

## D. Туршилтын үр дүнгийн харьцуулалт

### D1. Coverage харьцуулалт

| Тестийн арга | Line Coverage | Branch Coverage |
|---|---:|---:|
| Pynguin | 97.4% | 96.7% |
| Hypothesis | 89.7% | 86.7% |
| AI1 Before | 84.6% | 80.0% |
| AI1 After | 100% | 100% |
| AI2 Before | 100% | 100% |
| AI2 After | 100% | 100% |

### D2. Нийт тестийн үр дүн

| Тестийн арга | Passed | XFailed |
|---|---:|---:|
| Pynguin | 26 | 1 |
| Hypothesis | 14 | 1 |
| AI1 | 31 | 1 |
| AI2 | 72 | 4 |
| **Нийт** | **143** | **7** |

Нийт 150 тестээс 143 тест Passed, 7 тест XFailed төлөвтэй гарсан.

### D3. Үр дүнгийн харьцуулалт

Pynguin ашигласан тестүүд 97.4% Line Coverage, 96.7% Branch Coverage үзүүлсэн. Hypothesis-ийн хувьд Coverage арай бага байсан боловч `lab=41` гэсэн хязгаарын утгатай холбоотой алдааг илрүүлсэн.

AI1-ийн эхний хувилбарын Coverage үзүүлэлт сайжруулсны дараа 100%-д хүрсэн. Харин AI2 эхний хувилбараасаа 100%-ийн Coverage үзүүлэлттэй байсан.

Эдгээр туршилтаас тестийн хамрах хүрээг нэмэгдүүлэхээс гадна програмын хязгаарын нөхцөл болон буруу оролтын утгуудыг шалгах нь чухал болохыг харлаа.

## Дүгнэлт

Энэ лабораторийн ажлаар Pynguin, Hypothesis болон AI ашиглан Python програмын тест үүсгэж, үр дүнг харьцуулан шалгалаа. Pynguin ашигласан туршилтаар 26 тест Passed, 1 тест XFailed болж, Line Coverage 97.4%, Branch Coverage 96.7% гарсан. Hypothesis ашиглан 14 тест Passed, 1 тест XFailed болсон бөгөөд `lab=41` үед `ValueError` үүсээгүй алдааг илрүүлсэн. AI1-ийн Coverage үзүүлэлт сайжруулсны дараа 100%-д хүрсэн бол AI2 эхний хувилбараасаа 100%-ийн үзүүлэлттэй байлаа. Нийт туршилтаар 143 тест Passed, 7 тест XFailed болсон. Энэ ажлаар автомат тест үүсгэх аргуудыг ашиглаж, кодын хамрах хүрээг хэмжих болон Property-Based Testing-ийн тусламжтайгаар хязгаарын нөхцөлтэй холбоотой алдааг илрүүлэх дадлага хийлээ.