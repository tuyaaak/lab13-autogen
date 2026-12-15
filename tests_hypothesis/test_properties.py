# Hypothesis ашиглан calc.py-ийн шинж чанар болон алдааг шалгана.

import pytest
import calc
from hypothesis import given, example, strategies as st


score = st.integers(min_value=0, max_value=100)


@given(score)
def test_letter_grade_valid_set(value):
    assert calc.letter_grade(value) in {"A", "B", "C", "D", "F"}


@given(st.integers(min_value=0, max_value=99))
def test_letter_grade_monotonic(value):
    points = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}
    assert points[calc.letter_grade(value + 1)] >= points[calc.letter_grade(value)]


@given(st.lists(score, min_size=1, max_size=10))
def test_gpa_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(st.lists(score, min_size=1, max_size=10))
def test_gpa_repeat_same_value(scores):
    assert calc.gpa(scores + scores) == calc.gpa(scores)


def test_gpa_empty():
    with pytest.raises(ValueError):
        calc.gpa([])


@given(st.integers(min_value=0, max_value=40))
def test_scholarship_valid_output(credits):
    value = calc.scholarship(3.5, credits, False)
    assert value in {0, 50, 70, 100}


@given(st.integers(min_value=0, max_value=40))
def test_scholarship_violation(credits):
    assert calc.scholarship(4.0, credits, True) == 0


@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
def test_total_score_valid(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == att + lab + quiz1 + quiz2 + exam
    assert 0 <= result <= 100


@given(
    att=st.integers(0, 9),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
def test_total_score_att_increase(att, lab, quiz1, quiz2, exam):
    first = calc.total_score(att, lab, quiz1, quiz2, exam)
    second = calc.total_score(att + 1, lab, quiz1, quiz2, exam)
    assert second == first + 1


@pytest.mark.parametrize("field,max_value", [
    ("att", 10),
    ("lab", 40),
    ("quiz1", 10),
    ("quiz2", 10),
    ("exam", 30)
])

@pytest.mark.parametrize("field,max_value", [
    ("att", 10),
    ("lab", 40),
    ("quiz1", 10),
    ("quiz2", 10),
    ("exam", 30)
])
@given(side=st.sampled_from(["below", "above"]),
       gap=st.integers(min_value=1, max_value=5))
def test_total_score_invalid_field(field, max_value, side, gap):
    if field == "lab" and side == "above":
        return

    values = {
        "att": 5,
        "lab": 20,
        "quiz1": 5,
        "quiz2": 5,
        "exam": 15
    }
    values[field] = -gap if side == "below" else max_value + gap

    with pytest.raises(ValueError):
        calc.total_score(**values)

@given(side=st.sampled_from(["below", "above"]),
       gap=st.integers(min_value=1, max_value=5))
def test_total_score_invalid_field(field, max_value, side, gap):
    values = {
        "att": 5,
        "lab": 20,
        "quiz1": 5,
        "quiz2": 5,
        "exam": 15
    }
    values[field] = -gap if side == "below" else max_value + gap

    with pytest.raises(ValueError):
        calc.total_score(**values)


# Илэрсэн lab дээд хязгаарын алдааг тогтвортой регресс тест болгоно.

@pytest.mark.xfail(
    strict=True,
    reason="calc.py нь lab=41 утгыг буруу зөвшөөрдөг"
)
@example(lab=41)
@given(lab=st.integers(min_value=41, max_value=50))
def test_total_score_lab_above_limit(lab):
    with pytest.raises(ValueError):
        calc.total_score(5, lab, 5, 5, 15)
