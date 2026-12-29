import shlex
import sys
file_name = input()
var = {}
reserved = {"mov"}
pc = 0

def valid_str(string):
    return len(string) >= 2 and ((string.startswith('"') and string.endswith('"')) or (string.startswith("'") and string.endswith("'")))

def error(msg):
    print(f"{msg} 줄 번호: {pc + 1}")
    sys.exit(1)

with open(file_name, "r", encoding="utf-8") as f:
    raw = f.read().splitlines()

while pc < len(raw):
    line = raw[pc].strip()
    if not line or line.startswith(";"):
        pc += 1
        continue
    try:
        codes = shlex.split(line, posix=False)
    except ValueError:
        error("닫히지 않은 따옴표가 있습니다.")
    if codes[0] == "mov":
        if len(codes) != 3:
            error("mov 명령어는 정확히 2개의 인자를 받습니다.")

        dest, src = codes[1], codes[2]
        if dest.isidentifier():
            if dest not in reserved:
                if valid_str(src):
                    var[dest] = src[1:-1]
                elif src.isdigit() or (src.startswith("-") and src[1:].isdigit()):
                    var[dest] = int(src)
                elif src in var:
                    var[dest] = var[src]
                else:
                    error("존재하지 않는 변수명입니다.")
            else:
                error("예약어는 변수로 사용할 수 없습니다.")
        else:
            error("올바르지 않은 변수명입니다.")
    else:
        error("알 수 없는 명령어입니다.")
    pc += 1

for key, value in var.items():
    print(f"변수명: {key}")
    print(f"값: {value} | 타입: ({type(value).__name__})")
    print()
