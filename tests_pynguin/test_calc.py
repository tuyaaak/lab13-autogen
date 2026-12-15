#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


@pytest.mark.xfail(strict=True)
def test_0():
    calc_.gpa(scores=complex(2184.504, -406.0))


def test_1():
    var_0 = calc_.scholarship(gpa_val=False, credits=31, has_violation=0)
    assert var_0 == 0


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=set())


def test_3():
    var_0 = -2500.1898764354464
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=[var_0, var_0], quiz1=var_0, quiz2=var_0, exam=var_0
        )


def test_4():
    var_0 = True
    var_124 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_124 == 5
    var_128 = calc_.scholarship(gpa_val=3.8, credits=var_0, has_violation=())
    assert var_128 == 50
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=var_124, credits=var_124, has_violation=complex(-4291.68124, 1384.0)
        )


def test_5():
    var_0 = calc_.scholarship(gpa_val=False, credits=31, has_violation=0)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\xd0\xa0\x8da\x10\x95\x04M[\xdd\x9b")


def test_6():
    var_0 = False
    var_102 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_102 == 0


def test_7():
    var_0 = calc_.gpa(scores=b" ,")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_0)


def test_8():
    var_0 = calc_.scholarship(gpa_val=False, credits=31, has_violation=0)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=12, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0)


def test_9():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"`\xc4\x88\xd6\xf5\xb9t\x85\x02v\xefl")


def test_10():
    var_0 = True
    var_133 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_133 == 5
    var_134 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_133)
    assert var_134 == 0
    var_135 = calc_.scholarship(gpa_val=3, credits=var_133, has_violation=var_134)
    assert var_135 == 50


def test_11():
    var_0 = True
    var_129 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_129 == 5
    var_134 = calc_.scholarship(gpa_val=3.8, credits=var_0, has_violation=())
    assert var_134 == 50
    var_140 = lambda *args, **kwargs: "]LM5@fCN"
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-3613.59, credits=var_140, has_violation=None)


def test_12():
    var_0 = True
    var_129 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_129 == 5
    var_134 = calc_.scholarship(gpa_val=3.8, credits=var_0, has_violation=())
    assert var_134 == 50
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1420.78)


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"I\xfb\x86\x9fB\xa3\x94.\x8f\x9b\xcb#\x1e\xdc ")


def test_14():
    var_0 = False
    var_129 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_129 == 0
    var_134 = calc_.scholarship(gpa_val=3.8, credits=var_0, has_violation=())
    assert var_134 == 50
    calc_.scholarship(gpa_val=3.8, credits=var_0, has_violation=())
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_129, credits=-623, has_violation=var_0)


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"<\xb9\x104&\xf6\xcd\xe8")


def test_16():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True, lab=496.93, quiz1="kx\tuCloQi~#<NS", quiz2=80, exam=abs
        )


def test_17():
    var_0 = calc_.scholarship(gpa_val=False, credits=31, has_violation=0)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"W\xf0\x07*@\xd7\xc5\xc6\x8f\xd2\x08")


def test_18():
    var_0 = calc_.scholarship(gpa_val=False, credits=31, has_violation=0)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=-1502.64, quiz1=var_0, quiz2=var_0, exam=())


def test_19():
    var_0 = calc_.scholarship(gpa_val=False, credits=31, has_violation=0)
    assert var_0 == 0
    var_95 = lambda *args, **kwargs: -630
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=var_0,
            quiz1=2475,
            quiz2=var_95,
            exam=b"\xba\x1a\xd3\x13\x0bz\x9d\x8d%\x9d/\x1d\x95",
        )


def test_20():
    var_0 = False
    var_107 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_107 == 0
    var_110 = lambda *args, **kwargs: "\"`Z{E#'CAP6~"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_107, lab=var_0, quiz1=-2229.01, quiz2=var_110, exam={True}
        )


def test_21():
    var_0 = True
    var_115 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_115 == 5
    var_116 = calc_.total_score(
        att=var_115, lab=var_115, quiz1=var_0, quiz2=var_115, exam=var_115
    )
    var_117 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=None)
    assert var_117 == 0
    var_118 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_117, lab=var_116, quiz1=var_117, quiz2=var_116, exam=var_118
        )


def test_22():
    var_0 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=True, quiz1=var_0, quiz2=var_0, exam=985.72)


def test_23():
    var_0 = True
    var_127 = calc_.scholarship(gpa_val=3.8, credits=var_0, has_violation=())
    assert var_127 == 50


def test_24():
    var_0 = False
    var_107 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_107 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_0, quiz1=var_0, quiz2=-139.38, exam=var_107
        )


def test_25():
    var_0 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=True, quiz1=var_0, quiz2=var_0, exam=-242.11)


def test_26():
    var_142 = calc_.scholarship(gpa_val=3.4, credits=2563.22, has_violation=False)
    assert var_142 == 70
