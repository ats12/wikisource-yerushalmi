import pywikibot
from pywikibot import textlib
import re

site = pywikibot.Site("he", "wikisource")
page = pywikibot.Page(site, "משתמש:הירש אייזנשטיין/פני משה")
letters = ["א", "ב", "ג", "ד", "ה", "ו", "ז", "ח", "ט", "י", "יא", "יב", "יג", "יד", "טו", "טז", "יז", "יח", "יט", "כ", "כא", "כב", "כג", "כד"]
tractates = ["ברכות", "פאה", "דמאי", "כלאים", "שביעית", "תרומות", "מעשרות", "מעשר שני", "חלה", "ערלה", "ביכורים", "שבת", "עירובין", "פסחים",  "שקלים", "יומא", "סוכה",  "ביצה", "ראש השנה", "תענית", "מגילה",  "מועד קטן", "חגיגה", "יבמות", "כתובות", "נדרים", "נזיר", "סוטה", "גיטין", "קידושין", "בבא קמא", "בבא מציעא", "בבא בתרא", "סנהדרין", "מכות", "שבועות", "עבודה זרה", "הוריות", "נידה"]


def find_last_section(level, name, text):
    section = re.search(level*"=" + name + " (.*)" + level*"=" + "(?!(?:.|\n)*" + level*"=" + name + ")(.|\n)*$", text)
    return section

def foreach_section(level, name, action, param, text):
    # print(r"(?<=" + level*"=" + name + r" (.*)" + level*"=" + r")(.|\n)*?(?=" + level*"=" + name + ")")
    edited_text = text
    added_len = 0
    for section in re.finditer(level*"=" + name + r" (.*)" + level*"=" + r"(.|\n)*?(?=" + level*"=" + name + ")", text):
        # print(section)
        section_text = action(section[0], section[1], param)
        section_added_len = len(section_text) - len(section[0])
        edited_text = edited_text[:section.start() + added_len] + section_text + edited_text[section.end() + added_len:]
        added_len += section_added_len
        # print(section_added_len, "\n", added_len)
    section = find_last_section(level, name, text)
    # print(section)
    section_text = action(section[0], section[1], param)
    section_added_len = len(section_text) - len(section[0])
    edited_text = edited_text[:section.start() + added_len] + section_text + edited_text[section.end() + added_len:]
    added_len += section_added_len
    # print(section_added_len, "\n", added_len)
    return edited_text, added_len

def edit_tractate(text, tractate, commenter):
    edited_text = foreach_section(2, "פרק", edit_chapter, tractate, text)[0]
    edited_text = re.sub("==פרק (.*?)==\n?", r"\g<0>\n{{{{מפרשים למסכת ירושלמי {tractate}|{commenter}|\1}}}}\n{{{{המרת או.סי.אר}}}}".format(tractate=tractate, commenter=commenter), edited_text)
    return edited_text
    
def edit_halakha_title(mat, chapter, tractate):
    global letters
    letter = letters[letters.index(mat[2]) - 1]
    return f"<קטע סוף={chapter} {letter}/>\n===[[ירושלמי {tractate} {chapter} {mat[2]}|{mat[1]}]]===\n<קטע התחלה={chapter} {mat[2]}/>"

def edit_chapter(text, chapter, tractate):
    last_halakha = find_last_section(3, "הלכה", text)
    edited_text = re.sub(r"\n?===(הלכה ([^א].*?))===\n", lambda mat: edit_halakha_title(mat, chapter, tractate), text)
    edited_text = edited_text.replace("===הלכה א===\n", f"===[[ירושלמי {tractate} {chapter} א|הלכה א]]===\n<קטע התחלה={chapter} א/>")
    if edited_text[-1] == "\n": edited_text = edited_text[:-1]
    edited_text += f"<קטע סוף={chapter} {last_halakha[1]}/>\n"
    return edited_text

def move_chapter(text, chapter, params):
    tractate, commenter = params
    chapter_page = pywikibot.Page(site, f"{commenter} על ירושלמי/{tractate}/פרק {chapter}")
    text_start = re.search("==.*==\n", text).end()
    chapter_page.text = text[text_start:]
    if not chapter_page.exists():
        chapter_page.save("יצירת הדף")
    else:
        chapter_page.save("תיקון פורמט")
    return text

def move_tractate(text, tractate, commenter):
    foreach_section(2, "פרק", move_chapter, (tractate, commenter), text)
    return text

def move_chapters(text, commenter):
    foreach_section(1, "מסכת", move_tractate, commenter, text)

def add_finish_segment(text, chapter, param):
    last_halakha = re.search(r"===\[\[ירושלמי .*[|]הלכה (.*)\]\]===(?!(?:.|\n)*===\[\[ירושלמי .*[|]הלכה)(.|\n)*$", text)
    if text[-1] == '\n': return text[:-1] + f"<קטע סוף={chapter} {last_halakha[1]}/>\n"
    return text + f"<קטע סוף={chapter} {last_halakha[1]}/>\n"

def wikify(text):
    global letters
    edited_text = re.sub(r"Chapter (\d+)", lambda mat: "==פרק " + letters[int(mat[1]) - 1] + "==", text)
    edited_text = re.sub(r"Halakhah (\d+)", lambda mat: "===הלכה " + letters[int(mat[1]) - 1] + "===", edited_text)
    edited_text = re.sub(r"Segment.*", "", edited_text)
    edited_text = re.sub(r"\n(.*?)<b>(.*?)\.</b>", r"\n{{דה מפרש|\1\2}}", edited_text)
    edited_text = re.sub(r":\n", r":\n\n", edited_text)
    edited_text = re.sub(r"  ", r" ", edited_text)
    edited_text = re.sub(r"\n\n+", r"\n\n", edited_text)
    return edited_text

for tractate in tractates:
    with open(f"פני משה {tractate}.txt", "r") as comment_f:
        text = comment_f.read()
    text = text[text.find("Chapter"):]
    text = wikify(text)
    text = edit_tractate(text, tractate, "פני משה")
    # if added_len:
    #     page.save("עיצוב לקראת העברה")
    with open(f"פני משה {tractate} ערוך.txt", "w") as edited_f:
        edited_f.write(text)
    move_tractate(text, tractate, "פני משה")

# page.text = "=מסכת כלאים=\n\n" + text
# page.save("צמצום ירידורת שורה מיותרות")
# move_chapters(page.text, "פני משה")

# page.text, added_len = foreach_section(1, "מסכת", lambda  text, tractate, param: foreach_section(2, "פרק", add_finish_segment, None, text)[0], None, page.text)
# page.save("הוספת תגי קטע חסרים")
"""
page.text, added_len = foreach_section(1, "מסכת", edit_tractate, None, page.text)
print(len(page.text) - len(page.text), ", ", added_len)
if added_len:
    page.save("עיצוב לקראת העברה")
"""
# page.text = re.sub(r"\n\n+", r"\n\n", page.text)
# page.save("מחיקת ירידות שורה מיותרות")
# page.text = re.sub("{{ס:אות קודמת[|](.)}}", lambda mat: letters[letters.index(mat[1]) - 1], page.text)
# page.save("תיקון תקלה מעריכה קודמת")

# for chapter in re.finditer(r"(?<===פרק (.)==)(.|\n)*?(?===פרק)", page.text):
#     current_chapter = chapter.group(1)
#     print(current_chapter)
#     chapter_text = page.text[chapter.start():chapter.end()]
#     chapter_page = pywikibot.Page(site, f"פני משה על ירושלמי/פאה/פרק {current_chapter}")
#     print(chapter_page)
#     chapter_page.text = chapter_text
#     chapter_page.save("יצירת הדף")

# chapter = re.search("(?<===פרק (.)==)(?!(?:.|\n)*==פרק)(.|\n)*$", page.text)
# current_chapter = chapter.group(1)
# chapter_text = page.text[chapter.start():chapter.end()]
# print(current_chapter)
# chapter_page = pywikibot.Page(site, f"פני משה על ירושלמי/פאה/פרק {current_chapter}")
# print(chapter_page)
# chapter_page.text = chapter_text
# chapter_page.save("יצירת הדף")
# print(chapter_text)

# current_chapter = "א"
#
# for chapter in re.finditer(r"==פרק (.*)==(.|\n)*?(?===פרק)", page.text):
#     current_chapter = chapter.group(1)
#     edited_chapter = re.sub(r"===(הלכה (.*))===", r"===[[ירושלמי {current_chapter} \g<2>|\g<1>]]===".format(current_chapter = current_chapter), page.text[chapter.start():chapter.end()])
#     page.text = page.text[:chapter.start()] + edited_chapter + page.text[chapter.end():]
#
# chapter = re.search("==פרק (.*)==(?!(?:.|\n)*==פרק)(.|\n)*$", page.text)
# print(chapter)
# current_chapter = chapter.group(1)
# edited_chapter = re.sub(r"===(הלכה (.*))===", r"===[[ירושלמי {current_chapter} \g<2>|\g<1>]]===".format(current_chapter = current_chapter), page.text[chapter.start():chapter.end()])
# page.text = page.text[:chapter.start()] + edited_chapter + page.text[chapter.end():]
# page.save("הוספת קישורים לכותרות")

# current_chapter = "א"
#
# chapter_added_len = 0
# for chapter in re.finditer(r"==פרק (.*)==(.|\n)*?(?===פרק)", page.text):
#     current_chapter = chapter.group(1)
#     chapter_text = page.text[chapter.start() + chapter_added_len:chapter.end() + chapter_added_len]
#     section_added_len = 0
#     for section in re.finditer(r"(?<====\[\[ירושלמי פאה . .\|הלכה (.)\]\]===)\n(.|\n)*?(?====\[\[.*הלכה)", chapter_text):
#         edited_section = f"\n<קטע התחלה={current_chapter} {section.group(1)}/>" + section.group(0)[1:-1] + f"<קטע סוף={current_chapter} {section.group(1)}/>\n"
#         chapter_text = chapter_text[:section.start() + section_added_len] + edited_section + chapter_text[section.end() + section_added_len:]
#         section_added_len += len(edited_section) - len(section[0])
#     section = re.search(r"(?<====\[\[ירושלמי פאה . .\|הלכה (.)\]\]===)(?!(?:.|\n)*===\[\[.*הלכה)\n(.|\n)*?$", chapter_text)
#     edited_section = f"\n<קטע התחלה={current_chapter} {section.group(1)}/>" + section.group(0)[1:] + f"<קטע סוף={current_chapter} {section.group(1)}/>\n"
#     section_added_len += len(edited_section) - len(section[0])
#     chapter_text = chapter_text[:section.start()] + edited_section + chapter_text[section.end():]
#     page.text = page.text[:chapter.start() + chapter_added_len] + chapter_text + page.text[chapter.end() + chapter_added_len:]
#     chapter_added_len += section_added_len
#
# chapter = re.search("==פרק (.*)==(?!(?:.|\n)*==פרק)(.|\n)*$", page.text)
# current_chapter = chapter.group(1)
# chapter_text = page.text[chapter.start():chapter.end()]
# added_len = 0
# for section in re.finditer(r"(?<====\[\[ירושלמי פאה . .\|הלכה (.)\]\]===)\n(.|\n)*?(?====\[\[.*הלכה)", chapter_text):
#     edited_section = f"\n<קטע התחלה={current_chapter} {section.group(1)}/>" + section.group(0)[1:-1] + f"<קטע סוף={current_chapter} {section.group(1)}/>\n"
#     chapter_text = chapter_text[:section.start() + added_len] + edited_section + chapter_text[section.end() + added_len:]
#     added_len += len(edited_section) - len(section[0])
# page.text = page.text[:chapter.start()] + chapter_text + page.text[chapter.end():]
# section = re.search(r"(?<====\[\[ירושלמי פאה . .\|הלכה (.)\]\]===)(?!(?:.|\n)*===\[\[.*הלכה)\n(.|\n)*?$", chapter_text)
# edited_section = f"\n<קטע התחלה={current_chapter} {section.group(1)}/>" + section.group(0)[1:] + f"<קטע סוף={current_chapter} {section.group(1)}/>\n"
# chapter_text = chapter_text[:section.start()] + edited_section + chapter_text[section.end():]
# added_len += len(edited_section) - len(section[0])
# page.text = page.text[:chapter.start() + added_len] + chapter_text + page.text[chapter.end() + added_len:]
# page.save("הוספת תגי קטע")

# edited_chapter = re.sub(r"===(הלכה (.*))===", r"===[[ירושלמי {current_chapter} \g<2>|\g<1>]]===".format(current_chapter = current_chapter), page.text[chapter.start():chapter.end()])
# page.text = page.text[:chapter.start()] + edited_chapter + page.text[chapter.end():]
# page.save("הוספת קישורים לכותרות")

# page.text = re.sub(r"\n\n+", r"\n\n", page.text)
# page.save("תיקון הדיבורים המתחילים")
