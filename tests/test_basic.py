import urdu


def test_detection():
    assert urdu.contains_urdu("\u0627\u0631\u062F\u0648 is great")
    assert not urdu.contains_urdu("hello")
    assert urdu.urdu_ratio("\u0627\u0631\u062F\u0648") == 1.0


def test_normalize():
    # Arabic kaf + Arabic yeh -> keheh + Urdu yeh, with a zabar removed
    assert urdu.normalize("\u0643\u064E\u064A") == "\u06A9\u06CC"


def test_digits():
    assert urdu.to_urdu_digits("2026") == "\u06F2\u06F0\u06F2\u06F6"
    assert urdu.to_western_digits("\u06F2\u06F0\u06F2\u06F6") == "2026"


def test_tokenize():
    s = "\u06CC\u06C1 \u0627\u0631\u062F\u0648 \u06C1\u06D2\u06D4 \u06A9\u06CC\u0627 \u0622\u067E \u0679\u06BE\u06CC\u06A9 \u06C1\u06CC\u06BA\u061F"
    assert len(urdu.sentence_tokenize(s)) == 2
    assert urdu.word_tokenize("\u06CC\u06C1 \u0627\u0631\u062F\u0648 \u06C1\u06D2\u06D4")[-1] == "\u06D4"
