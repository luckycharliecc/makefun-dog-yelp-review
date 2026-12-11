"""Your Dog's One-Line Yelp Review of Living With You — entry program."""
import os

LINE = '★★★★☆ He owns a pet-clothing shop, yet I go out naked; dinner is prompt, the sofa is forbidden, and I renew my lease daily.'


def get_line():
    # Joke lands in the first clause: the owner sells pet clothing and
    # his own dog goes out naked. Rating up front, one household, dog
    # voice throughout. Gate: 1-199 characters.
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    return LINE


def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
