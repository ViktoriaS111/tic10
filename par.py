def set_parser():
    parser = argparse.ArgumentParser(prog="mathtool", description='расчёты над уравнениями и числовыми последовательностями', allow_abbrev=False)
    commands = parser.add_subparsers(dest="command")

    #solvec
    solvec = commands.add_parser("solvec", help='корни уравнений', allow_abbrev=False)
    solvec.add_argument("--a", type=int, help='коэффициент A: целое, по модулю не более 10000')
    solvec.add_argument("--b", type=int, help='коэффициент B: целое, по модулю не более 10000')
    solvec.add_argument("--start", required=True, type=int, help='первое значение с')
    solvec.add_argument("--end", required=True, type=int, help='последнее значение с')
    solvec.add_argument("--step", required=True, type=int, help="шаг")
    solvec.add_argument("--longest", help="самая длинная серия соседних шагов")