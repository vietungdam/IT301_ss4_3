MAX_CODES = 100000


def clean_chars(chars):
    unique_chars = set()
    for ch in chars:
        if not ch.isspace():
            unique_chars.add(ch.upper())
    return sorted(unique_chars)


def _count_recursive(num_chars, length):
    if length == 0:
        return 1
    if length == 1:
        return num_chars
    return (num_chars - 1) * _count_recursive(num_chars, length - 1)


def count_codes(chars, length):
    if length < 0:
        return 0
    if length == 0:
        return 1
    valid_chars = clean_chars(chars)
    if not valid_chars:
        return 0
    return _count_recursive(len(valid_chars), length)


def _generate_recursive(valid_chars, length):
    if length == 0:
        return [""]
    shorter_codes = _generate_recursive(valid_chars, length - 1)
    result = []
    for code in shorter_codes:
        for ch in valid_chars:
            if not code or code[-1] != ch:
                result.append(code + ch)
    return result


def generate_codes(chars, length):
    if length < 0:
        return []
    if length == 0:
        return [""]
    valid_chars = clean_chars(chars)
    if not valid_chars:
        return []
    return _generate_recursive(valid_chars, length)


def codes_message(chars, length):
    valid_chars = clean_chars(chars)
    if length <= 0 or not valid_chars:
        return "Cấu hình mã không hợp lệ."
    total = count_codes(valid_chars, length)
    if total == 0:
        return "Không sinh được mã nào với cấu hình này."
    if total > MAX_CODES:
        return f"Có {total} mã, vượt giới hạn {MAX_CODES} mã mỗi lần sinh."
    codes = generate_codes(valid_chars, length)
    examples = ", ".join(codes[:3])
    return f"Đã sinh {total} mã, ví dụ: {examples}"