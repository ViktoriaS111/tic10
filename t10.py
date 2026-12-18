from calc.equation import solve

def counting(massive, descending = False):
    counters = [0 for i in range(MAX_VAL - MIN_VAL + 1)]
    for i in massive:
        counters[i - MIN_VAL] += 1
    k = 0
    numbers = range(0, len(counters))
    if descending:
        numbers = range(len(counters) - 1, -1, -1)
    for n in numbers:
        for _ in range(counters[n]):
            massive[k] = n + MIN_VAL
            k = k + 1

def proverk(a, start, end, step):
    if a == 0 or start > end or step <= 0 or end - start > 500:
        raise ValueError('некорректно введённые значения параметров')

def solvec(a, b, start, end, step):
    proverk(a, start, end, step)
    res = []
    cnt = []
    C = []
    l = []
    for c in range(start, end + 1, step):
        r = solve(a, b, c)
        if len(r[2]) == 0:
            res.append(0)
        elif len(r[2]) == 1:
            res.append(1)
        else:
            res.append(2)
        if len(res) >= 2:
            if res[-1] != res[-2]:
                C.append(c)
    if len(C) == 0:
        C.append('EMPTY')
    counting(res)

    print(res.count(0), res.count(1), res.count(2))
    print(res)
    print(C)



def handle_solC(args):
    solvec(args.a, args.b, args.start, args.end, args.step)
    return 0


def main(argv):
    parser = set_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0

    operations = {
        "solvec": handle_solC
    }

    try:
        return operations[args.command](args)
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))