"""All 40 Chebyshev nodes; exact inputs, outward rounded arithmetic."""

from common import nodes, M

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    bounds = None
    for j in range(M):
        v = nodes.single(0, j)
        vals = [v[0].max(v[1]), v[2].max(v[3]), v[4], v[5], v[6], v[7], v[8]]
        print(j, *(z.str(8, radius=False) for z in vals), flush=True)
        bounds = (
            vals
            if bounds is None
            else [u.max(z) for u, z in zip(bounds, vals, strict=True)]
        )
    print("max", *(z.str(8) for z in bounds), flush=True)
    for x, limit in zip(
        bounds, ["1e-10", "1e-9", "2e-11", "5e-9", "7", "1.001", "5"], strict=True
    ):
        assert x < nodes.R(limit), (x, limit)
    print("all node bounds verified")
