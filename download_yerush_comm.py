import csv
import requests
import urllib.parse
import urllib.request

BASE = "https://www.sefaria.org/api/texts/"
VER = "he|Piotrków, 1898-1900"
PARAMS = {"lang": "he", "version": VER, "context": 0, "commentary": 0, "pad": 0}
DOW_BASE = r"https://www.sefaria.org.il/download/version/{commenter}%20on%20Jerusalem%20Talmud%20{tractate}%20-%20he%20-%20Piotrk%C3%B3w,%201898-1900.txt"

tractates = [
    "Berakhot",
    "Peah",
    "Demai",
    "Kilayim",
    "Sheviit",
    "Terumot",
    "Maasrot",
    "Maaser Sheni",
    "Challah",
    "Orlah",
    "Bikkurim",
    "Shabbat",
    "Eruvin",
    "Pesachim",
    "Yoma",
    "Shekalim",
    "Sukkah",
    "Rosh Hashanah",
    "Beitzah",
    "Taanit",
    "Megillah",
    "Chagigah",
    "Moed Katan",
    "Yevamot",
    "Sotah",
    "Ketubot",
    "Nedarim",
    "Nazir",
    "Gittin",
    "Kiddushin",
    "Bava Kamma",
    "Bava Metzia",
    "Bava Batra",
    "Sanhedrin",
    "Shevuot",
    "Avodah Zarah",
    "Makkot",
    "Horayot",
    "Niddah"
]

tractates_he = {
        "Berakhot": "ברכות",
        "Peah": "פאה",
        "Demai": "דמאי",
        "Kilayim": "כלאים",
        "Sheviit": "שביעית",
        "Terumot": "תרומות",
        "Maasrot": "מעשרות",
        "Maaser Sheni": "מעשר שני",
        "Challah": "חלה",
        "Orlah": "ערלה",
        "Bikkurim": "ביכורים",
        "Shabbat": "שבת",
        "Eruvin": "עירובין",
        "Pesachim": "פסחים",
        "Yoma": "יומא",
        "Shekalim": "שקלים",
        "Sukkah": "סוכה",
        "Rosh Hashanah": "ראש השנה",
        "Beitzah": "ביצה",
        "Taanit": "תענית",
        "Megillah": "מגילה",
        "Chagigah": "חגיגה",
        "Moed Katan": "מועד קטן",
        "Yevamot": "יבמות",
        "Sotah": "סוטה",
        "Ketubot": "כתובות",
        "Nedarim": "נדרים",
        "Nazir": "נזיר",
        "Gittin": "גיטין",
        "Kiddushin": "קידושין",
        "Bava Kamma": "בבא קמא",
        "Bava Metzia": "בבא מציעא",
        "Bava Batra": "בבא בתרא",
        "Sanhedrin": "סנהדרין",
        "Shevuot": "שבועות",
        "Avodah Zarah": "עבודה זרה",
        "Makkot": "מכות",
        "Horayot": "הוריות",
        "Niddah": "נידה"
}

# List of Tanakh books
penei_moshe_books = [f"Penei Moshe on Jerusalem Talmud {tractate}" for tractate in tractates]

def dbg(d):
    he = d.get("he", [])
    print(
        f"\nREF: {d.get('ref')}",
        f"\nsections: {d.get('sections')} textDepth: {d.get('textDepth')}",
        f"\nhe_len: {len(he) if isinstance(he, list) else ('str' if isinstance(he, str) else 0)}",
        f"type(he): {type(he).__name__}",
        f"\nnext: {d.get('next')}",
    )

def write_level3(writer, base_ref, he_list):
    # he_list is the list of Paragraph strings
    for i, para in enumerate(he_list, 1):
        writer.writerow([f"{base_ref}:{i}", para])

# with open("penei_moshe.csv", "w", newline="", encoding="utf-8") as f:
#     w = csv.writer(f)
#     w.writerow(["Ref", "Text"])
#
#     for TREF in penei_moshe_books:
#         ref = TREF
#         while ref:
#             url = BASE + urllib.parse.quote(ref)
#             r = requests.get(url, params=PARAMS)
#             r.raise_for_status()
#             data = r.json()
#
#             dbg(data)  # <-- comment out once stable
#
#             he_val = data.get("he", [])
#             # Depth math: textDepth(3) - len(sections)(2) == 1 => one more level to explode
#             if isinstance(he_val, list) and he_val and isinstance(he_val[0], str):
#                 write_level3(w, data["ref"], he_val)
#             elif isinstance(he_val, str) and he_val.strip():
#                 w.writerow([data["ref"], he_val])
#             else:
#                 # keep or skip empty rows; your call
#                 w.writerow([data["ref"], ""])
#
#             ref = data.get("next")

for tractate in tractates:
    # url = BASE + urllib.parse.quote(f"Penei Moshe on Jerusalem Talmud {tractate}")
    url = DOW_BASE.format(commenter = "Penei%20Moshe", tractate = urllib.parse.quote(tractate))
    print(url)
    urllib.request.urlretrieve(url, f"פני משה {tractates_he[tractate]}.txt")
    # r = requests.get(url)
    # r.raise_for_status()
    # print(r)
    # data = r.text
    # print(data)
    # data = r.json().get("he", [])
    # print(type(data))
    # print(data)
    # with open(f"פני משה {tractates_he[tractate]}.txt", "w") as comment_f:
    #     comment_f.write(data)
