def reflected(points):
    for point in points:
        point = tuple(point)
        if not point or any(not 0 < x < 1 for x in point):
            raise ValueError("requires uniform points in the open unit cube")
        yield point, tuple(1 - x for x in point)
