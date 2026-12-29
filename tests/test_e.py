from calc.factory import make


def test_e_run():
    assert make("d").run() + 0 == 6
