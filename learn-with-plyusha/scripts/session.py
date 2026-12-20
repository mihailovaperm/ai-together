# SPDX-License-Identifier: MIT
"""Read the project journal or append one reviewed learning event. Python 3.10+."""
import argparse
import hashlib
import json
import os
from datetime import date, timedelta
from pathlib import Path
import re
import sys
import tempfile

START = "\n```jsonl\n"
END = "```\n"
STEPS = {"knowledge", "practice", "discussion", "question"}
CHECKS = {"unassessed", "assisted", "error", "independent", "recall"}
BASE = {"id", "date", "next", "source"}
EVENT = BASE | {"skill", "kind", "check", "evidence", "feedback"}
OPTIONAL = {"question", "hypothesis", "author", "glossary"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    require(len(pairs) == len(dict(pairs)), "Повтор поля")
    return dict(pairs)


def validate(row, first=False):
    fields = BASE | {"mission", "glossary"} if first else EVENT
    require(isinstance(row, dict) and fields <= row.keys()
            and row.keys() <= fields | (set() if first else OPTIONAL), "Проверь поля")
    for key, value in row.items():
        if key == "glossary":
            require(isinstance(value, dict), "Нужен словарь")
            values = [*value.keys(), *value.values()]
        else:
            values = [value]
        for s in values:
            require(isinstance(s, str) and s.strip() and len(s.splitlines()) == 1
                    and "\n" not in s and "\r" not in s and "\x00" not in s, "Проверь текст")
    require(re.fullmatch(r"[a-z0-9-]{1,80}", row["id"]), "Проверь ключ")
    require(date.fromisoformat(row["date"]).isoformat() == row["date"], "Проверь дату")
    if first:
        return
    require(row["kind"] in STEPS and row["check"] in CHECKS, "Проверь вид шага")
    if row["kind"] in {"discussion", "question"}:
        require(row["check"] == "unassessed", "Обсуждение без оценки")
    require(("author" in row) == ("hypothesis" in row), "Укажи происхождение гипотезы")


def parse(raw):
    text = raw.decode("utf-8").replace("\r\n", "\n")
    require(text.count(START) == 1 and text.endswith("\n" + END), "Нужен журнал с одним блоком jsonl в конце")
    _, data = text[:-len(END)].split(START)
    rows = []
    ids = set()
    for line in data.splitlines():
        row = json.loads(line, object_pairs_hook=unique)
        validate(row, first=not rows)
        require(row["id"] not in ids, "Повтор ключа")
        require(not rows or row["date"] >= rows[-1]["date"], "Нарушена хронология")
        ids.add(row["id"])
        rows.append(row)
    require(rows, "Нет стартового ориентира")
    return rows


def resume(raw, today):
    plan, *events = parse(raw)
    glossary = dict(plan["glossary"])
    recent = {}
    streak = {}
    for row in events:
        glossary.update(row.get("glossary", {}))
        if row["check"] == "unassessed":
            continue
        skill = row["skill"]
        n = streak.get(skill, 0)
        if row["check"] in {"error", "assisted"}:
            n = 0
        elif not n or row["date"] != recent[skill]["date"]:
            n += 1
        streak[skill] = n
        recent[skill] = row
    reviews = []
    for skill, row in recent.items():
        days = (1, 3, 7, 21)[min(streak[skill], 3)]
        due = date.fromisoformat(row["date"]) + timedelta(days=days)
        reviews.append(dict(skill=skill, after=due.isoformat(), due=due <= today))
    return dict(revision=hashlib.sha256(raw).hexdigest(), mission=plan["mission"],
                last=events[-1] if events else plan, glossary=glossary,
                skills=recent, reviews=sorted(reviews, key=lambda x: x["after"]),
                questions=[{k: row[k] for k in ("id", "question", "source")}
                           for row in events if "question" in row],
                hypotheses=[{k: row[k] for k in ("id", "date", "hypothesis", "author", "source")}
                            for row in events if "hypothesis" in row],
                history=len(events))


def append(path, revision, row):
    validate(row)
    lock = path.with_suffix(".md.lock")
    with lock.open("xb"):
        pass
    tmp = None
    try:
        raw = path.read_bytes()
        rows = parse(raw)
        for old in rows:
            if row["id"] == old["id"]:
                require(row == old, "Ключ уже занят другим шагом")
                return raw
        require(hashlib.sha256(raw).hexdigest() == revision, "Перечитай новую версию журнала")
        newline = b"\r\n" if raw.endswith(b"\r\n") else b"\n"
        end = b"```" + newline
        data = json.dumps(row, ensure_ascii=False, separators=(",", ":")).encode()
        result = raw[:-len(end)] + data + newline + end
        require(parse(result) == rows + [row], "Ошибка дополнения")
        resume(result, date.today())  # Check derived dates before publishing a change.
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
            tmp = Path(out.name)
            out.write(result)
            out.flush()
            os.fsync(out.fileno())
        require(path.read_bytes() == raw, "Журнал изменён")
        os.replace(tmp, path)
        require(path.read_bytes() == result, "Проверь запись до повтора")
        return result
    finally:
        if tmp:
            tmp.unlink(missing_ok=True)
        lock.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("journal", type=Path)
    parser.add_argument("--append", metavar="REVISION", help="одно событие JSON из stdin")
    args = parser.parse_args()
    path = args.journal
    require(path.suffix == ".md" and path.resolve() == path.absolute()
            and path.is_file(), "Нужен обычный файл журнала")
    if args.append:
        row = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"), object_pairs_hook=unique)
        raw = append(path, args.append, row)
    else:
        raw = path.read_bytes()
    print(json.dumps(resume(raw, date.today()), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, OverflowError) as error:
        raise SystemExit(f"Остановлено. {error}") from None
