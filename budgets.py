"""Rational margins after the ball checks; no dependence on a solver."""

from fractions import Fraction as Q


def inverse():
    # a = H form norm off the two candidate ground directions.
    assert 1 + 12 * Q(".993") ** 2 > Q("12.8")
    assert 1 - Q("5.62") / Q("12.8") > Q(".55")
    assert Q(".29") ** 2 * Q("12.8") > 1
    assert 2 * Q("1.01") * Q(".29") < Q(".59")
    assert Q("1.8") * Q(".59") + 1 < Q("2.2")
    a = Q("2.3")
    mass = Q(".02") + Q(".9") * a
    form = Q(".04") + Q("2.2") * a
    b = Q("1.01") * (Q("1.01") + (6 + Q("1.01") * Q("5.62")) * mass + 6 * form)
    assert mass + b / 100 + Q("2e-7") * mass**2 < Q(".55") * a**2
    assert b < 58 and 1 + Q("5.62") * mass + Q("1.01") * b < 80
    print("uniform inverse bound 80")


def motion():
    eps = Q("5e-10")
    assert Q("7.2e-12") + 10 * Q("1.42") * Q("1.21") * eps < Q("1e-8")
    assert Q("3.767") - 10 * 4 * eps > Q("3.76")
    assert 2 * Q("1.42") * Q("1.8") * eps < Q("1e-8")
    assert 4000 * Q("1.42") * 70 * 12 * eps + Q("1e-85") < Q(".003")
    assert 2 * 70**2 * Q("1.21") ** 2 < 16000
    rem = 64 * 8000 * eps**2
    residual = Q("1e-8") + Q("1.01e-9") + (146 * eps + 10100 * rem) / 2
    assert residual + Q("1e-85") < Q("6e-8")
    print("interval residual", float(residual), "plus at most 1e-85")


def contraction(r):
    assert 80 * (Q("1e-9") + 500 * r * r) < r
    assert 80 * 1000 * r < Q(".009")


def full():
    assert (Q("3.76") - Q(".1") * 5) * (Q(".9") * 17 - Q("5.62")) > Q("4.16") ** 2
    assert Q(".9") * 7 > Q("5.62")
    r = Q("1e-7")
    err = Q("7.2e-12") * (Q("1.01") + 2 * r) + Q("6.62") * r * r
    assert (Q("1.4592174387792") - 1 - err) / 2 > Q(".22960871938")
    assert (Q("1.4592174387793") - 1 + err) / 2 < Q(".22960871940")
    print("full gap and photon bracket OK")


if __name__ == "__main__":
    inverse()
    contraction(Q("1e-7"))
    motion()
    r = Q("1e-5")
    assert 80 * (Q("6e-8") + 500 * r * r) < r
    assert 80 * 1000 * r == Q(".8")
    assert 4 * r / Q(".42") + Q("1e-8") < Q(".0001")
    full()
    for radius in (Q("1e-8"), Q("1e-3")):
        try:
            contraction(radius)
        except AssertionError:
            continue
        raise AssertionError("unsupported radius accepted")
    print("two unsupported tolerances rejected")
