from calc import shapes

KINDS = {"a": "A", "b": "B", "c": "C", "d": "D"}


def make(kind):
    return getattr(shapes, KINDS[kind])()
