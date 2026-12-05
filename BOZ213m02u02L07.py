def checkset(digs):
    return sorted(list(digs)) == [chr(x + ord('0')) for x in range(1, 10)]

rows = []
ok = True

for r in range(9):
    row = input("Satır #" + str(r + 1) + ": ")
    if len(row) != 9 or not row.isdigit():
        ok = False
    rows.append(row)

if ok:
    for r in range(9):
        if not checkset(rows[r]):
            ok = False

if ok:
    for c in range(9):
        col = []
        for r in range(9):
            col.append(rows[r][c])
        if not checkset(col):
            ok = False

if ok:
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            sqr = ''
            for i in range(3):
                sqr += rows[r + i][c:c + 3]
            if not checkset(list(sqr)):
                ok = False

if ok:
    print("Evet")
else:
    print("Hayır")
