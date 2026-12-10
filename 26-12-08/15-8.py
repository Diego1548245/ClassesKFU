def average(scores):
    if not scores:
        return None
    return sum(scores) / len(scores)

def summary(scores):
    return {
        "count": len(scores),
        "average": average(scores),
        "highest": max(scores) if scores else None
    }

print(summary([80, 100]))
print(summary([]))