from calc.factory import make


def test_d_run():
    assert make("d").run() == 6
