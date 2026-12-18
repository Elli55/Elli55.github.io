# -*- coding: utf-8 -*-
# Sadə statik sayt generatoru.
# Mənbə: src/<dil>/<səhifə>.html (front-matter + səhifə gövdəsi)
# Çıxış: kökdə ingiliscə səhifələr, az/ və de/ alt qovluqlarında tərcümələr.

import os
import re
import html
import json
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

# SEO sabitləri
SITE_URL = "https://doneatelli.com"
OG_IMAGE = SITE_URL + "/Fotos/About/me-900.webp"
LOCALE = {
	"en": "en_GB",
	"az": "az_AZ",
	"de": "de_DE",
}

# Köhnə və yeni slug: köhnə URL-lər meta-refresh ilə yönləndirilir
OLD_SLUG_REL = "CaseStudies/AiBasedIelsCoursMarktAnalys.html"
NEW_SLUG_REL = "CaseStudies/AiBasedIelsCourseMarketAnalysis.html"

# Ümumi çərçivədəki (header/contact) yazılar
TEXTS = {
	"en": {
		"home": "Home",
		"about": "About",
		"cases": "Case Studies",
		"projects": "Projects/Programs",
		"question": "Have a question?",
		"language": "Language",
		"skip": "Skip to main content",
	},
	"az": {
		"home": "Ana səhifə",
		"about": "Haqqımda",
		"cases": "Nümunə Analizlər",
		"projects": "Layihələr/Proqramlar",
		"question": "Sualınız var?",
		"language": "Dil",
		"skip": "Əsas məzmuna keç",
	},
	"de": {
		"home": "Startseite",
		"about": "Über mich",
		"cases": "Fallstudien",
		"projects": "Projekte/Programme",
		"question": "Haben Sie Fragen?",
		"language": "Sprache",
		"skip": "Zum Hauptinhalt springen",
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


def absolute_url(lang, rel):
	return SITE_URL + page_url(lang, rel)


def build_seo_head(lang, rel, info):
	title = info["title"]
	description = info["description"]
	canonical = absolute_url(lang, rel)
	esc_url = html.escape(canonical, quote=True)
	esc_title = html.escape(title, quote=True)
	esc_desc = html.escape(description, quote=True)
	lines = []
	lines.append('<link rel="canonical" href="' + esc_url + '">')
	for code in LANGS:
		lines.append('<link rel="alternate" hreflang="' + code + '" href="' + html.escape(absolute_url(code, rel), quote=True) + '">')
	lines.append('<link rel="alternate" hreflang="x-default" href="' + html.escape(absolute_url("en", rel), quote=True) + '">')
	lines.extend([
		'<meta property="og:type" content="website">',
		'<meta property="og:site_name" content="Elli Verdiyev">',
		'<meta property="og:title" content="' + esc_title + '">',
		'<meta property="og:description" content="' + esc_desc + '">',
		'<meta property="og:url" content="' + esc_url + '">',
		'<meta property="og:locale" content="' + LOCALE[lang] + '">',
		'<meta property="og:image" content="' + OG_IMAGE + '">',
		'<meta property="og:image:width" content="900">',
		'<meta property="og:image:height" content="514">',
		'<meta name="twitter:card" content="summary_large_image">',
		'<meta name="twitter:title" content="' + esc_title + '">',
		'<meta name="twitter:description" content="' + esc_desc + '">',
		'<meta name="twitter:image" content="' + OG_IMAGE + '">',
	])
	data = {
		"@context": "https://schema.org",
		"@graph": [
			{
				"@type": "Person",
				"@id": SITE_URL + "/#person",
				"name": "Alrahman Elli Verdiyev",
				"alternateName": "Elli Verdiyev",
				"url": SITE_URL + "/",
				"image": OG_IMAGE,
				"jobTitle": "Business Analyst",
				"email": "mailto:mr.elrehman@gmail.com",
				"sameAs": [
					"https://www.linkedin.com/in/alrahman-elli-verdiyev/",
					"https://github.com/Elli55",
				],
				"alumniOf": {
					"@type": "CollegeOrUniversity",
					"name": "Osnabrück University of Applied Sciences",
				},
			},
			{
				"@type": "WebSite",
				"@id": SITE_URL + "/#website",
				"url": SITE_URL + "/",
				"name": "Elli Verdiyev",
				"inLanguage": HTML_LANG[lang],
			},
			{
				"@type": "WebPage",
				"@id": canonical + "#webpage",
				"url": canonical,
				"name": title,
				"description": description,
				"inLanguage": HTML_LANG[lang],
				"isPartOf": {"@id": SITE_URL + "/#website"},
				"about": {"@id": SITE_URL + "/#person"},
			},
		],
	}
	json_ld = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
	lines.append('<script type="application/ld+json">' + json_ld + '</script>')
	return ("\n\t").join(lines)


def write_output(path, content):
	folder = os.path.dirname(path)
	if not os.path.isdir(folder):
		os.makedirs(folder)
	open(path, "w", encoding="utf-8", newline="\r\n").write(content)


def write_extras(rels):
	# robots.txt
	robots = "User-agent: *\nAllow: /\n\nSitemap: " + SITE_URL + "/sitemap.xml\n"
	write_output(os.path.join(SITE_DIR, "robots.txt"), robots)

	# sitemap.xml (63 səhifə, hər biri üçün 3 dil + x-default alternativi)
	sm = [
		'<?xml version="1.0" encoding="UTF-8"?>',
		'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
	]
	for rel in rels:
		for lang in LANGS:
			sm.append("\t<url>")
			sm.append("\t\t<loc>" + html.escape(absolute_url(lang, rel), quote=False) + "</loc>")
			for alt in LANGS:
				sm.append('\t\t<xhtml:link rel="alternate" hreflang="' + alt + '" href="' + html.escape(absolute_url(alt, rel), quote=False) + '"/>')
			sm.append('\t\t<xhtml:link rel="alternate" hreflang="x-default" href="' + html.escape(absolute_url("en", rel), quote=False) + '"/>')
			sm.append("\t</url>")
	sm.append("</urlset>")
	write_output(os.path.join(SITE_DIR, "sitemap.xml"), "\n".join(sm) + "\n")

	# Köhnə slug URL-ləri üçün redirect səhifələri (3 dil)
	for lang in LANGS:
		target = absolute_url(lang, NEW_SLUG_REL)
		esc_target = html.escape(target, quote=True)
		redirect = (
			'<!DOCTYPE html>\n'
			'<html lang="' + HTML_LANG[lang] + '">\n'
			'<head>\n'
			'\t<meta charset="UTF-8">\n'
			'\t<title>Redirecting | Elli Verdiyev</title>\n'
			'\t<meta name="robots" content="noindex">\n'
			'\t<link rel="canonical" href="' + esc_target + '">\n'
			'\t<meta http-equiv="refresh" content="0; url=' + esc_target + '">\n'
			'</head>\n'
			'<body>\n'
			'\t<p>This page has moved to <a href="' + esc_target + '">' + esc_target + '</a>.</p>\n'
			'\t<script>window.location.replace("' + target + '");</script>\n'
			'</body>\n'
			'</html>\n'
		)
		out_path = os.path.join(SITE_DIR, (LANG_DIR[lang] + OLD_SLUG_REL).replace("/", os.sep))
		write_output(out_path, redirect)

	# 404.html
	not_found = (
		'<!DOCTYPE html>\n'
		'<html lang="en-GB">\n'
		'<head>\n'
		'\t<meta charset="UTF-8">\n'
		'\t<meta name="robots" content="noindex">\n'
		'\t<title>Page not found | Elli Verdiyev</title>\n'
		'\t<meta name="description" content="The requested page could not be found.">\n'
		'\t<link rel="icon" href="/elli.ico" type="image/x-icon">\n'
		'\t<link rel="stylesheet" href="/style.css" type="text/css">\n'
		'\t<style>.container_dark a { color: #FFFAE5; text-decoration: underline; }</style>\n'
		'</head>\n'
		'<body>\n'
		'\t<a class="skip-link" href="#main">Skip to main content</a>\n'
		'\t<main id="main" class="container_dark">\n'
		'\t\t<div class="content">\n'
		'\t\t\t<h1 class="titles_dark">404 – Page not found</h1>\n'
		'\t\t\t<p class="description_dark">The page you requested does not exist or has been moved.</p>\n'
		'\t\t\t<p class="description_dark"><a href="/" hreflang="en" lang="en">English homepage</a> · <a href="/az/" hreflang="az" lang="az">Azərbaycanca</a> · <a href="/de/" hreflang="de" lang="de">Deutsch</a></p>\n'
		'\t\t</div>\n'
		'\t</main>\n'
		'</body>\n'
		'</html>\n'
	)
	write_output(os.path.join(SITE_DIR, "404.html"), not_found)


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
		"t_skip": html.escape(texts["skip"]),
		"seo_head": build_seo_head(lang, rel, info),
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

	write_extras(rels)
	print("robots.txt, sitemap.xml, 404.html və redirect səhifələri yaradıldı")

	print("Hazırdır.")


if __name__ == "__main__":
	main()
