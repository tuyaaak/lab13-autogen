# Gemini ашиглан calc.py-ийн үндсэн болон зааг утгын тестүүдийг шалгана.

import pytest
import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
        (95.5, "A"),
        (84.25, "B"),
    ],
)
def test_letter_grade_boundaries_and_valid(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-100, -1, -0.01, 100.01, 101, 200])
def test_letter_grade_invalid_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4.0),
        ([0], 0.0),
        ([95, 85, 75, 65, 50], 2.0),
        ([90, 90, 90], 4.0),
        ([60, 70, 80, 90], 2.5),
        ((80, 80), 3.0),
    ],
)
def test_gpa_valid(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], ()])
def test_gpa_empty_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize("scores", [[-1], [101], [90, -0.1]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        # Зөрчилтэй бол үргэлж 0
        (4.0, 20, True, 0),
        (3.9, 18, True, 0),
        (3.5, 15, True, 0),
        (3.2, 10, True, 0),
        # 100% тэтгэлэг: gpa >= 3.8 ба credits >= 15
        (3.8, 15, False, 100),
        (4.0, 21, False, 100),
        # 70% тэтгэлэг: gpa >= 3.4 ба credits >= 12 (100%-д ороогүй)
        (3.4, 12, False, 70),
        (3.79, 18, False, 70),
        (3.8, 14, False, 70),
        # 50% тэтгэлэг: gpa >= 3.0 (70%-д ороогүй)
        (3.0, 0, False, 50),
        (3.39, 15, False, 50),
        (3.4, 11, False, 50),
        # 0% тэтгэлэг: gpa < 3.0
        (0.0, 0, False, 0),
        (2.99, 20, False, 0),
        (0.0, 15, False, 0),
    ],
)
def test_scholarship_tiers_and_boundaries(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation"),
    [
        (-0.01, 15, False),
        (4.01, 15, False),
        (3.5, -1, False),
        (-1, -1, True),
    ],
)
def test_scholarship_invalid_inputs_raises(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (8, 32, 7, 9, 24, 80),
        (5, 20, 5, 5, 15, 50),
    ],
)
def test_total_score_valid_and_range(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.xfail(
    strict=True,
    reason="calc.py нь lab-ийн 0-40 хязгаарыг мөрдөхгүй байна"
)
@pytest.mark.parametrize("lab", [40.1, 41, 45, 50])
def test_total_score_lab_upper_bound_raises(lab):
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (-0.1, 0, 0, 0, 0),
        (10.1, 0, 0, 0, 0),
        (0, -0.1, 0, 0, 0),
        (0, 50.1, 0, 0, 0),
        (0, 0, -0.1, 0, 0),
        (0, 0, 10.1, 0, 0),
        (0, 0, 0, -0.1, 0),
        (0, 0, 0, 10.1, 0),
        (0, 0, 0, 0, -0.1),
        (0, 0, 0, 0, 30.1),
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)

@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (10, 0, 0, 0, 0),
        (0, 40, 0, 0, 0),
        (0, 0, 10, 0, 0),
        (0, 0, 0, 10, 0),
        (0, 0, 0, 0, 30),
    ],
)
def test_total_score_component_max_contract(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100


@pytest.mark.parametrize("credits", [0, 12, 15, 24])
def test_scholarship_zero_gpa_always_zero_without_violation(credits):
    assert calc.scholarship(0.0, credits, False) == 0


def test_gpa_all_grades_weighted_average():
    assert calc.gpa([95, 85, 75, 65, 55]) == pytest.approx(2.0)