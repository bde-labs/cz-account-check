import os
import sys


WEIGHTS = (1, 2, 4, 8, 5, 10, 9, 7, 3, 6)
USAGE = "usage: cz-account-check <file>\n"


def secured(part):
    return sum((digit - 48) * weight for digit, weight in zip(reversed(part), WEIGHTS)) % 11 == 0


def verdict(data):
    if len(data) == 65:
        return "too-large"
    if data.endswith(b"\n"):
        data = data[:-1]
    if any(not (48 <= byte <= 57 or byte == 45) for byte in data):
        return "bad-char"
    parts = data.split(b"-")
    if len(parts) == 1:
        account = parts[0]
        if not 1 <= len(account) <= 10:
            return "bad-length"
    elif len(parts) == 2:
        prefix, account = parts
        if not (1 <= len(prefix) <= 6 and 1 <= len(account) <= 10):
            return "bad-length"
        if not secured(prefix):
            return "bad-prefix"
    else:
        return "bad-length"
    if all(byte == 48 for byte in account):
        return "zero-account"
    if not secured(account):
        return "bad-check"
    return None


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    if argv == ["-h"] or argv == ["--help"]:
        sys.stdout.write(USAGE)
        return 0
    if len(argv) != 1 or (argv[0].startswith("-") and argv[0] != "-") or "\n" in argv[0]:
        sys.stderr.write(USAGE)
        return 2
    try:
        if argv[0] == "-":
            data = os.read(0, 65)
        else:
            fd = os.open(argv[0], os.O_RDONLY)
            try:
                data = os.read(fd, 65)
            finally:
                os.close(fd)
    except OSError:
        print("error unreadable")
        return 1
    error = verdict(data)
    if error:
        print("error " + error)
        return 1
    if data.endswith(b"\n"):
        data = data[:-1]
    print("cz-account-check " + data.decode("ascii"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
