
# ChatGPT ашиглан calc.py-ийн үндсэн болон зааг утгын тестүүдийг шалгана.

import pytest
import calc


@pytest.mark.parametrize("score,expected", [
    (0, "F"),
    (59, "F"),
    (60, "D"),
    (69, "D"),
    (70, "C"),
    (79, "C"),
    (80, "B"),
    (89, "B"),
    (90, "A"),
    (100, "A")
])
def test_letter_grade(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize("scores,expected", [
    ([95], 4.0),
    ([95, 85], 3.5),
    ([95, 85, 75, 65, 50], 2.0)
])
def test_gpa(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("gpa,credits,violation,expected", [
    (3.8, 15, False, 100),
    (3.5, 12, False, 70),
    (3.0, 5, False, 50),
    (2.5, 20, False, 0),
    (4.0, 20, True, 0)
])
def test_scholarship(gpa, credits, violation, expected):
    assert calc.scholarship(gpa, credits, violation) == expected


def test_total_score_valid():
    assert calc.total_score(5, 20, 5, 5, 15) == 50


# Coverage-ийн дараах нэмэлт алдааны гэрээний тестүүд.

def test_gpa_empty():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("gpa,credits", [
    (-0.1, 10),
    (4.1, 10),
    (3.5, -1)
])
def test_scholarship_invalid(gpa, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa, credits, False)


@pytest.mark.parametrize("values", [
    (-1, 20, 5, 5, 15),
    (11, 20, 5, 5, 15),
    (5, -1, 5, 5, 15),
    (5, 20, -1, 5, 15),
    (5, 20, 5, 11, 15),
    (5, 20, 5, 5, 31)
])
def test_total_score_invalid(values):
    with pytest.raises(ValueError):
        calc.total_score(*values)


@pytest.mark.xfail(
    strict=True,
    reason="lab 41 оноог calc.py буруу зөвшөөрдөг"
)
def test_total_score_lab_41():
    with pytest.raises(ValueError):
        calc.total_score(5, 41, 5, 5, 15)
