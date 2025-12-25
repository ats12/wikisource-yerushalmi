"""
old code that eventually became into the final version,
kept for reference
"""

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
