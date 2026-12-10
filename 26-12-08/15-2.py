def format_name(first, last):
    clean_first = first.strip().title()
    clean_last = last.strip().title()
    return f"{clean_first} {clean_last}"

name = format_name(" mia ", "LEE")
print(f"Hello, {name}!")