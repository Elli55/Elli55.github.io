# -*- coding: utf-8 -*-
# Sadə statik sayt generatoru.
# Mənbə: src/<dil>/<səhifə>.html (front-matter + səhifə gövdəsi)
# Çıxış: kökdə ingiliscə səhifələr, az/ və de/ alt qovluqlarında tərcümələr.

import os
import re
import html
import sys

# Windows-da stdout cp1252 olanda (məs. boruya yönləndirmədə) Azərbaycan hərfləri ilə print() çökməsin
if hasattr(sys.stdout, "reconfigure"):
	sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
SITE_DIR = os.path.dirname(SRC_DIR)

LANGS = ["en", "az", "de"]

# Hər dilin saytda yerləşdiyi qovluq
LANG_DIR = {
	"en": "",
	"az": "az/",
	"de": "de/",
}

# <html lang="..."> dəyəri
HTML_LANG = {
	"en": "en-GB",
	"az": "az",
	"de": "de",
}

# Ümumi çərçivədəki (header/contact) yazılar
TEXTS = {
	"en": {
		"home": "Home",
		"about": "About",
		"cases": "Case Studies",
		"projects": "Projects/Programs",
		"question": "Have a question?",
		"language": "Language",
	},
	"az": {
		"home": "Ana səhifə",
		"about": "Haqqımda",
		"cases": "Nümunə Analizlər",
		"projects": "Layihələr/Proqramlar",
		"question": "Sualınız var?",
		"language": "Dil",
	},
	"de": {
		"home": "Startseite",
		"about": "Über mich",
		"cases": "Fallstudien",
		"projects": "Projekte/Programme",
		"question": "Haben Sie Fragen?",
		"language": "Sprache",
	},
}


def read_page(path):
	# Faylın əvvəlindəki <!-- ... --> blokunu və gövdəsini ayırır
	text = open(path, "r", encoding="utf-8").read()
	match = re.match(r"<!--\n(.*?)\n-->\n", text, re.S)
	if match is None:
		raise ValueError("Front-matter tapılmadı: " + path)

	info = {}
	for line in match.group(1).split("\n"):
		key, value = line.split(":", 1)
		info[key.strip()] = value.strip()

	body = text[match.end():]
	return info, body


def page_url(lang, rel):
	# Dil seçicisində hədəf URL (kök-absolyut, .html olmadan)
	prefix = LANG_DIR[lang]
	if rel == "index.html":
		return "/" + prefix
	return "/" + prefix + rel[:-5]


def make_page(layout, lang, rel, info, body):
	# Çıxış faylının yolu: məs. az/CaseStudies/Turnover.html
	out_rel = LANG_DIR[lang] + rel
	out_path = os.path.join(SITE_DIR, out_rel.replace("/", os.sep))

	# Sayt kökünə nisbi qovluq sayı: style.css, elli.ico, pdfjs üçün
	out_folder = os.path.dirname(out_rel).replace("\\", "/")
	root = "../" * len([p for p in out_folder.split("/") if p])

	# Öz dil qovluğuna nisbi qovluq sayı: header linkləri üçün
	page_folder = os.path.dirname(rel).replace("\\", "/")
	langroot = "../" * len([p for p in page_folder.split("/") if p])

	texts = TEXTS[lang]

	main_class = ""
	if info.get("main"):
		main_class = ' class="' + info["main"] + '"'

	# PDF skriptləri yalnız front-matter-də "pdf: yes" olan səhifəyə əlavə olunur
	pdf_scripts = ""
	if info.get("pdf") == "yes":
		pdf_scripts = (
			'\t<script src="' + root + 'pdfjs/pdf.js"></script>\n'
			'\t<script src="' + root + 'js/pdf-viewer.js"></script>'
		)

	values = {
		"html_lang": HTML_LANG[lang],
		"title": html.escape(info["title"], quote=False),
		"description": html.escape(info["description"], quote=True),
		"root": root,
		"langroot": langroot,
		"main_class": main_class,
		"content": body.rstrip() + "\n",
		"t_home": html.escape(texts["home"]),
		"t_about": html.escape(texts["about"]),
		"t_cases": html.escape(texts["cases"]),
		"t_projects": html.escape(texts["projects"]),
		"t_question": html.escape(texts["question"]),
		"t_language": html.escape(texts["language"]),
		"href_en": page_url("en", rel),
		"href_az": page_url("az", rel),
		"href_de": page_url("de", rel),
		"active_en": ' class="active-lang" aria-current="page"' if lang == "en" else "",
		"active_az": ' class="active-lang" aria-current="page"' if lang == "az" else "",
		"active_de": ' class="active-lang" aria-current="page"' if lang == "de" else "",
		"pdf_scripts": pdf_scripts,
		"lang": lang,
		"rel": rel,
	}

	page = layout
	for key, value in values.items():
		page = page.replace("{{" + key + "}}", value)

	if "{{" in page:
		print("XƏBƏRDARLIQ: doldurulmamış yer qaldı:", lang, rel)

	if not os.path.isdir(os.path.dirname(out_path)):
		os.makedirs(os.path.dirname(out_path))

	# Repo-dakı fayllar CRLF-dir; LF yazsaq hər build bütün sətirləri dəyişdirir
	open(out_path, "w", encoding="utf-8", newline="\r\n").write(page)


def main():
	layout = open(os.path.join(SRC_DIR, "layout.html"), "r", encoding="utf-8").read()

	# Səhifə siyahısını src/en/ qovluğundan götürürük
	en_dir = os.path.join(SRC_DIR, "en")
	rels = []
	for folder, subfolders, filenames in os.walk(en_dir):
		for filename in sorted(filenames):
			if filename.endswith(".html"):
				path = os.path.join(folder, filename)
				rels.append(os.path.relpath(path, en_dir).replace("\\", "/"))
	rels.sort()

	for lang in LANGS:
		for rel in rels:
			path = os.path.join(SRC_DIR, lang, rel.replace("/", os.sep))
			if not os.path.isfile(path):
				raise SystemExit("Fayl tapılmadı: " + path)
			info, body = read_page(path)
			make_page(layout, lang, rel, info, body)
		print(lang.upper() + ": " + str(len(rels)) + " səhifə yaradıldı")

	print("Hazırdır.")


if __name__ == "__main__":
	main()
