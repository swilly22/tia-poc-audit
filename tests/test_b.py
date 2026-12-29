from calc.factory import make


def test_b_run():
    assert make("b").run() == 0
