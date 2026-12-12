def coordinates(cells, n, jitters):
    for cell in cells:
        yield tuple((index + next(jitters)) / n for index in cell)
