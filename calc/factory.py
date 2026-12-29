from calc import shapes

KINDS = {"a": "A", "b": "B", "c": "C"}


def make(kind):
    return getattr(shapes, KINDS[kind])()
