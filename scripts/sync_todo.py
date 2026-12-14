"""baekjoon/todo 폴더를 정리한다.

- 백준 문제집(기본 26020)을 읽어, 아직 안 푼 문제를 todo/<번호>/main.py 로 만든다.
- --add 로 문제를 직접 넣을 수 있다 (예: --add 1753 1238 --source 추천).
- todo/README.md 를 다시 만든다. 날짜 폴더에 같은 번호가 있으면 '풀었음'으로 표시한다.

이미 있는 main.py 는 절대 덮어쓰지 않는다.
"""

import argparse
import html
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BAEKJOON = ROOT / "baekjoon"
TODO = BAEKJOON / "todo"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
SKIP_DIRS = {"todo", "unsolved"}
HEADER = re.compile(r"^# (\d+) (.*) - https://www\.acmicpc\.net/problem/\d+$")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "ko"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def workbook(wid):
    page = fetch(f"https://www.acmicpc.net/workbook/view/{wid}")
    m = re.search(r"<title>(.*?)</title>", page)
    name = html.unescape(m.group(1)) if m else f"문제집 {wid}"
    probs = [(int(n), html.unescape(t).strip())
             for n, t in re.findall(r'href="/problem/(\d+)">([^<]*)</a>', page)]
    if not probs:
        raise RuntimeError("문제집에서 문제를 하나도 못 읽었습니다 (페이지 구조가 바뀌었거나 차단됨)")
    return name, probs


def title_of(num):
    page = fetch(f"https://www.acmicpc.net/problem/{num}")
    m = re.search(r'id="problem_title">([^<]*)<', page)
    return html.unescape(m.group(1)).strip() if m else ""


def solved():
    """날짜 폴더에 있는 문제 번호 -> 날짜 폴더 이름"""
    done = {}
    for d in BAEKJOON.iterdir():
        if d.is_dir() and d.name not in SKIP_DIRS:
            for p in d.iterdir():
                if p.is_dir() and p.name.isdigit():
                    done[int(p.name)] = d.name
    return done


def make_stub(num, title, source):
    folder = TODO / str(num)
    main = folder / "main.py"
    if main.exists():
        return False
    folder.mkdir(parents=True, exist_ok=True)
    main.write_text(
        f"# {num} {title} - https://www.acmicpc.net/problem/{num}\n"
        f"# 출처: {source}\n"
        "import sys\n\n"
        "input = sys.stdin.readline\n",
        encoding="utf-8", newline="\n")
    print(f"추가: {num} {title} ({source})")
    return True


def read_meta(main):
    lines = main.read_text(encoding="utf-8").splitlines()
    m = HEADER.match(lines[0]) if lines else None
    title = m.group(2) if m else ""
    src = lines[1][len("# 출처: "):] if len(lines) > 1 and lines[1].startswith("# 출처: ") else ""
    return title, src


def write_readme(done):
    rows = []
    for folder in sorted((p for p in TODO.iterdir() if p.is_dir() and p.name.isdigit()),
                         key=lambda p: int(p.name)):
        num = int(folder.name)
        title, src = read_meta(folder / "main.py") if (folder / "main.py").exists() else ("", "")
        state = f"풀었음 ({done[num]})" if num in done and "다시 풀기" not in src else ""
        rows.append(f"| [{num}](https://www.acmicpc.net/problem/{num}) | {title} | {src} | {state} |")
    text = (
        "# 풀 문제 모음\n\n"
        "Claude가 추천한 문제와 백준 문제집 "
        "[26020](https://www.acmicpc.net/workbook/view/26020)의 문제를 한곳에 모은 폴더입니다.\n"
        "문제집에 새 문제가 생기면 GitHub Actions(`.github/workflows/sync-todo.yml`)가 매일 여기로 가져옵니다.\n"
        "풀고 나면 폴더를 날짜 폴더(`baekjoon/YYYY-MM-DD/`)로 옮기면 됩니다.\n\n"
        "| 번호 | 제목 | 출처 | 상태 |\n|---|---|---|---|\n" + "\n".join(rows) + "\n")
    (TODO / "README.md").write_text(text, encoding="utf-8", newline="\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workbook", type=int, default=26020)
    ap.add_argument("--add", type=int, nargs="*", default=[])
    ap.add_argument("--source", default="추천")
    ap.add_argument("--force", action="store_true", help="이미 푼 문제도 넣기 (다시 풀기)")
    a = ap.parse_args()

    TODO.mkdir(parents=True, exist_ok=True)
    done = solved()

    for num in a.add:
        if num in done and not a.force:
            print(f"건너뜀: {num} (이미 {done[num]}에 있음)")
            continue
        make_stub(num, title_of(num), a.source)

    if a.workbook:
        name, probs = workbook(a.workbook)
        for num, title in probs:
            if num not in done:
                make_stub(num, title, f"문제집 {a.workbook}")

    write_readme(done)


if __name__ == "__main__":
    sys.exit(main())
