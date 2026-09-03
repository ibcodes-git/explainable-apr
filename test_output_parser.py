from explainable_apr.repair.output_parser import clean_repaired_code


def main():
    fenced = """```python
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)
```"""

    expected = """def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)"""

    assert clean_repaired_code(fenced) == expected

    plain = """def add(a, b):
    return a + b"""

    assert clean_repaired_code(plain) == plain

    print("Repair output parser test passed.")


if __name__ == "__main__":
    main()