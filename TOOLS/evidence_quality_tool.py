def score(items): return {"evidence":items,"complete":all(bool(x) for x in items)}
