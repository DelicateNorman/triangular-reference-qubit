"""Exact scalar steps for the correction, derivatives and gap test."""

from fractions import Fraction as Q


def verify():
    a = Q("2.1e-6")
    assert 2 * 4 + 2 * Q(".65") * 6 + Q(".65") * 5 < 20
    assert Q(".65") * 11 / Q("2.1324") < 4
    assert Q("1.000000001") ** 2 < (Q(".99") * Q(".281")) ** 2 * 13
    assert 1 < 64 * Q(".99") * Q(".016")
    assert 23 + Q("1.01") * Q("8.3") < 32
    z = Q("2.5")
    ell = Q(".016") + Q(".281") * z
    b = Q("1.01") * (Q("1.01") + 32 * ell + 14 * z)
    assert 1 - Q("8.3") * Q(".281") ** 2 > 0
    assert z * z > Q("8.3") * ell**2 + ell + b / 64
    assert b < 60 and ell < Q(".72") and 1 + Q("8.3") * ell + Q("1.01") * b < 68
    growth = 1 / (1 - 68 * 236 * Q("3e-6"))
    assert 68 * growth < 72 and Q(".72") * growth < 1
    assert Q("4.1e-9") + Q("2.1e-8") + Q("32.5") * Q("8.1e-11") < Q("2.8e-8")
    assert 68 * (Q("2.8e-8") + 118 * a**2) < a and 68 * 236 * a < Q(".04")
    assert 1 - Q("8.3") / 13 - Q("3.25") * a > Q(".35")
    assert Q("4.1e-9") + Q("2.3") * a < Q("5e-6")
    err = Q("5e-6") / (Q(".35") * 15 - Q(".14"))
    assert err + Q("1e-10") + 2 * err**2 < Q("2e-6")
    assert (Q("8.45") * Q("2e-6") + Q("5e-6") + Q("6e-6") * Q("1.000001")) / (
        1 - 4 * a
    ) < Q(".00004")
    x = Q("4.01")
    assert 65 * Q("2.4") + 2 * (Q("2.4") * x + Q(".65") * 6 * x**2) < 302
    r = 302 * (Q(".0009") + 64 * a) + 21744 * (
        4 * a * (3 + Q("2.21")) + Q("9e-6") + 4 * a * Q("3.21")
    )
    change = 4 * ((x + 4) * 3 * Q(".00004") + x * x * a) + 8 * 4 * (x + 4) * Q(".00004")
    assert r < Q("2.2") and change < Q(".02")
    assert 11 * Q("1e-10") + Q(".0009") * Q("1.000001") + Q("4.1e-9") < Q(".001")
    print(
        "inverse",
        float(68 * growth),
        "response",
        float(r),
        "replacement",
        float(change),
    )
    print("slope floor", float(8 - r - change - Q(".001")))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    verify()
