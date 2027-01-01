# Tərcümə lüğəti və qaydalar

Bu fayl `src/az/` və `src/de/` tərcümələrinin vahid qalması üçün qayda və terminləri saxlayır.
Yeni səhifə əlavə edəndə və ya mətni redaktə edəndə buradakı terminlərə bax.

## 1. Ümumi qaydalar

- **Müraciət forması:** Azərbaycan dilində «**siz**», Alman dilində «**Sie**».
- **Mənbə:** həmişə `src/en/` fayllarıdır. Səhifə strukturu, `class`, `id`, `href`, `src`,
  `srcset`, `alt`-dan başqa bütün atributlar və teq sırası **eynilə** saxlanılır.
- **Tərcümə olunmur:** fayl/qovluq adları, `class`/`id` adları, JS, PDF faylları, Zenodo/DOI
  linki, xarici sayt adları, rəsmi universitet və sertifikat adları, `Master of Science`,
  `Bachelor of Science`, `ESG`, `KPI`, `Power BI`, `WIP`, `ATS`, `HTML`, `Python`, `Gemini`,
  `ChatGPT`, `Claude`, `Google Trends`, `YouTube`, `Udemy`, `Excel`, `Kanban` kimi terminlər.
- **Loqo mətni:** «done at Elli» bütün dillərdə dəyişməz qalır.
- **Şəkil yolları:** `/Fotos/...`, `/pdf/...` kimi kök-absolyut yollar dəyişmir.
- **Daxili linklər:** nisbi linklər (`WhiskeyCase`, `../Projects/EscVol`, `about`) dəyişmir —
  hər dilin qovluğu eyni strukturu təkrarlayır.
- **Front-matter:** `title`, `description` tərcümə olunur; `main` və `pdf` dəyərləri olduğu kimi qalır.
  Ana səhifə başlığı: EN `Elli Verdiyev | Business Analyst Portfolio`, AZ `Elli Verdiyev | Biznes Analitiki Portfeli`,
  DE `Elli Verdiyev | Business-Analyst-Portfolio`. Bütün digər səhifələrdə `title` `… | Elli Verdiyev` ilə bitir.
- **Alt mətnləri:** tərcümə olunur, generik mətn olmamalıdır (şəkil nə göstərirsə onu təsvir et).
  Hər `<img>` elementində `alt` ilə yanaşı faylın həqiqi ölçülərindən `width` və `height` atributları da olmalıdır.
- **Rəqəmlər, faizlər, tarixlər:** mətn daxilində olduğu kimi (məs. `19%`, `2026`,
  `23 participants` → AZ «23 iştirakçı», DE «23 Teilnehmende»).
- **Sitatlar və adlar:** «0.(9) = 1», «Dees, J. G. (1998)» kimi sitat və istinadlar orijinal qalır.
  Məhsul idarəetməsi haqqındakı deyim şəxsə aid edilmir: EN «There is a saying that “product management is like
  managing a company inside a company”.», AZ «Bir deyim var: “məhsul idarəetməsi şirkət daxilində şirkət idarə etməyə bənzəyir”.»,
  DE «Es gibt den Satz: „Produktmanagement ist wie die Führung eines Unternehmens in einem Unternehmen“.»

## 2. Ümumi UI mətnləri

| EN | AZ | DE |
|---|---|---|
| Home | Ana səhifə | Startseite |
| About | Haqqımda | Über mich |
| Case Studies | Nümunə Analizlər | Fallstudien |
| Projects/Programs | Layihələr/Proqramlar | Projekte/Programme |
| Read More | Ətraflı | Mehr erfahren |
| Have a question? | Sualınız var? | Haben Sie Fragen? |
| Download | Yüklə | Herunterladen |
| Previous / Next | Əvvəlki / Sonrakı | Zurück / Weiter |
| Page X / Y | Səhifə X / Y | Seite X / Y |
| Zoom in / Zoom out | Yaxınlaşdır / Uzaqlaşdır | Vergrößern / Verkleinern |
| What am I working on now? | Hazırda nə ilə məşğulam? | Was mache ich gerade? |
| What is this page and who am I? | Bu səhifə nədir və mən kiməm? | Was ist diese Seite und wer bin ich? |
| Which Case Studies? | Hansı nümunə analizlər? | Welche Fallstudien? |
| What are the Projects? | Layihələr hansılardır? | Welche Projekte gibt es? |
| My last academic work | Son akademik işim | Meine letzte akademische Arbeit |
| Education | Təhsil | Ausbildung |
| DEV Programs | DEV Proqramları | DEV-Programme |
| Social/Educational Programs | Sosial/Təhsil proqramları | Soziale/Bildungsprogramme |
| Commercial Projects | Kommersiya layihələri | Kommerzielle Projekte |

## 3. Terminlər

| EN | AZ | DE |
|---|---|---|
| case study | nümunə analiz | Fallstudie |
| business analyst | biznes analitiki | Business Analyst |
| data-driven | məlumat əsaslı | datengetrieben |
| decision-making | qərar qəbulu | Entscheidungsfindung |
| stakeholder | maraqlı tərəf | Stakeholder |
| dataset | məlumat dəsti | Datensatz |
| dashboard | panel | Dashboard |
| employee turnover | kadr dövriyyəsi | Mitarbeiterfluktuation |
| market entry | bazara giriş | Markteintritt |
| revenue | gəlir | Umsatz |
| pricing | qiymətləndirmə | Preisgestaltung |
| supply chain | təchizat zənciri | Lieferkette |
| agile | çevik | agil |
| social business | sosial biznes | Sozialunternehmen |
| social enterprise | sosial müəssisə | Sozialunternehmen |
| circular economy | dövri iqtisadiyyat | Kreislaufwirtschaft |
| crowdfunding | kraudfəndinq | Crowdfunding |
| volunteering | könüllülük | Freiwilligendienst |
| hackathon | hakaton | Hackathon |
| mixology | miksologiya | Mixologie |
| bartending | barmenlik | Barkeeper-Tätigkeit |
| portfolio | portfel | Portfolio |
| sentiment analysis | sentiment analizi | Sentimentanalyse |
| KPI | KPI | KPI |
| insight | insayt / nəticə | Erkenntnis |
| finding | tapıntı / nəticə | Befund / Ergebnis |
| recommendation | tövsiyə | Empfehlung |
| target audience | hədəf auditoriya | Zielgruppe |
| brand | brend | Marke |
| retail | pərakəndə satış | Einzelhandel |
| wholesale | topdansatış | Großhandel |
| distribution channel | paylama kanalı | Vertriebskanal |
| growth | artım | Wachstum |
| conversion | konversiya | Conversion |
| retention | saxlanma | Kundenbindung / Retention |
| competitor | rəqib | Wettbewerber |
| benchmark | müqayisə bazası | Benchmark |
| syllabus / curriculum | tədris proqramı | Lehrplan |
| workshop | seminar / vorkşop | Workshop |
| facilitator | moderator / fasilitator | Moderator/in |
| NGO | QHT | NGO |
| resume / CV | rezume | Lebenslauf |

### Rəsmi adlar (olduğu kimi saxlanılır, AZ üçün ilk xatırlamada mötərizədə izah oluna bilər)

- Osnabrück University of Applied Sciences (AZ: Osnabrück Tətbiqi Elmlər Universiteti; DE: Hochschule Osnabrück)
- Food Industry Management (AZ: Qida Sənayesində İdarəetmə; DE: Lebensmittelwirtschaft) — hazırkı magistr proqramı
- International Master of AgroManagement — fasiləyə qədərki proqram, adı dəyişməzdir
- IU International University (DE: IU Internationale Hochschule)
- Weihenstephan-Triesdorf University of Applied Sciences (DE: Hochschule Weihenstephan-Triesdorf)
- Azerbaijan State Agrarian University (AZ: Azərbaycan Dövlət Aqrar Universiteti; DE: Staatliche Agraruniversität Aserbaidschan)
- German Savings Banks Foundation for International Cooperation (DE: Sparkassenstiftung für internationale Kooperation)
- European Solidarity Corps (AZ: Avropa Həmrəylik Korpusu; DE: Europäisches Solidaritätskorps)
- MONOPATIA ALLILEGGIIS (Solidarity Tracks) — dəyişməz
- YesHub / YesHub Magazine — dəyişməz
- Erasmus+ — dəyişməz
- INQUA Institute — dəyişməz
- Gazi University (DE: Gazi-Universität; AZ: Qazi Universiteti)
- IdeyaQazandı 2018 — dəyişməz

## 4. Yoxlanılmalı qeydlər (sənin təsdiqin üçün)

- `about.html` esse­sindəki «0.(9) = 1» — riyazi ifadə olduğu kimi saxlanılıb.
- Məhsul idarəetməsi haqqındakı deyim ümumi deyim kimi verilir, şəxsə aid edilmir (əvvəlki «Ms. Nelli Weiß» istinadı çıxarılıb).
- `AiBasedIelsCourseMarketAnalysis` səhifəsindəki `code-text` bloklarındaki uzun ingiliscə
  hesabat mətnləri də tərcümə olunub (texniki qeydlər olduğu kimi qalır: `Gemini-3-flash-preview`,
  `Claude Sonnet 4.6 Extended`, `YouTube Data API v3`).
- `index.html`-dəki PDF başlığı: «My last academic work» — səhifədəki PDF ingiliscədir,
  bütün dillərdə eyni PDF göstərilir.
- `WhiskeyCase` məlumat dəsti sintetikdir və süni intellektlə yaradılıb; real brend və ya təsdiqlənmiş bazar
  məlumatı kimi təqdim olunmur. ROI rəqəmləri və benchmark iddiaları mətndən çıxarılıb.

## 5. Kanonik sidebar/ketqoriya adları (3 dildə eyni qalsın)

Sidebar (`class="chois-template"`) link mətnləri bütün səhifələrdə eyni yazılmalıdır:

| href | EN | AZ | DE |
|---|---|---|---|
| YoutubeCommentAnalyse | YouTube Comment Analysis | YouTube şərh analizi | YouTube-Kommentaranalyse |
| AmazoneProductAnalyse | Amazon Product Analysis | Amazon məhsul analizi | Amazon-Produktanalyse |
| ProgressingApp | Progressing App | Progressing App | Progressing App |
| ContentManagement | Content Management | Kontent idarəetməsi | Content-Management |
| hackathon | LoopLab Hackathon | LoopLab hakatonu | LoopLab Hackathon |
| EscVol | ESC Volunteering | ESC könüllülüyü | ESC-Freiwilligendienst |
| HighProfiling | Career Strategy & High Profiling® | Karyera strategiyası və High Profiling® | Career Strategy & High Profiling® |
| Communication | Communication Power | Ünsiyyət gücü | Communication Power |
| Lead | Leadership Program | Liderlik proqramı | Leadership-Programm |
| Save | Savings Game | Əmanət oyunu | Savings Game |
| BeSavad | Be!Savad | Be!Savad | Be!Savad |
| AcOldun | Ac Oldun? | Ac Oldun? | Ac Oldun? |
| SocialBusiness | Social Business Content | Sosial biznes kontenti | Social-Business-Inhalte |
| AiBasedIelsCourseMarketAnalysis | AI-Based IELTS Market Analysis | AI əsaslı IELTS bazar analizi | KI-basierte IELTS-Marktanalyse |
| HasetalDestillerieGmbH | Hasetal Destillerie GmbH | Hasetal Destillerie GmbH | Hasetal Destillerie GmbH |
| WhiskeyCase | Whiskey Product | Viski məhsulu | Whiskey-Produkt |
| Turnover | Turnover | Kadr dövriyyəsi | Mitarbeiterfluktuation |
| RecruitingKanban | Recruiting-Kanban | Rekrutinq-Kanban | Recruiting-Kanban |
| SylterFish | Sylter Fish | Sylter Fish | Sylter Fisch |

Kateqoriya başlıqları (`<p class="head_of_choises">`, başlıq deyil): EN `DEV Programs`, `Social/Educational Programs`,
`Commercial Projects`; AZ `DEV Proqramları`, `Sosial/Təhsil proqramları`, `Kommersiya layihələri`;
DE `DEV-Programme`, `Soziale/Bildungsprogramme`, `Kommerzielle Projekte`.

Qeydlər:
- `WhiskeyCase` səhifəsindəki şəkil yolu kök-absolyutdur:
  `/Fotos/Casestudies/Whiskey/ProductAtributs.png`.
- DE `Projects/Lead.html` başlığındakı «Winter Leadership School 2018» rəsmi tədbir adı kimi saxlanılıb.
- `about.html` şəklində `alt="Alrahman Elli Verdiyev"` şəxsi ad olduğu üçün dəyişməzdir.
- DE `YoutubeCommentAnalyse` səhifəsində mənbədəki tək «ä» simvolu və `^` işarəsi mətn xətası
  kimi çıxarılıb; AZ versiyada mənbə qüsuru olduğu kimi saxlanılıb.

