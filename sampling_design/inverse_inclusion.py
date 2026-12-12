def poisson_contributions(rows):
    for _, value, probability in rows:
        expanded = value / probability
        yield expanded, (1 - probability) * expanded**2
