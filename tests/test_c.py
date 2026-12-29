from calc.factory import make


def test_c_run():
    assert make("c").run() == 2
