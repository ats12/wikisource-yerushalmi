import pywikibot
from pywikibot import textlib
import re
from data import *

site = pywikibot.Site("he", "wikisource")
page = pywikibot.Page(site, "משתמש:הירש אייזנשטיין/פני משה")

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

#the actual code for uploading
def upload_commenter(text, commenter, tractate):
    text = text[text.find("Chapter"):]
    text = wikify(text)
    text = edit_tractate(text, tractate, commenter)
    # if added_len:
    #     page.save("עיצוב לקראת העברה")
    with open(f"{commenter} {tractate} ערוך.txt", "w") as edited_f:
        edited_f.write(text)
    move_tractate(text, tractate, commenter)

"""
for tractate in tractates:
    with open(f"פני משה {tractate}.txt", "r") as comment_f:
        upload_commenter(comment_f.read(), "פני משה", tractate)
"""

def update_templates(text, save_string):
    for tractate in ["ברכות"] + tractates[2:]:
        template_page = pywikibot.Page(site, f"תבנית:מפרשים למסכת ירושלמי {tractate}")
        template_page.text = text.format(tractate=tractate)
        template_page.save(save_string)
