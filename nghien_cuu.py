import itertools
import timeit
from sinh_ma import clean_chars, generate_codes


def generate_with_product(chars, length):
    if length < 0:
        return []
    if length == 0:
        return [""]
    valid_chars = clean_chars(chars)
    if not valid_chars:
        return []
    result = []
    for combo in itertools.product(valid_chars, repeat=length):
        if all(combo[i] != combo[i - 1] for i in range(1, length)):
            result.append("".join(combo))
    return result


def benchmark():
    chars = "0123456789"
    for length in (3, 4, 5):
        rec_result = generate_codes(chars, length)
        prod_result = generate_with_product(chars, length)
        is_equal = rec_result == prod_result

        t_rec = timeit.timeit(
            lambda: generate_codes(chars, length),
            number=10
        ) / 10
        t_prod = timeit.timeit(
            lambda: generate_with_product(chars, length),
            number=10
        ) / 10

        print(f"Length = {length} | Khop ket qua: {is_equal}")
        print(f"  generate_codes (de quy) : {t_rec:.5f}s | So ma: {len(rec_result)}")
        print(f"  itertools.product + loc : {t_prod:.5f}s | Tong to hop xet: {10 ** length}")


if __name__ == "__main__":
    benchmark()