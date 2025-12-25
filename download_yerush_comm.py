import csv
import requests
import urllib.parse
import urllib.request
from data import *

BASE = "https://www.sefaria.org/api/texts/"
VER = "he|Piotrków, 1898-1900"
PARAMS = {"lang": "he", "version": VER, "context": 0, "commentary": 0, "pad": 0}
DOW_BASE = r"https://www.sefaria.org.il/download/version/{commenter}%20on%20Jerusalem%20Talmud%20{tractate}%20-%20he%20-%20Piotrk%C3%B3w,%201898-1900.txt"

# List of Tanakh books
penei_moshe_books = [f"Penei Moshe on Jerusalem Talmud {tractate}" for tractate in tractates_en]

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

for tractate in tractates_en:
    # url = BASE + urllib.parse.quote(f"Penei Moshe on Jerusalem Talmud {tractate}")
    url = DOW_BASE.format(commenter = "Penei%20Moshe", tractate = urllib.parse.quote(tractate))
    print(url)
    urllib.request.urlretrieve(url, f"פני משה {tractates_conv[tractate]}.txt")
    # r = requests.get(url)
    # r.raise_for_status()
    # print(r)
    # data = r.text
    # print(data)
    # data = r.json().get("he", [])
    # print(type(data))
    # print(data)
    # with open(f"פני משה {tractates_conv[tractate]}.txt", "w") as comment_f:
    #     comment_f.write(data)
