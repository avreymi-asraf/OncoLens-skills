# Digital corpora, APIs, licensing and AI tooling for halakhic, hashkafic and responsa texts (as of 5 December 2026)

Every URL below was accessed or checked on 5 Dec 2026 unless another date is given. "Own test" means an API call or file analysis I ran on 5 Dec 2026; the URL called is given as the source.

## Which halakhic and hashkafic sources are available as clean, structured, machine-readable text, under which licenses, and via which APIs or bulk downloads?

### Takeaway
Sefaria is the only large corpus that is structured, openly licensed and built around an API. It holds about 383M words, offers keyless REST and MCP access, and publishes a monthly bulk export on GCS plus Hugging Face datasets. However, its licensing is set per version: classical Hebrew editions are mostly Public Domain, while many modern works and translations are CC-BY-NC or "unknown", and Sefaria says "unknown" should be treated as non-commercial. The main open complements are:
- the Dicta Library: 1,205 OCR'd books, 415 of them responsa, CC BY-SA 4.0, bulk download from GitHub;
- Hebrew Wikisource: CC BY-SA 4.0 / GFDL.

Almost everything else is non-commercial, personal-use-only, or available only with permission. That includes the Otzaria library (which now explicitly bans LLM use), Torat Emet, Mechon Mamre, Al-HaTorah, Chabad.org, HebrewBooks and the big Q&A sites.

### Cited Findings

#### Sefaria: scale and licensing model
- Sefaria has "a library of 383 million words and over 1 million monthly users" (May 2026). — [eJewishPhilanthropy, 21 May 2026](https://ejewishphilanthropy.com/as-ai-spreads-jewish-groups-grapple-with-what-it-means-for-torah-study/)
- The table of contents returned by `GET /api/index` had about 6,677 index titles (own count). — [Sefaria /api/index](https://www.sefaria.org/api/index)
- Licensing rules (page updated 30 Nov 2026):
  - every version (edition or translation) has its own license;
  - the links dataset is CC-BY;
  - texts with license "unknown" should be treated as CC-BY-NC;
  - the code is GPL-3.0;
  - the "Sefaria" name and logo are trademarks.
  
  Sources: [Sefaria: Copyright and Data Use](https://developers.sefaria.org/docs/usage-of-our-name-and-logo); [Sefaria-Project LICENSE.md](https://github.com/Sefaria/Sefaria-Project/blob/master/LICENSE.md)
- Community translations are "in the commons (with a CC0 license)", while printed editions "may carry a more restrictive license". The licenses in use are Public Domain, CC0, CC-BY and CC-BY-NC. — [Sefaria General FAQ](https://developers.sefaria.org/docs/general-faq); see also [Help Center: licensing](https://help.sefaria.org/hc/en-us/articles/18490043237148-How-to-Find-and-Understand-Licensing-or-Copyright-Information)
- `GET /api/texts/versions/{index}` returns, per version: `license`, `versionTitle`, `versionSource`, `digitizedBySefaria`, `status`, `method`, `versionNotes`, `purchaseInformationURL`, `isSource`, `isPrimary`, `actualLanguage`, and other fields. — own test [versions: Teshuvot HaRosh](https://www.sefaria.org/api/texts/versions/Teshuvot%20HaRosh); [Versions API doc](https://developers.sefaria.org/reference/get-versions)
- Own tally of version licenses over all 102 Responsa index entries plus 25 sampled halakha and thought works:
  - Hebrew: Public Domain 109; unknown 39; CC-BY-NC 14; CC-BY 9; CC-BY-SA 7; CC0 3.
  - "en" (this includes some French, Spanish, Portuguese and Italian versions stored under `en`): unknown 75; CC0 65; CC-BY 33; Public Domain 10; blank 8; CC-BY-NC 7; CC-BY-SA 5.
  
  Source: own test via [versions API](https://www.sefaria.org/api/texts/versions/Teshuvot%20Maharam)
- Sample per-version licenses for core works:
  - Mishneh Torah: Touger translation CC-BY-NC; Nataf translation CC-BY; Hebrew from Torat Emet CC-BY-NC; Hebrew from Wikisource CC-BY-SA.
  - Kehot's Tanya and Shulchan Arukh HaRav: CC-BY-NC.
  - Peninei Halakhah (19 vols, Hebrew and English, Yeshivat Har Bracha): CC-BY-NC.
  - Gray Matter I–IV (Jachter): CC-BY.
  - Contemporary Halakhic Problems I–VI (Bleich): unknown.
  - Nefesh HaChayim (Moskowitz translation): CC-BY-NC.
  - Mesillat Yesharim and Duties of the Heart (Sebag translations): CC-BY.
  
  Source: own test, [Sefaria versions API](https://www.sefaria.org/api/texts/versions/Teshuvot%20HaRosh) (same endpoint per title)

#### Sefaria: halakha and hashkafa holdings (table of contents, 5 Dec 2026)
- **Halakhah:** 2,173 index entries, 1,847 of them Mishneh Torah commentaries by 54 commentators.
  - Tur with Bach, Beit Yosef, Darkhei Moshe, Drisha and Prisha.
  - Shulchan Arukh (four sections) with about 70 commentaries: Magen Avraham, Taz, Shakh, Mishnah Berurah, Biur Halacha, Kaf HaChayim (OC/YD), Ketzot HaChoshen, Pitchei Teshuva, R. Akiva Eiger and others.
  - Shulchan Arukh HaRav, Chayei Adam, Chokhmat Adam, Kitzur SA, Arukh HaShulchan, Ben Ish Hai, Sefer HaChinukh, Minchat Chinukh, Sefer HaMitzvot, SMaG, SMaK, Yereim, Chafetz Chaim.
  - Modern: Peninei Halakhah, Contemporary Halakhic Problems, Gray Matter, Rabbinic Authority I–V, Nishmat Adam.
  
  Source: [Sefaria /api/index](https://www.sefaria.org/api/index)
- **Jewish Thought (142 entries):** Kuzari, Guide for the Perplexed, Emunot veDeot, Sefer HaIkkarim, Ohr Hashem, Derekh Hashem, Maharal, Nefesh HaChayim, Rav Kook (Orot etc.), Kol Dodi Dofek, 20 works by R. Jonathan Sacks, 13 by Eliezer Berkovits, R. Amiel, and Hirsch's Horeb and Nineteen Letters.
- **Musar (42 entries):** Mesillat Yesharim, Orchot Tzadikim, Sha'arei Teshuvah, Pele Yoetz, Shemirat HaLashon, Shelah. — [Sefaria /api/index](https://www.sefaria.org/api/index)

#### Sefaria API (base `https://www.sefaria.org`)
- Documented read endpoints need no API key or auth, and no rate-limit headers appeared in my tests. — own test [v3 texts call](https://www.sefaria.org/api/v3/texts/Teshuvot_HaRosh.1.1?version=hebrew&version=english)
- Machine-readable doc index: [llms.txt](https://developers.sefaria.org/llms.txt). Spec: [openAPI.json](https://github.com/Sefaria/Sefaria-Project/blob/master/docs/openAPI.json).

| Endpoint | Returns / key parameters | Doc |
|---|---|---|
| `GET /api/v3/texts/{tref}` | Text for a Ref. `version` can be repeated (e.g. `version=hebrew&version=english`, or `{language}\|{versionTitle}`). Other params: `fill_in_missing_segments`, `return_format`. Warning codes: 101 APINoVersion, 102 APINoLanguageVersion, 103 APINoSourceText, 104 APINoTranslationText | [Texts v3](https://developers.sefaria.org/reference/get-v3-texts) |
| `GET /api/texts/versions/{index}` | All versions with license and provenance metadata | [Versions](https://developers.sefaria.org/reference/get-versions) |
| `GET /api/index` | Full table of contents. Sefaria calls this "a large and rarely changing request", so cache it | [Table of Contents](https://developers.sefaria.org/reference/get-index) |
| `GET /api/v2/raw/index/{title}`, `GET /api/index/{title}` | Index record and schema: simple vs complex, node names, alternative titles | [Index v2](https://developers.sefaria.org/reference/get-v2-index) |
| `GET /api/related/{tref}` | Links, sheets, notes, media, manuscripts and topics in one call (`with_sheet_links`) | [Related](https://developers.sefaria.org/reference/get-related) |
| `GET /api/links/{tref}` | Intertextual links (`with_text`, `with_sheet_links`, `category`, `categories`) | [Links](https://developers.sefaria.org/reference/get-links.md) |
| `GET /api/name/{name}` | Autocomplete and ref detection (`is_ref`); params `limit`, `type` | [Name](https://developers.sefaria.org/reference/get-name.md) |
| `GET /api/bulktext/{refs}` | Many refs at once, pipe-delimited | [Bulk Text](https://developers.sefaria.org/reference/get-bulktext.md) |
| `GET /api/words/{word}` | Dictionary lookup (Jastrow, BDB, etc.) | [Words](https://developers.sefaria.org/reference/get-words) |
| `GET /api/calendars` | Learning schedules (`diaspora`, `custom`, `year`, `month`, `day`, `timezone`) | [Calendars](https://developers.sefaria.org/reference/get-calendars.md) |
| Manuscripts, Counts, Word Count for Version, Link Summary, Shape, Topics, Terms | Supporting metadata | [llms.txt index](https://developers.sefaria.org/llms.txt) |
| `POST /api/find-refs` | Extracts citations from free text (the Linker backend). Asynchronous: returns HTTP 202 with a `task_id`; poll the async-task endpoint | [Find Refs](https://developers.sefaria.org/reference/post-find-refs.md); [Async Task API](https://developers.sefaria.org/docs/async-task-api.md) |
| `POST /api/search-wrapper` | Elasticsearch proxy. Body fields: `query`, `type` (text/sheet), `field` (`exact` or `naive_lemmatizer`), `filters` + `filter_fields` (category path), `size`, `start`, `slop`, `sort_fields` (`comp_date`, `order`, `pagerank`...), `sort_method`, `source_proj` | [Search Wrapper](https://developers.sefaria.org/reference/post-search-wrapper.md); [Search API](https://developers.sefaria.org/docs/search-api.md) |

#### Sefaria Ref system, Linker and chunker
- **Ref syntax:**
  - a Ref is a title (any English or Hebrew title variant) plus a section string;
  - separators are `.`, `,`, `:` or a space; ranges use `-`;
  - Talmud dafs are written like `31a`;
  - commentary refs add a level ("Rashi on Genesis 1:2:1");
  - spaces may be written as `_` but not as `-`.
  
  Source: [Text References](https://developers.sefaria.org/docs/text-references)
- The Ref parser does not handle ibid ("שם"), dibbur-hamatchil references, chapter names, or citations embedded in running prose. — [Text References](https://developers.sefaria.org/docs/text-references)
- Hebrew refs resolve: `שו"ת חתם סופר, אורח חיים קכא` maps to "Responsa Chatam Sofer, Orach Chayim 121". — own test [v3 Hebrew ref](https://www.sefaria.org/api/v3/texts/%D7%A9%D7%95%22%D7%AA%20%D7%97%D7%AA%D7%9D%20%D7%A1%D7%95%D7%A4%D7%A8%2C%20%D7%90%D7%95%D7%A8%D7%97%20%D7%97%D7%99%D7%99%D7%9D%20%D7%A7%D7%9B%D7%90?version=hebrew)
- Complex texts have named nodes. For example, Teshuvot Maharam has separate Cremona, Prague, Lemberg and Berlin Edition nodes. — own test [raw index](https://www.sefaria.org/api/v2/raw/index/Teshuvot_Maharam); [Structure of a complex text](https://developers.sefaria.org/docs/the-structure-of-a-complex-text.md)
- The Linker is a free JavaScript plugin that turns citations on outside sites into Sefaria links. It is used by "hundreds of websites and blogs", including My Jewish Learning, Times of Israel and the OU. — [Sefaria AI page](https://www.sefaria.org/ai); [Linker](https://www.sefaria.org/linker)
- Linker v3 replaced regex citation detection with "a CNN-based ML model", "available on HuggingFace". — [Dev Digest, Sept 2024](https://developers.sefaria.org/docs/september-2024.md); [Linker v3](https://developers.sefaria.org/docs/linker-v3.md); [Linker API](https://developers.sefaria.org/docs/linker-api.md); [The Disambiguator](https://developers.sefaria.org/docs/the-disambiguator.md)
- Patot is Sefaria's open-source Hebrew/English-aware semantic chunker. It uses Gemini embeddings and a three-pass pipeline, and never splits a Sefaria segment. — [Sefaria/patot](https://github.com/Sefaria/patot); [Patot doc](https://developers.sefaria.org/docs/patot.md)

#### Sefaria bulk data
- **Sefaria-Export:**
  - about 26 GB and 85K files in the public GCS bucket `gs://sefaria-export` (no auth);
  - top-level folders: `json/`, `txt/`, `cltk-full/`, `cltk-flat/`, `schemas/`, `links/links0.csv`–`links12.csv`, plus `table_of_contents.json`;
  - one `merged.json` / `merged.txt` per text and language;
  - `books.json` is regenerated monthly, on the 2nd;
  - the git history moved to Sefaria-Export-Archive in Sept 2026.
  
  Sources: [Sefaria-Export README](https://github.com/Sefaria/Sefaria-Export); [Sefaria-Export-Archive](https://github.com/Sefaria/Sefaria-Export-Archive); example file [Genesis/English/merged.json](https://storage.googleapis.com/sefaria-export/json/Tanakh/Torah/Genesis/English/merged.json)
- Dev Digest Issue 8 (29 Apr 2026) covers the export's move to GCS. It also says dictionary data (Jastrow, BDB) currently has "no straightforward way to export". — [Dev Digest, Apr 2026](https://developers.sefaria.org/docs/sefaria-export-a-data-puzzle-and-deep-wiki.md)
- **Official Hugging Face datasets:**
  - `Sefaria/hebrew_library`: 3,549,020 rows, 7.67 GB, tagged gpl-3.0; row metadata includes ref, versionTitle, dataQuality and pagerank. — [HF](https://huggingface.co/datasets/Sefaria/hebrew_library)
  - `Sefaria/Rabbinic-Hebrew-English-Pairs`: 3,708 pairs, CC-BY-4.0. — [HF](https://huggingface.co/datasets/Sefaria/Rabbinic-Hebrew-English-Pairs)
  - `Sefaria/Rabbinic-Embedding-Leaderboard`. — [HF](https://huggingface.co/datasets/Sefaria/Rabbinic-Embedding-Leaderboard)
  - `Sefaria/database_export`: an older json/txt export, including a Responsa folder. — [HF](https://huggingface.co/Sefaria/database_export/tree/main/txt/Responsa)
- **Third-party re-packagings with self-declared licenses:**
  - `tdw419/sefaria-raw-texts` (claims CC-BY-NC 3.0) — [HF](https://huggingface.co/datasets/tdw419/sefaria-raw-texts)
  - `RockyCo/jude-judaic-data` (claims MIT) — [HF](https://huggingface.co/datasets/RockyCo/jude-judaic-data)
  - `NuBerea/rabbinica` (gated, licenses set per config) — [HF](https://huggingface.co/datasets/NuBerea/rabbinica)
  - `NHLOCAL/judaic-texts-corpus` (derived from Otzaria; 9,545 rows, 1.78 GB) — [HF](https://huggingface.co/datasets/NHLOCAL/judaic-texts-corpus)

#### Sefaria MCP servers
- Sefaria runs two official MCP servers, both without auth:
  - Developers MCP at `https://developers.sefaria.org/mcp`, for the documentation;
  - Texts MCP at `https://chat.sefaria.org/mcp`.
  
  The page (updated 3 Dec 2026) says a paid Claude or ChatGPT plan is needed to add them as connectors. — [The Sefaria MCP](https://developers.sefaria.org/docs/the-sefaria-mcp)
- **Conflict:** the repository README tells clients to use `https://mcp.sefaria.org/mcp` (streamable HTTP, stateless; legacy `/sse`). — [Sefaria/sefaria-mcp](https://github.com/Sefaria/sefaria-mcp)
- The server has 14 tools: `get_text`, `text_search`, `get_current_calendar`, `get_links_between_texts`, `search_in_book`, `search_in_dictionaries`, `get_english_translations`, `get_topic_details`, `clarify_name_argument`, `clarify_search_path_filter`, `get_text_or_category_shape`, `get_text_catalogue_info`, `get_available_manuscripts`, `get_manuscript_image`. — [sefaria-mcp README](https://github.com/Sefaria/sefaria-mcp)

#### Dicta Library (Dicta, the Israel Center for Text Analysis)
- The download repository's `books.json` lists 1,205 books. Each record has `textFileURL`, `nikudMetegFileURL`, `OCRDataURL`, `printYear`, `printLocation`, `author` and `category`. The license is CC BY-SA 4.0. — [Dicta-Library-Download](https://github.com/Dicta-Israel-Center-for-Text-Analysis/Dicta-Library-Download); [books.json](https://raw.githubusercontent.com/Dicta-Israel-Center-for-Text-Analysis/Dicta-Library-Download/main/books.json); file host [files.dicta.org.il/library-1-0](https://files.dicta.org.il/library-1-0/); reader [library.dicta.org.il](https://library.dicta.org.il)
- 415 of the 1,205 books are responsa: 328 Acharonim (West), 77 Acharonim (East), 8 Rishonim, 2 Geonim. Print years run 1726–1982 overall and 1726–1952 for responsa. — own analysis of [books.json](https://raw.githubusercontent.com/Dicta-Israel-Center-for-Text-Analysis/Dicta-Library-Download/main/books.json)
- The texts come from automated OCR plus AI processing: Rashi-script conversion, added nikud, punctuation and abbreviation expansion. Dicta warns that errors are possible. — [Dicta Library](https://library.dicta.org.il); [README](https://raw.githubusercontent.com/Dicta-Israel-Center-for-Text-Analysis/Dicta-Library-Download/main/README.md)
- **Discrepancy:** the README describes "100+" books, but `books.json` has 1,205 entries. — [README](https://raw.githubusercontent.com/Dicta-Israel-Center-for-Text-Analysis/Dicta-Library-Download/main/README.md)

#### Hebrew Wikisource
- 262,544 text units according to the main-page counter; the project started in Aug 2004. — [he.wikisource main page](https://he.wikisource.org/wiki/%D7%A2%D7%9E%D7%95%D7%93_%D7%A8%D7%90%D7%A9%D7%99)
- Licensed CC BY-SA 4.0 and GFDL. The site's copyright policy uses the life+70 rule. — [ויקיטקסט:זכויות יוצרים](https://he.wikisource.org/wiki/%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98:%D7%96%D7%9B%D7%95%D7%99%D7%95%D7%AA_%D7%99%D7%95%D7%A6%D7%A8%D7%99%D7%9D)
- The responsa category includes Avnei Nezer, Chavot Yair, Chakham Tzvi, Noda BiYehuda, Sha'agat Aryeh, She'ilat Yaavetz, Maharshal, Maharashdam, Tashbetz, Rashba, Rivash, Teshuvot Rashi, Rosh, Mabit, and Radbaz (marked incomplete). — [קטגוריה:שו"ת](https://he.wikisource.org/wiki/%D7%A7%D7%98%D7%92%D7%95%D7%A8%D7%99%D7%94:%D7%A9%D7%95%22%D7%AA); [שו"ת רדב"ז](https://he.wikisource.org/wiki/%D7%A9%D7%95%22%D7%AA_%D7%A8%D7%93%D7%91%22%D7%96)
- Some texts were imported from Sefaria, e.g. Rivash. — [תשובות ריב"ש](https://he.wikisource.org/wiki/%D7%AA%D7%A9%D7%95%D7%91%D7%95%D7%AA_%D7%A8%D7%99%D7%91%22%D7%A9)

#### Other libraries, apps and APIs (terms checked 5 Dec 2026)

| Resource | Access | License / terms (verbatim gist) | Source |
|---|---|---|---|
| Otzaria library (GitHub `Otzaria/otzaria-library`) | GitHub bulk; offline Otzaria app | Now under "Personal Use License 1.0": no organizational or public use, and no API or LLM use without written permission (earlier versions were CC BY-NC-SA 4.0). App code is Unlicense | [otzaria-library](https://github.com/Otzaria/otzaria-library); [LICENSE](https://github.com/Otzaria/otzaria-library/blob/main/LICENSE); [otzaria.org/license](https://otzaria.org/license); [app repo](https://github.com/sivan22/otzaria) |
| Otzaria's upstream-source list | README | Sefaria listed as "GPL-3.0" (inaccurate: Sefaria texts are licensed per version); Dicta CC BY-SA 4.0; Pninim GFDL 1.3; Torat Emet CC BY-NC-SA 2.5; Wikisource; wikiJewishBooks (permission only); Tashma (all rights reserved); NLI/Friedberg CC BY-NC-SA 4.0; Or Breslev; Yam HaHachma; Beit Aharon VeYisrael (permission only) | [otzaria-library README](https://github.com/Otzaria/otzaria-library) |
| Torat Emet | Windows freeware download | Books marked as from Wikisource are GFDL; all others CC BY-NC-SA 2.5 (non-commercial) | [Torat Emet copyrights](https://www.toratemetfreeware.com/contents/copyrights2.html) |
| Mechon Mamre | Web | All material is copyrighted; for private study and teaching only; short quotations allowed | [mechon-mamre.org/copy.htm](https://mechon-mamre.org/copy.htm) |
| Al-HaTorah | Web | Personal and educational use only; no robots or spiders; no copying without written consent (terms dated 2012). Credits include Mosad HaRav Kook and Daat | [Terms of Use](https://alhatorah.org/About:Terms_of_Use); [Credits](https://alhatorah.org/About:Credits) |
| Chabad.org | Web | Republishing requires contacting Chabad.org; forwarding unmodified with credit is allowed | [Copyright Policy](https://www.chabad.org/library/article_cdo/aid/77062/jewish/Copyright-Policy.htm) |
| National Library of Israel Open Library | Search API `https://api.nli.org.il/openlibrary/search?api_key={KEY}&query=title,exact,...` (key required; a guest key exists). IIIF Presentation `http://iiif.nli.org.il/IIIFv21/{id}/manifest` or `.../DOCID/{DOCID}/manifest`. IIIF Image `https://iiif.nli.org.il/IIIFv21/{identifier}/{region}/{size}/{rotation}/{quality}.{format}` | "Use may be subject to copyright" | [Open Library](https://www.nli.org.il/en/research-and-teach/open-library); [Search API](https://www.nli.org.il/en/research-and-teach/open-library/search-api); [Image API](https://www.nli.org.il/en/research-and-teach/open-library/image-api); [api.nli.org.il](https://api.nli.org.il/) |
| Ktiv (NLI manuscripts) | Web, IIIF | About 95% of known Hebrew manuscripts, mostly as microfilm copies; image permissions are set by the holding library | [Ktiv about](https://www.nli.org.il/en/discover/manuscripts/hebrew-manuscripts/about); [reproductions](https://www.nli.org.il/en/at-your-service/copyright-service/manuscript-reproductions) |
| Jastrow and BDB on Sefaria | `GET /api/words/{word}`; MCP `search_in_dictionaries`; not in the bulk export | Per-version license (not checked) | [Words](https://developers.sefaria.org/reference/get-words); [Dev Digest Apr 2026](https://developers.sefaria.org/docs/sefaria-export-a-data-puzzle-and-deep-wiki.md) |

#### Online Q&A corpora
- **Kipa** (including "שאל את הרב"): terms updated 24 Aug 2025; all rights reserved; automated scraping prohibited. — [Kipa terms](https://www.kipa.co.il/%d7%aa%d7%a0%d7%90%d7%99-%d7%a9%d7%99%d7%9e%d7%95%d7%a9/)
- **Yeshiva.org.il** (Kiryat HaYeshiva, Beit El): the terms page grants no open license. — [yeshiva.org.il/terms](https://www.yeshiva.org.il/terms)
- **Din.org.il:** its rabbis answered that books in the Otzar HaChochma and Bar-Ilan databases remain under copyright. — [din.org.il, 5 Jul 2023](https://din.org.il/2023/07/05/%D7%96%D7%9B%D7%95%D7%99%D7%95%D7%AA-%D7%99%D7%95%D7%A6%D7%A8%D7%99%D7%9D-%D7%91%D7%A1%D7%A4%D7%A8-%D7%A9%D7%A0%D7%9E%D7%A6%D7%90-%D7%91%D7%9E%D7%90%D7%92%D7%A8%D7%99%D7%9D-%D7%AA%D7%95%D7%A8%D7%A0/)
- Sefaria built its chatbot evaluation set partly from questions scraped from Nishmat and Mi Yodeya, plus about 400 beta testers. — [Getting evals right for a Jewish AI chatbot](https://developers.sefaria.org/docs/getting-evals-right-for-a-jewish-ai-chatbot)

### Inferences
- A commercial skill should ingest only Sefaria versions whose `license` is Public Domain, CC0, CC-BY or CC-BY-SA. It should exclude CC-BY-NC and "unknown" (following Sefaria's own rule), filter at ingestion with the versions API, and store `versionTitle`, `versionSource` and `license` on every chunk so it can generate attribution.
- CC BY-SA sources (Dicta Library, Wikisource, some Sefaria versions) require attribution, and share-alike for any adapted text that is redistributed. Keeping quotations short and attributed limits exposure. Whether model outputs count as adaptations is unresolved.
- The `gpl-3.0` tag on `Sefaria/hebrew_library` should not be read as the text license: Sefaria's own policy makes the per-version licenses govern. The MIT and CC labels on third-party re-uploads cannot override upstream licenses.
- The Otzaria library is effectively off-limits for AI ingestion under its new license, even though the Otzaria MCP server code is MIT. HebrewBooks, Al-HaTorah, Kipa and Mechon Mamre terms rule out bot retrieval without permission.
- A workable architecture:
  - live Sefaria API/MCP calls for canonical text and links (every answer cites and links);
  - plus a local, license-filtered index (Sefaria export, Dicta, Wikisource) for semantic retrieval.
- Wikisource can presumably be harvested through the standard MediaWiki API and Wikimedia dumps. This is general knowledge and was not tested in this session.

### Gaps
- Daat.ac.il terms of use were not found.
- developers.hebrewbooks.org returned a Cloudflare challenge, so whether a HebrewBooks developer API exists, and on what terms, is unverified.
- Sefaria's rate limits are undocumented, and no limit headers were observed.
- The license of Mi Yodeya content (Stack Exchange, presumably CC BY-SA) was not verified this session.
- No question counts were found for Kipa, Yeshiva.org.il or Din.org.il.
- No open dataset for expanding Hebrew rabbinic abbreviations (ראשי תיבות) was verified. Only built-in tools exist: Bar-Ilan's dictionary, Dicta's automatic expansion.
- For "Lindenbaum Center" responsa on Sefaria, the versions API returned an error, so its license is unknown.
- Orayta, Pninim and Yam HaHachma were not checked directly.
- Human vs AI provenance of Sefaria's English responsa versions cannot be determined (see question 5).

## What does the Bar-Ilan Responsa Project contain, and can it be licensed for AI use?

### Takeaway
Bar-Ilan's Responsa Project is the largest typed and proofread Torah database.
- **Contents:** version 34 (Apr 2026) has about 700M words, more than 150,000 responsa and more than 850,000 hyperlinks. It includes most major 20th-century poskim: Igrot Moshe, Tzitz Eliezer, Yabia Omer, Minchat Yitzchak, Shevet HaLevi and others.
- **Distribution:** sold mainly as a Windows disk-on-key (list price 1,990 NIS; "Plus" 2,290 NIS) and through institutional contracts.
- **AI and data access:** there is no public API, developer program, or data/AI licensing offer. A January 2025 BIU tender for a new web and mobile platform lists an external API, natural-language search and citation linking as goals. It also requires the vendor's AI integrations not to expose university information for model training. So any AI use would need a bespoke agreement.

### Cited Findings

#### Identity and history
- BIU describes it as "the Global Jewish Database" and "the world's largest electronic collection of Torah literature of its kind", which "started more than five decades ago". The English page gives an older figure of "100,000 rulings spanning 1,000 years" and mentions the 2007 Israel Prize. — [BIU: Responsa Project](https://www.biu.ac.il/en/about-bar-ilan/jewish-heritage/responsa-project)
- **Conflicting dates for the project's start:**
  - the product site calls it the fruit of "over 60 years" of work — [responsa.org.il](https://www.responsa.org.il/);
  - BIU's Hebrew FAQ says it started about 45 years ago — [BIU FAQ](https://www.biu.ac.il/about-biu/jewish-heritage/faq-project);
  - TheMarker (Oct 2016) wrote it had started 50 years earlier — [TheMarker](https://www.themarker.com/news/2016-10-11/ty-article/0000017f-df39-db5a-a57f-df7b26550000).
- TheMarker (2016) also reported:
  - more than 5,000 book titles;
  - public sales since 1990, with about 30,000 copies sold at about $300 per kit;
  - about 120 institutions connected online;
  - the project was headed by Prof. Shmaryahu Hoz;
  - a claimed "99% success" in text recognition;
  - an AI "conceptual thesaurus" led by Prof. Ido Dagan;
  - Haredi opposition to the project.
  
  Source: [TheMarker, 11 Oct 2016](https://www.themarker.com/news/2016-10-11/ty-article/0000017f-df39-db5a-a57f-df7b26550000)
- Government procurement notices name the supplier as "חברת בר אילן למו"פ בע"מ" (Bar-Ilan R&D Co.) / Bar-Ilan University. — [mr.gov.il notice 4000600415](https://mr.gov.il/ilgstorefront/he/p/4000600415)

#### Version 34 (2026): size and content
- Version 34 launched in April 2026. — [Behadrei Haredim, 13 Apr 2026 (sponsored article)](https://www.bhol.co.il/news/1724379); [Prog.co.il](https://www.prog.co.il/articles/%D7%96%D7%99%D7%A0%D7%95%D7%A7-%D7%98%D7%9B%D7%A0%D7%95%D7%9C%D7%95%D7%92%D7%99-%D7%97%D7%A1%D7%A8-%D7%AA%D7%A7%D7%93%D7%99%D7%9D-%D7%A4%D7%A8%D7%95%D7%99%D7%A7%D7%98-%D7%94%D7%A9%D7%95-%D7%AA-%D7%9E%D7%A6%D7%99%D7%92-%D7%90%D7%AA-%D7%92%D7%A8%D7%A1%D7%94-%D7%9C-%D7%93.8603/)
- Size claims: about 700 million words and more than 150,000 responsa. — [responsa.org.il/about](https://www.responsa.org.il/about/); [Kore](https://www.kore.co.il/viewArticle/226464)
- BIU's January 2025 tender gave smaller figures: "more than 120,000 responsa (over 550 million words)". — [BIU tender 29/24](https://tiful.biu.ac.il/sites/tiful/files/michrazim/%D7%A4%D7%99%D7%AA%D7%95%D7%97-%D7%9E%D7%A2%D7%A8%D7%9B%D7%AA-%D7%A2%D7%91%D7%95%D7%A8-%D7%A4%D7%A8%D7%95%D7%99%D7%A7%D7%98-%D7%94%D7%A9%D7%95%D7%AA-%D7%9C%D7%A4%D7%A8%D7%A1%D7%95%D7%9D.pdf)
- New in v34:
  - more than a quarter-million new links, for a total of more than 850,000;
  - new search syntax: `{required words}` in curly braces, and `-word` to exclude words.
  
  Source: [What's new, v33 to v34 (PDF)](https://www.responsa.org.il/wp-content/uploads/2026/05/%D7%9E%D7%94-%D7%97%D7%93%D7%A9-%D7%9E%D7%92%D7%A8%D7%A1%D7%94-33-%D7%9C%D7%92%D7%A8%D7%A1%D7%94-34.pdf)
- **v34 full book list.** It does not state a book count; the "*8511" on every page is the phone number. Contents:
  - Tanakh; Mishnah; Tosefta (Vilna, Lieberman, Zuckermandel); Bavli; Yerushalmi (Vilna and Venice); halakhic and aggadic midrash; Rishonim on Shas.
  - Geonic responsa sets: Coronel, Harkavy, Musafia, Shaarei Teshuva, Shaarei Tzedek, Geonei Mizrach u-Maarav, the Ofek "new Geonic responsa".
  - Modern responsa: Igrot Moshe (1–9), Tzitz Eliezer (1–22), Minchat Yitzchak (1–10), Shevet HaLevi (1–11), Yabia Omer (1–10), Yechaveh Da'at (1–6), Seridei Esh, Achiezer (1–3), Mishneh Halachot (1–19), Teshuvot VeHanhagot (1–7), Aseh Lecha Rav (1–9), Mishpetei Uziel (1–4), Mishpat Kohen, Har Tzvi (7 parts), Minchat Shlomo (1–3), Or LeTzion (1–5), Kovetz Teshuvot of R. Elyashiv (1–6), Avnei Nezer (1–4), Chatam Sofer (10 parts), Noda BiYehuda (1–2), Shoel uMeshiv (1–6), Benei Banim.
  - Talmudic Encyclopedia, in the Plus version only.
  - A v34 upgrade separated footnotes from the main text in many responsa books.
  
  Source: [v34 full list (PDF)](https://www.responsa.org.il/wp-content/uploads/2026/05/34-%D7%94%D7%A8%D7%A9%D7%99%D7%9E%D7%94-%D7%94%D7%9E%D7%9C%D7%90%D7%94.pdf)

#### Features and access
- Feature list:
  - search for words or phrases, including inflections;
  - hypertext links between cited texts;
  - printing, and copying results to a word processor;
  - vocalized Tanakh search;
  - personal notes and links;
  - author biographies;
  - interface in Hebrew, English and French, though all texts are in Hebrew;
  - encyclopedias (Talmudic concepts, Tannaim/Amoraim, holiday customs);
  - abbreviation and Aramaic-Hebrew dictionaries;
  - free-language search;
  - a user guide.
  
  Source: [Features page](https://www.responsa.org.il/%d7%aa%d7%9b%d7%95%d7%a0%d7%95%d7%aa-%d7%94%d7%9e%d7%90%d7%92%d7%a8/)
- Marketing copy says the user "writes the query in their own words" and the system finds results "with smart tools". Search options include Aramaic-Hebrew, abbreviations and full spelling (כתיב מלא). — [bi.responsa.org.il](https://www.bi.responsa.org.il/)
- Distribution is on a disk-on-key; TheMarker's 2016 headline was "כל התורה - בדיסק און-קי אחד". — [TheMarker](https://www.themarker.com/news/2016-10-11/ty-article/0000017f-df39-db5a-a57f-df7b26550000)
- **Pricing:** list price 1,990 NIS for v34 and 2,290 NIS for v34 Plus. The annual "auction" accepts bids from 990 NIS and 1,190 NIS respectively. — [responsa.org.il](https://www.responsa.org.il/); [Behadrei Haredim, 29 Nov 2026 (sponsored)](https://www.bhol.co.il/news/1745885)
- **Institutional example:** the Rabbinical Courts Administration (Ministry of Justice) uses a single-supplier contract.
  - Total: 120,000 NIS + VAT over 36 months, with 47,200 NIS listed for 1 Apr 2025 – 31 Mar 2026.
  - When the contract ends, the database hardware becomes the courts' property and support ends.
  
  Source: [mr.gov.il notice 4000600415](https://mr.gov.il/ilgstorefront/he/p/4000600415)

#### API and AI licensing
- No public API, developer program, or data/AI licensing offer was found on responsa.org.il or the BIU pages above, searching in both Hebrew and English. — [responsa.org.il](https://www.responsa.org.il/); [BIU page](https://www.biu.ac.il/en/about-bar-ilan/jewish-heritage/responsa-project)
- **BIU tender 29/24 (Jan 2025)** is for developing a new website and app.
  - Budget up to 2M NIS excluding VAT, with 12–24 months of development.
  - Bidder projects are scored partly on whether the "system has an API for external use".
  - Stated future goals: automatic detection of citation links, translation to modern language, and a search engine that answers natural-language questions (e.g. on demolishing terrorists' homes).
  - AI-security clauses (§5.1) say the vendor must configure calls to AI systems so that the university's personal or business information cannot be used to train models, and must not upload encryption keys to cloud or AI tools.
  
  Source: [BIU tender 29/24 (PDF)](https://tiful.biu.ac.il/sites/tiful/files/michrazim/%D7%A4%D7%99%D7%AA%D7%95%D7%97-%D7%9E%D7%A2%D7%A8%D7%9B%D7%AA-%D7%A2%D7%91%D7%95%D7%A8-%D7%A4%D7%A8%D7%95%D7%99%D7%A7%D7%98-%D7%94%D7%A9%D7%95%D7%AA-%D7%9C%D7%A4%D7%A8%D7%A1%D7%95%D7%9D.pdf)

### Inferences
- Bar-Ilan is the only verified source of typed, proofread machine text for most major post-1950 responsa. Two kinds of rights stand in the way: BIU's rights in its digitization and links, and the authors' heirs' and publishers' rights in the works themselves. An AI license would probably need to clear both.
- The tender shows BIU plans a web platform with an API and NL search, and that it guards its information against outside model training. Whether that protection is meant to cover the text corpus itself is my reading, not stated. A licensed API may eventually appear, but a tender requirement is not a product, and I found no evidence that it has been awarded.
- The Rabbinical Courts contract (about 40,000 NIS a year) is a reference point for institutional deals. AI or data-licensing deals would likely be priced separately.
- In practice, Bar-Ilan is best treated as a human verification tool for citations the skill produces, or as a partner to approach, not as a data source.

### Gaps
- The end-user license terms (EULA) were not found, so it is unknown whether bulk export or automated querying of the disk-on-key is barred.
- No statement by BIU on AI training or licensing was found.
- The v34 total book count was not found. TheMarker's figure of more than 5,000 titles dates from 2016.
- The tender outcome was not found.
- Current online/institutional pricing is unknown beyond the single government contract.
- Hardware and OS requirements were not re-verified this session.

## Which responsa collections are freely available (Sefaria, Wikisource, HebrewBooks scans) vs. only in commercial databases?

### Takeaway
Free, machine-readable responsa are almost all pre-1950 classics:
- Sefaria: 102 Responsa index entries, from the Geonim through Chatam Sofer, Noda BiYehuda, R. Akiva Eiger, Radbaz, Rav Pealim and Shoel uMeshiv, plus a few modern Religious-Zionist sets under CC-BY-NC;
- the Dicta Library: 415 OCR'd responsa books printed 1726–1952, e.g. Achiezer, Avnei Nezer, Divrei Chaim, Beit HaLevi, Ketav Sofer;
- Wikisource: classic sets;
- HebrewBooks: PDF scans for personal use only.

The major contemporary poskim are not in any free structured corpus I checked: Igrot Moshe, Yabia Omer/Yechaveh Da'at, Tzitz Eliezer, Minchat Yitzchak, Shevet HaLevi, Seridei Esh, Mishneh Halachot, Minchat Shlomo, Or LeTzion and others. They are typed in Bar-Ilan and scanned in Otzar HaChochma. Otzar's Rav Ovadia Yosef package explicitly forbids printing or converting to text at the rights holders' request.

### Cited Findings

#### Responsa on Sefaria (Responsa category, 102 index entries)
Sources: own test, [Sefaria /api/index](https://www.sefaria.org/api/index) and [versions API](https://www.sefaria.org/api/texts/versions/Teshuvot%20Maharam)

| Period | Titles (Sefaria index names; editions) | License notes |
|---|---|---|
| Geonim | Teshuvot HaGeonim (Coronel 1871); Teshuvot HaGeonim (Harkavy); Teshuvot HaGeonim (Shaarei Teshuva); Toratan shel Rishonim; Epistle of Rav Sherira Gaon; Musafia Teshuvot HaGeonim (English anthology only) | Hebrew mostly Public Domain scans of printed editions |
| Rishonim | Teshuvot Rashi; Teshuvot HaRi Migash; Teshuvot HaRambam, Iggerot HaRambam, Pe'er HaDor; Min HaShamayim; Teshuvot Maharam (Cremona 1557, Lemberg 1860, Berlin 1891, Budapest 1895; Agus 1947 English); Teshuvot HaRashba parts I, IV, V, VI, VII only (II and III missing) and Meyuchas LeHaRamban (with footnotes); Teshuvot HaRosh (Venice 1607, Vilna 1881, Vilna 1885 typed); Maharach Or Zarua; Teshuvot HaRitva (English anthology only); Teshuvot HaRivash; Sefer HaTashbetz; Teshuvot HaRan; HaRashbash; Terumat HaDeshen; Maharil; Mahari Weil; Mahari Bruna; Maharik | Agus 1947 English: Public Domain |
| Acharonim | Responsa of Rema; Maharshal; Maharam of Padua; Maharashdam; Bayit Chadash; Maharit; Teshuvot HaRadbaz vols 1–6 (Warsaw 1882); Be'er Sheva; Avkat Rokhel; Mateh Levi; Divrei Rivot; Halakhot Ketanot; Havot Yair; Chakham Tzvi; Sheilat Yaavetz; Sha'agat Aryeh HaChadashot; Noda BiYehudah I–II (Warsaw 1880); Responsa Chatam Sofer (Pressburg 1855–64, plus a typed version); R. Akiva Eiger (with HaChadashot and Tinyana); Teshuva MeAhava I; Binyan Tziyon; Shoel uMeshiv Mahadura I–VI; Chiddushei HaRim Responsa; Meshiv Davar; Be'er Yitzchak; Binyan Olam; Maharsham I–III; Melammed Lehoil I–III; HaElef Lekha Shlomo; Torat Netanel; Admat Kodesh; Chazeh Hatenufa; Kerakh shel Romi; Responsa Rav Pealim (Jerusalem 1901–1912) | Rav Pealim: Public Domain, with an English community translation. Maharsham and Meshiv Davar: "unknown" |
| 20th–21st c. | Mishpetei Uziel (Jerusalem 1995–2005 edition); B'Mareh HaBazak I–X (Eretz Hemdah); Responsa Benei Banim; Nishmat HaBayit; LaKelal VeLaPerat; Collected Responsa in Wartime; Collected Responsa to Chaplains; Lindenbaum Center. Uncategorized: Badei HaAron Sheviit, Yein HaTov | Mishpetei Uziel CC-BY-NC (English community translation CC0). B'Mareh HaBazak mostly CC-BY (vols II and X "unknown"). Benei Banim, Nishmat HaBayit, LaKelal VeLaPerat, Badei HaAron, Yein HaTov: CC-BY-NC. Chaplains (English): Public Domain. Lindenbaum: versions API error |

- Many responsa have only partial English, in two Sefaria-produced versions:
  - "Sefaria Community Translation" (CC0);
  - "Sefaria Responsa Anthology" (לקט השו״ת של ספריא): CC-BY on Teshuvot Maharam, "unknown" on Teshuvot HaRosh.
  
  Both versions have `versionSource` set to https://www.sefaria.org, empty `versionNotes` and an empty `method`. — own test [Maharam versions](https://www.sefaria.org/api/texts/versions/Teshuvot%20Maharam); [Rosh versions](https://www.sefaria.org/api/texts/versions/Teshuvot%20HaRosh)
- None of these appears anywhere in Sefaria's table of contents (about 6,677 titles):
  - Igrot Moshe, Yabia Omer, Yechaveh Da'at, Tzitz Eliezer, Minchat Yitzchak, Shevet HaLevi;
  - Achiezer, Seridei Esh, Igrot Kodesh, Mishneh Halachot, Har Tzvi, Avnei Nezer;
  - Teshuvot VeHanhagot, Minchat Shlomo, Or LeTzion, Aseh Lecha Rav, R. Elyashiv's responsa;
  - Divrei Chaim, Ketav Sofer, Mishpat Kohen, Minchat Elazar.
  
  Source: own search of [Sefaria /api/index](https://www.sefaria.org/api/index)

#### Free responsa outside Sefaria
- **Dicta Library** (CC BY-SA 4.0) has 415 responsa books. Examples:
  - Achiezer (Vilna 1922 and other volumes);
  - Avnei Nezer (e.g. Choshen Mishpat, Piotrkow 1934);
  - Beit HaLevi (Vilna 1863);
  - Divrei Chaim (Krakow 1875);
  - Ketav Sofer (Pressburg 1894; 7 files);
  - also Maharsham, Meshiv Davar, Minchat Elazar, Maharam Schick, Mabit, Bach.
  
  None of these turned up in books.json: Igrot Moshe, Tzitz Eliezer, Minchat Yitzchak, Shevet HaLevi, Yabia Omer, Seridei Esh, Mishneh Halachot, Har Tzvi, Mishpetei Uziel, Mishpat Kohen, Chatam Sofer, Noda BiYehuda, Shoel uMeshiv. — own search of [books.json](https://raw.githubusercontent.com/Dicta-Israel-Center-for-Text-Analysis/Dicta-Library-Download/main/books.json)
- **Wikisource** (CC BY-SA 4.0 / GFDL) has classic sets: Avnei Nezer, Chavot Yair, Chakham Tzvi, Noda BiYehuda, Sha'agat Aryeh, She'ilat Yaavetz, Maharshal, Maharashdam, Tashbetz, Rashba, Rivash, Rashi, Rosh, Mabit, and Radbaz (incomplete). — [קטגוריה:שו"ת](https://he.wikisource.org/wiki/%D7%A7%D7%98%D7%92%D7%95%D7%A8%D7%99%D7%94:%D7%A9%D7%95%22%D7%AA)
- **HebrewBooks.org** (Society for Preservation of Hebrew Books, a 501(c)(3) founded by Chaim Rosenberg):
  - Free PDF scans, with OCR by Ligature and search powered by dtSearch. — [HebrewBooks about](https://hebrewbooks.org/about); [he.wikipedia: היברובוקס](https://he.wikipedia.org/wiki/%D7%94%D7%99%D7%91%D7%A8%D7%95%D7%91%D7%95%D7%A7%D7%A1)
  - Size, conflicting figures: the browse page shows 66,212 books ([hebrewbooks.org/latest](https://www.hebrewbooks.org/latest)), while Hebrew Wikipedia says more than 200,000 books, journals and newsletters ([he.wikipedia](https://he.wikipedia.org/wiki/%D7%94%D7%99%D7%91%D7%A8%D7%95%D7%91%D7%95%D7%A7%D7%A1)).
  - Terms: personal use only (including educational); no commercial use or resale; no scrapers, robots or spiders. — [HebrewBooks terms](https://hebrewbooks.org/media/terms.html)
- **hebrewbooks.ai** is a third-party connector, not HebrewBooks.org itself.
  - MCP endpoint `https://hebrewbooks.ai/mcp`, indexing 44,000+ books.
  - Tools: `search`, `list_topics`, `browse_topic`, `get_book`.
  - Rate limit about 2 requests/s per IP (burst 20).
  - Does not expand most abbreviations.
  
  Source: [hebrewbooks.ai connector](https://hebrewbooks.ai/connector.html)

#### Commercial-only collections
- **Otzar HaChochma** (Ohr HaChochma Ltd, Jerusalem):
  - 156,000 books, with about 5,000 new titles a year; scanned original pages with "high-precision" OCR search. — [Otzar about](https://otzar.org/otzaren/eodot.asp)
  - New works are added "with permission of authors and publishers". — [Otzar about](https://otzar.org/otzaren/eodot.asp)
  - Price list v24.0 (28 Jan 2026): full edition $2,470 for 143,000 seforim; "Bnei Torah" edition $2,200 for 134,000 seforim, with books whose outlook does not suit the Haredi sector removed; network licenses $400 per station (minimum 5). — [Otzar price list](https://otzar.org/internetsite/23/pricelist_eng.pdf)
  - Add-on packages: Rav Ovadia Yosef's works (Yabia Omer, Yechave Da'at, Chazon Ovadia...), 75 books for $200, and an Oz VeHadar package. For both, printing or converting to text is not permitted, at the copyright holders' request. — [Otzar price list](https://otzar.org/internetsite/23/pricelist_eng.pdf)
  - Online subscriptions: $27 a week, $83 a month, $630 a year. The free trial shows the first 150 pages of each book. — [Otzar online store](https://tablet.otzar.org/store/?lang=en)
  - The institutional price list dates from 2017. — [Otzar institutional prices](http://www.otzar.org/otzaren/emehiron-mosdot.asp)
- **Bar-Ilan v34** has typed text of the modern sets listed under question 2. — [v34 full list](https://www.responsa.org.il/wp-content/uploads/2026/05/34-%D7%94%D7%A8%D7%A9%D7%99%D7%9E%D7%94-%D7%94%D7%9E%D7%9C%D7%90%D7%94.pdf)

#### Availability matrix for frequently cited later responsa (5 Dec 2026)
"n/c" = not checked. Sources: [Sefaria /api/index](https://www.sefaria.org/api/index); [Dicta books.json](https://raw.githubusercontent.com/Dicta-Israel-Center-for-Text-Analysis/Dicta-Library-Download/main/books.json); [Bar-Ilan v34 list](https://www.responsa.org.il/wp-content/uploads/2026/05/34-%D7%94%D7%A8%D7%A9%D7%99%D7%9E%D7%94-%D7%94%D7%9E%D7%9C%D7%90%D7%94.pdf); [Otzar price list](https://otzar.org/internetsite/23/pricelist_eng.pdf)

| Work | Sefaria | Dicta Library | Bar-Ilan v34 | Otzar HaChochma |
|---|---|---|---|---|
| Igrot Moshe | no | no | yes (1–9) | n/c |
| Tzitz Eliezer | no | no | yes (1–22) | n/c |
| Minchat Yitzchak | no | no | yes (1–10) | n/c |
| Shevet HaLevi | no | no | yes (1–11) | n/c |
| Yabia Omer / Yechaveh Da'at | no | Yabia Omer not found (Yechaveh not searched) | yes (1–10 / 1–6) | yes, in a package; no printing or text conversion |
| Seridei Esh | no | no | yes | n/c |
| Achiezer | no | yes | yes (1–3) | n/c |
| Mishneh Halachot | no | no | yes (1–19) | n/c |
| Har Tzvi | no | no | yes (7 parts) | n/c |
| Minchat Shlomo; Or LeTzion; Aseh Lecha Rav; Teshuvot VeHanhagot; R. Elyashiv's Kovetz Teshuvot | no | n/c | yes | n/c |
| Mishpat Kohen (Rav Kook) | no | no | yes | n/c |
| Mishpetei Uziel | yes (CC-BY-NC) | no | yes (1–4) | n/c |
| Avnei Nezer | no (also on Wikisource) | yes | yes (1–4) | n/c |
| Chatam Sofer / Noda BiYehuda / Shoel uMeshiv | yes (PD editions) | no | yes | n/c |
| Benei Banim | yes (CC-BY-NC) | n/c | yes | n/c |

#### Copyright term
- Under Israeli law, works are usually protected for the author's life plus 70 years (Copyright Act §38). — [Israel Ministry of Justice opinion, 18 Dec 2022](https://www.gov.il/BlobFolder/legalinfo/machine-learning/he/18-12-2022.pdf)
- The 2007 Copyright Act replaced the UK 1911 Act and introduced an open-ended fair-use clause. — [Netanel & Nimmer](https://escholarship.org/content/qt41r86098/qt41r86098.pdf)
- Hebrew Wikipedia estimates about 3,000 responsa books in existence. — [he.wikipedia: שאלות ותשובות](https://he.wikipedia.org/wiki/%D7%A9%D7%90%D7%9C%D7%95%D7%AA_%D7%95%D7%AA%D7%A9%D7%95%D7%91%D7%95%D7%AA)

### Inferences
- Free, clean coverage effectively stops around the mid-20th century. The poskim users ask about most exist digitally only in commercial databases, typed in Bar-Ilan or scanned in Otzar, and at least one rights holder (Rav Ovadia Yosef's works) has explicitly refused text conversion.
- Approximate public-domain dates in Israel under life+70, using death years from general knowledge (not verified this session):
  - Achiezer (R. Chaim Ozer Grodzinski, d. 1940): public domain, which fits its presence in Dicta.
  - Mishpetei Uziel (R. Uziel, d. 1953): public domain from about 2024, but the 1995–2005 edition may carry its own rights; Sefaria marks it CC-BY-NC.
  - Seridei Esh (d. 1966): about 2037.
  - Igrot Moshe (d. 1986): about 2057.
  - Minchat Yitzchak (d. 1989): about 2060.
  - Tzitz Eliezer (d. 2006): about 2077.
  - Yabia Omer (d. 2013): about 2084.
  - Shevet HaLevi (d. 2015): about 2086.
- For modern responsa, the realistic options are:
  1. cite by title, volume and siman, verified against a licensed source or print;
  2. quote minimally and paraphrase;
  3. tell the user to check in Bar-Ilan, Otzar or print;
  4. negotiate licenses with rights holders or with BIU.
- English is scarce. Apart from partial Sefaria community translations and anthologies, and the CC0 English Mishpetei Uziel, most responsa exist only in Hebrew/Aramaic. A skill must translate on the fly and should label those translations as machine-generated.

### Gaps
- Who holds the rights to each modern responsa set was not researched.
- Whether HebrewBooks hosts authorized scans of specific modern responsa was not checked.
- Igrot Kodesh (Lubavitcher Rebbe) is absent from Sefaria and Bar-Ilan's list, but its availability on Chabad.org was not checked.
- Otzar's holdings beyond the Ovadia Yosef and Oz VeHadar packages were not checked title by title.
- US copyright status was not analyzed.
- The death years above come from general knowledge and should be verified.

## What AI tools, models, datasets and benchmarks for rabbinic texts exist (2023–2026), how do they work, and how well do they perform?

### Takeaway
By late 2026 the leading products are tool-calling LLM assistants grounded in curated corpora:
- Sefaria's Library Assistant: Claude plus Sefaria API tools;
- Rav Dicta: built on Claude according to the Times of Israel;
- OU's OHRBIT: a closed library of OU recorded classes;
- the IDF's Ravbot.

Open building blocks include:
- Sefaria's MCP servers, Linker v3 and Patot chunker;
- DictaLM 3.0 (Apache-2.0) and DictaBERT/BEREL;
- domain embedding models (ein-mishpat-ai).

Benchmarks are young and mostly self-published. Translation-matching retrieval is near saturation (94–97% Recall@1), related-source retrieval is much harder (nDCG@10 about 0.56), and halakhic reasoning benchmarks (HalachaBench, Technion) are emerging. Documented failures center on fabricated or wrong citations, and every major provider refuses to issue psak.

### Cited Findings

#### Assistants and connectors

| Tool | Owner / date | How it works | Observed behavior and limits | Source |
|---|---|---|---|---|
| Sefaria Library Assistant | Sefaria; built 2025, launched spring 2026 | Claude plus Sefaria API tools; answers cite and link Library sources | Policy: no halakhic rulings or personal advice; "multivocality without editorializing". Evaluated with deterministic scorers (every linked source must resolve), LLM-as-judge guardrail checks, subject-matter-expert review and Braintrust; eval set from Nishmat and Mi Yodeya questions plus about 400 beta testers | [Sefaria AI](https://www.sefaria.org/ai); [evals article](https://developers.sefaria.org/docs/getting-evals-right-for-a-jewish-ai-chatbot) |
| Sefaria MCP (Texts and Developers) | Sefaria; docs page updated 3 Dec 2026 | MCP access to text, search, links, dictionaries, topics, manuscripts (14 tools) | No auth; endpoint URL conflict between docs and README (see question 1) | [MCP doc](https://developers.sefaria.org/docs/the-sefaria-mcp); [repo](https://github.com/Sefaria/sefaria-mcp) |
| Rav Dicta | Dicta; beta 2025 | Built on Claude, according to the Times of Israel | Collaboration with Chabad and Hasidic groups reported | [rav.dicta.org.il](https://rav.dicta.org.il); [Times of Israel, Aug 2026](https://www.timesofisrael.com/ai-rabbis-some-ny-hasidic-groups-see-new-technology-as-a-challenge-others-as-a-tool/) |
| Illuy | Dicta; site dated 12 Aug 2026 | Dicta AI tool (what it does was not captured in detail) | States it is "not a substitute for a rabbi" | [iluy.dicta.org.il](https://iluy.dicta.org.il) |
| OHRBIT | Orthodox Union; launched Feb 2026; free | Closed, curated library: OU's recorded classes plus partners such as the Rabbi Sacks Legacy | In a reviewer's test it refused a false premise (a non-existent Feinstein microphone heter) and pointed to the real responsum. It still cited YD 336 instead of 339 and gave a wrong candle-lighting time | [Times of Israel blog, 16 Jun 2026](https://blogs.timesofisrael.com/i-spent-a-day-trying-to-break-the-ous-torah-ai/) |
| Ravbot | IDF Military Rabbinate; Jan 2026 | Halakhic chatbot for soldiers | Soldiers only; mixed results reported | [Ynetnews](https://www.ynetnews.com/jewish-world/article/hkz17adlwl) |
| Rabbi AI | Aish; July 2025 | "Personalized Jewish guidance" | — | [Yeshiva World News](https://www.theyeshivaworld.com/news/general/2430315/aish-launches-rabbi-ai-to-deliver-personalized-jewish-guidance-worldwide.html) |
| ChatTorah | ChatTorah; 2025 | Built in response to general LLMs inventing Gemara citations | — | [ChatTorah blog](https://chattorah.com/when-ai-makes-up-gemara-why-we-built-chattorah) |
| RAG over R. Yehoshua Inbal's writings | Asaf Lecht; Aug 2026 | Retrieval over one rabbi's corpus | — | [Kikar HaShabbat](https://www.kikar.co.il/studio-kikar/ai-halacha-revolution-asaf-lecht-rav-anbal) |
| hebrewbooks.ai connector | Third party | MCP search over 44,000+ HebrewBooks volumes | About 2 requests/s; most abbreviations not expanded | [connector page](https://hebrewbooks.ai/connector.html) |
| mcp-otzaria-server | Sivan22 (MIT) | Tantivy full-text index over the Otzaria library; one tool, `full_text_search` | The library's own license now bars LLM use without permission | [repo](https://github.com/Sivan22/mcp-otzaria-server); [Otzaria license](https://otzaria.org/license) |

#### Sefaria's AI policy and AI-generated content
- **Labels:** an outlined-star icon marks AI-assisted content that has had human review; a filled-star icon marks fully AI-generated content with no human review.
- **Commitments:** a "citations-first" approach; no AI halakhic rulings; multiple perspectives preserved.
- **Topics:** of 5,000+ topic pages, 1,000 English pages were enhanced with AI-assisted curation and reviewed by staff.
- **Translation:** Sefaria has tested AI-assisted translation since 2023. Its first complete AI-assisted translation is Kli Yakar, drafted with Claude 3.7 and then edited over six months by Francis Nataf.

Sources: [Sefaria AI](https://www.sefaria.org/ai); [Sefaria Scoop, Mar 2026](https://www.sefaria.org/sheets/710812)
- Sefaria is also testing a real-time translation tool and "automated checkers", where one model translates and a second flags likely errors for human editing. The article also reports that AI programs "are already training themselves on the library". — [eJewishPhilanthropy, May 2026](https://ejewishphilanthropy.com/as-ai-spreads-jewish-groups-grapple-with-what-it-means-for-torah-study/)
- An open proof-of-concept pull request adds AI translation inside the app (Sept 2026). — [Sefaria-Project PR #3737](https://github.com/Sefaria/Sefaria-Project/pull/3737)
- A third-party developer states that "Sefaria rightly does not publish unreviewed machine translation". That is in tension with Sefaria's own label for unreviewed AI content. — [Sefaria Translation Studio](https://powered-by.sefaria.org/projects/140-sefaria-translation-studio); [Sefaria AI](https://www.sefaria.org/ai)

#### Models

| Model | Owner | Facts | License | Source |
|---|---|---|---|---|
| DictaLM 3.0 (24B, 12B, 1.7B) | Dicta | Launched Dec 2025. 24B is based on Mistral Small 3.1, 12B on NVIDIA Nemotron Nano V2 (hybrid SSM), 1.7B on Qwen3; 65k context; tool calling. **Conflicting training figures:** the release page says about 150B tokens (75% Hebrew), the technical report about 100B Hebrew + 30B English | Apache 2.0 | [DictaLM 3 page](https://dicta.org.il/dicta-lm-3); [technical report](https://dicta.org.il/publications/DictaLM_3_0___Techincal_Report.pdf); [HF collection](https://huggingface.co/collections/dicta-il/dictalm-30-collection) |
| DictaBERT family | Dicta | Hebrew BERT with seg, morph, heq, joint, lex, large-char-menaked and syntax variants; neodictabert-bilingual-embed | CC BY-SA 4.0; dictabert-lex's lexicon mode is CC BY-NC | [arXiv 2308.16687](https://arxiv.org/abs/2308.16687); [dicta-il models](https://huggingface.co/dicta-il/models) |
| BEREL 3.0 | Dicta | BERT for rabbinic Hebrew | See model card | [HF BEREL_3.0](https://huggingface.co/dicta-il/BEREL_3.0) |
| ein-mishpat-ai (0.6B / 1.7B / 14B) | ai-arie (third party) | Embedding models fine-tuned from F2LLM-v2. They ship with an index of 184,648 passages and must be used on unvocalized text | See repo | [GitHub ein-mishpat-ai](https://github.com/ai-arie/ein-mishpat-ai) |
| Linker v3 | Sefaria | CNN-based citation detection, on Hugging Face | See Hugging Face | [Dev Digest Sept 2024](https://developers.sefaria.org/docs/september-2024.md) |

#### Benchmarks and published results
- **Sefaria Rabbinic Embedding Leaderboard** (translation matching, Recall@1). — [HF dataset](https://huggingface.co/datasets/Sefaria/Rabbinic-Embedding-Leaderboard)
  - Per the ein-mishpat-ai authors, the published #1 on 8 Nov 2026 was Gemini Embedding 001 at 93.9%.
  - The same authors self-report 96.8% (14B), 96.7% (1.7B) and 85.7% (0.6B); F2LLM-v2-14B scored 93.3% and Qwen3-Embedding-8B 89.3%.
  
  Source: [ein-mishpat-ai](https://github.com/ai-arie/ein-mishpat-ai)
- **KesherBench** (related-source retrieval: mean nDCG@10 over 8 settings):
  - ein-mishpat-ai-14b 0.564 [0.549–0.578], 1.7b 0.545, 0.6b 0.521, against F2LLM-v2-14B 0.382 and Qwen3-Embedding-8B 0.330.
  - On Hebrew topic hit@10, F2LLM-v2-14B (49.9%) beats ein-mishpat-14b (46.9%); BM25 reaches 36.0%.
  
  Source: [KesherBench](https://huggingface.co/datasets/ai-arie/KesherBench); [ein-mishpat-ai](https://github.com/ai-arie/ein-mishpat-ai)
- **HalachaBench:** Chief Rabbinate semikhah exam questions graded with rubrics; submitted 19 Nov 2026. — [Powered by Sefaria: HalachaBench](https://powered-by.sefaria.org/projects/188-halachabench)
- **Technion SIPL 2026 project:** LLM understanding of halakhic disputes in Tur/Beit Yosef.
  - Moderate thematic segmentation improves performance; aggressive preprocessing can hurt.
  - Best result: Gemini 3 Pro, with an average global score of 90.8 (smaller-portions configuration).
  
  Source: [Technion SIPL](https://sipl.ece.technion.ac.il/projects/project-details/?prj_id=11461)
- **RAG_hlacha** (Kitzur Shulchan Arukh: 221 chapters, 2,765 paragraphs, 886 labeled questions):
  - Prepending a modern-language summary to each paragraph before embedding raised exact-paragraph Recall@1 from 0.73 to 0.82, and chapter-level Recall@1 from 0.84 to 0.90.
  - Small local LLMs were unreliable at producing rulings.
  
  Source: [GitHub Shragaengel/RAG_hlacha](https://github.com/Shragaengel/RAG_hlacha)
- **WADL 2025** (citation networks in medieval rabbinic literature):
  - Corpus: 62.5M tokens, 10th–15th c., about 120 authors in six regions; a thesaurus of 240 author names and 280 book titles.
  - Method: BERT-CRF extraction, which pulled out more than 230,000 references (reported F1 about 0.90).
  
  Source: [WADL 2025 paper](https://wadlworkshop.github.io/2025/papers/WADL2025_paper_0005.pdf)
- **Brown / Israel project** tracing citation webs: the latest LLM pipeline reached 87% accuracy against a manually built gold standard (Feb 2026). — [Brown Daily Herald](https://legacy.browndailyherald.com/article/2026/02/researchers-from-brown-israel-use-ai-to-trace-webs-of-jewish-knowledge)
- **CNR (Italy):** "LLM and Talmud: an evaluation of early results of assisted translation and question answering", within the Italian Babylonian Talmud translation project. — [IRIS CNR](https://iris.cnr.it/handle/20.500.14243/562386)

#### Reception and criticism
- In his Purim 2025 shmuess, Rav Yisroel Reisman described AI fabricating sources: a non-existent Igros Moshe OC 4:64 citation, a non-existent Henkin sefer, and Minchas Shlomo. — [Yeshiva World News](https://www.theyeshivaworld.com/news/general/2374302/funny-but-scary-rav-yisroel-reismans-purim-shmuess-highlights-the-dangers-of-ai-in-halacha-video.html)
- R. Netanel Wiederblank's "Ten reasons why we cannot turn to AI for psak" was reported in Mar 2025. — [Israel National News](https://www.israelnationalnews.com/news/405512)
- A YU student told the Forward that a general chatbot "will just completely make up a Gemara", citing a daf and a Rashi that do not exist. — quoted in [Times of Israel blog](https://blogs.timesofisrael.com/i-spent-a-day-trying-to-break-the-ous-torah-ai/)
- Some New York Hasidic groups see AI rabbis as a challenge, others as a tool. — [Times of Israel, Aug 2026](https://www.timesofisrael.com/ai-rabbis-some-ny-hasidic-groups-see-new-technology-as-a-challenge-others-as-a-tool/)
- Bar-Ilan has its own plans: its 2025 tender targets NL question answering, citation linking and modernized translation over its corpus (see question 2). — [BIU tender](https://tiful.biu.ac.il/sites/tiful/files/michrazim/%D7%A4%D7%99%D7%AA%D7%95%D7%97-%D7%9E%D7%A2%D7%A8%D7%9B%D7%AA-%D7%A2%D7%91%D7%95%D7%A8-%D7%A4%D7%A8%D7%95%D7%99%D7%A7%D7%98-%D7%94%D7%A9%D7%95%D7%AA-%D7%9C%D7%A4%D7%A8%D7%A1%D7%95%D7%9D.pdf)

### Inferences
- The dominant pattern is a frontier LLM (often Claude) that calls tools over a curated, citable corpus, with no psak and multiple views. A new skill can reuse Sefaria's MCP and API for the classical layer and copy Sefaria's evaluation recipe: deterministic citation-resolution checks plus LLM-as-judge guardrails.
- Even closed-library systems mis-cite. A post-generation verifier is needed that resolves every ref and checks that quoted text actually appears in that segment.
- Domain-tuned embeddings clearly help on related-source finding (KesherBench). General embeddings (Gemini) are already near the ceiling on translation matching. A hybrid of BM25 and embeddings, with modern-language summaries prepended to chunks, is supported by the RAG_hlacha results.
- All benchmark numbers above are self-reported by their creators. None has been independently replicated.

### Gaps
- No HalachaBench results or leaderboard were captured.
- No published accuracy metrics were found for Rav Dicta, Illuy, OHRBIT, Ravbot, Aish Rabbi AI or ChatTorah.
- The model behind OHRBIT is unknown.
- The licenses of the ein-mishpat-ai weights were not checked in detail.
- Linker v3's Hugging Face model ID was not captured.
- The two DictaLM 3.0 token counts were not reconciled.

## What technical and legal challenges must an AI skill over these sources handle, and what tools exist to address them?

### Takeaway
**Technical:** the hard problems are reference resolution (Hebrew abbreviations, multiple editions and numbering schemes, ibid), OCR noise, vocalization and abbreviation normalization before retrieval, bridging modern questions to archaic vocabulary, and above all hallucinated or mis-numbered citations. Tools that help: the Sefaria Ref/Name/find-refs APIs and Linker, Patot chunking, domain embeddings, Dicta's NLP models, and deterministic citation checks.

**Legal:** licenses differ by version and site. Many sources forbid scraping or LLM use, modern responsa are under copyright until roughly 2035–2085, and halakhic copyright norms (hasagat gevul, haskamah bans) add a religious layer. The Israeli Ministry of Justice considers ML training generally fair use, but excludes single-author datasets and does not cover outputs.

### Cited Findings

#### Technical challenges (with evidence from own tests)
- **Abbreviation sensitivity:**
  - the Name API did not recognize `שו"ת חתם סופר או"ח קכא` as a ref (`is_ref` false) — own test [Name API](https://www.sefaria.org/api/name/%D7%A9%D7%95%22%D7%AA%20%D7%97%D7%AA%D7%9D%20%D7%A1%D7%95%D7%A4%D7%A8%20%D7%90%D7%95%22%D7%97%20%D7%A7%D7%9B%D7%90?limit=3);
  - the full form `שו"ת חתם סופר, אורח חיים קכא` resolved in v3 — own test [v3](https://www.sefaria.org/api/v3/texts/%D7%A9%D7%95%22%D7%AA%20%D7%97%D7%AA%D7%9D%20%D7%A1%D7%95%D7%A4%D7%A8%2C%20%D7%90%D7%95%D7%A8%D7%97%20%D7%97%D7%99%D7%99%D7%9D%20%D7%A7%D7%9B%D7%90?version=hebrew).
- **Edition and volume structure:**
  - a `Teshuvot Maharam 1` request failed because the book is complex, with separate Cremona, Prague, Lemberg and Berlin nodes — own test [v3](https://www.sefaria.org/api/v3/texts/Teshuvot%20Maharam%201?version=english); [raw index](https://www.sefaria.org/api/v2/raw/index/Teshuvot_Maharam);
  - a links call on `Responsa_Chatam_Sofer,_Volume_I,_Orach_Chayim.1` returned "Partial reference match", while the correct ref `Responsa_Chatam_Sofer,_Orach_Chayim.121` returned 6 links (5 Talmud, 1 "Quoting Commentary") — own test [links](https://www.sefaria.org/api/links/Responsa_Chatam_Sofer,_Orach_Chayim.121?with_text=0).
- **Ref parser limits:** no ibid, no dibbur hamatchil, no citations inside running text. — [Text References](https://developers.sefaria.org/docs/text-references)
- **Incomplete sets:** Sefaria's Rashba lacks parts II–III. — own test [Sefaria /api/index](https://www.sefaria.org/api/index)
- **OCR and automatic processing errors:** Dicta's library is AI-processed and includes Rashi-script conversion, nikud and abbreviation expansion. — [Dicta Library](https://library.dicta.org.il)
- **Abbreviations:**
  - hebrewbooks.ai does not expand most abbreviations — [connector page](https://hebrewbooks.ai/connector.html);
  - Bar-Ilan ships abbreviation and Aramaic-Hebrew dictionaries — [Features](https://www.responsa.org.il/%d7%aa%d7%9b%d7%95%d7%a0%d7%95%d7%aa-%d7%94%d7%9e%d7%90%d7%92%d7%a8/).
- **Vocalization:** ein-mishpat-ai embeddings must be used on unvocalized text, so nikud and cantillation should be stripped before indexing and querying. — [ein-mishpat-ai](https://github.com/ai-arie/ein-mishpat-ai)
- **Search lemmatization:** Sefaria's search can query a `naive_lemmatizer` field instead of `exact`, with `slop` for proximity. — [Search Wrapper](https://developers.sefaria.org/reference/post-search-wrapper.md)
- **Vocabulary gap** between modern questions and archaic text: modern-language summaries prepended to chunks gave +9 points of exact-paragraph Recall@1. — [RAG_hlacha](https://github.com/Shragaengel/RAG_hlacha)
- **Chunking:** Patot never splits a Sefaria segment and is Hebrew/English-aware. — [Sefaria/patot](https://github.com/Sefaria/patot)
- **Citation extraction:**
  - Sefaria `find-refs` (asynchronous) and Linker v3 (CNN) — [Find Refs](https://developers.sefaria.org/reference/post-find-refs.md); [Linker v3](https://developers.sefaria.org/docs/linker-v3.md);
  - research systems reach F1 about 0.90 (BERT-CRF, medieval corpus) and 87% accuracy (LLM pipeline) — [WADL 2025](https://wadlworkshop.github.io/2025/papers/WADL2025_paper_0005.pdf); [Brown Daily Herald](https://legacy.browndailyherald.com/article/2026/02/researchers-from-brown-israel-use-ai-to-trace-webs-of-jewish-knowledge).
- **Provenance of translations:** Sefaria labels AI content in its interface, but the version metadata of the responsa English versions I inspected ("Sefaria Community Translation", "Sefaria Responsa Anthology") has empty `versionNotes` and `method`. There is no machine-readable human/AI flag. — own test [versions](https://www.sefaria.org/api/texts/versions/Teshuvot%20Maharam); [Sefaria AI](https://www.sefaria.org/ai)
- **Evaluation recipe:** deterministic checks that every linked source resolves, LLM-as-judge for guardrails (no psak; leave the decision to the user), expert review, and Braintrust tracking. — [Sefaria evals article](https://developers.sefaria.org/docs/getting-evals-right-for-a-jewish-ai-chatbot)
- **Throughput:** hebrewbooks.ai allows about 2 requests/s per IP (burst 20) — [connector page](https://hebrewbooks.ai/connector.html). Sefaria recommends treating the table-of-contents call as large and rarely changing, i.e. cache it — [llms.txt](https://developers.sefaria.org/llms.txt).

#### Secular law (Israel)
- **Ministry of Justice opinion (18 Dec 2022):**
  - Using copyrighted works for machine-learning training is generally permitted: mainly as fair use (§19), sometimes as incidental use (§22), and as transient copying (§26) only if the dataset is deleted after use.
  - Excluded: non-diverse datasets, e.g. "exclusively of works created by a single author in order to compete with this author in her existing markets".
  - The opinion does not cover model outputs and applies only to Israeli law.
  
  Source: [MOJ opinion (PDF)](https://www.gov.il/BlobFolder/legalinfo/machine-learning/he/18-12-2022.pdf); [gov.il summary](https://www.gov.il/he/pages/machine-learning)
- The opinion is not binding on courts, though practitioners expect courts to give it weight. — [Herzog Fox & Neeman](https://staging.herzoglaw.co.il/en/news-and-insights/ministry-of-justice-opinion-on-the-use-of-copyrighted-works-for-machine-learning-purposes/); [law.co.il](https://www.law.co.il/en/news/2022/12/22/fair-use-of-copyrighted-content-for-aiml-training/)
- The opinion's own example of a probable non-fair use is a system "that produces summaries of textbooks after being trained on the full texts of the books" and harms their market. — [MOJ opinion](https://www.gov.il/BlobFolder/legalinfo/machine-learning/he/18-12-2022.pdf)

#### Halakhic copyright norms
- The 1550s dispute between the Maharam of Padua and Giustiniani over a Mishneh Torah edition is the origin of the Jewish law of copyright. The Rema's ruling (Shu"t Rema #10) banned buying the competing edition. — [Netanel, Houston Law Review 2007](https://www.law.uh.edu/ipil/symposium/prior/final/Netanel.pdf); [Netanel, "Law of Copyright Since the Birth of Print"](https://escholarship.org/content/qt22s0h7sr/qt22s0h7sr_noSplash_5d7d2dc14b018cab2b8015fd2c54cf87.pdf?t=olcxxc)
- David Nimmer analyzes the Chatam Sofer's copyright rulings, alongside R. Mordechai Banet's Parashat Mordekhai. — [Nimmer, "In the Shadow of the Emperor"](https://escholarship.org/content/qt84n3n3pw/qt84n3n3pw_noSplash_f273cb903e9920e37192ca3874245258.pdf)
- Reprint bans in haskamot go back to 1518, when Sefer HaBahur received a 10-year ban. — [Tradition: Copyright in Jewish Law](https://traditiononline.org/wp-content/uploads/2019/06/Copyright-in-Jewish-Law.pdf)
- Contemporary treatments of digital IP in halakha: [Beth Din of America (Jan 2025)](https://bethdin.org/stolen-slides-copyright-and-halacha-in-a-digital-world/); [R. Israel Schneider on Daat](https://www.daat.ac.il/daat/english/halacha/schneider_1.htm)
- Din.org.il's rabbis hold that a book's inclusion in Otzar HaChochma or Bar-Ilan does not remove its copyright. — [din.org.il](https://din.org.il/2023/07/05/%D7%96%D7%9B%D7%95%D7%99%D7%95%D7%AA-%D7%99%D7%95%D7%A6%D7%A8%D7%99%D7%9D-%D7%91%D7%A1%D7%A4%D7%A8-%D7%A9%D7%A0%D7%9E%D7%A6%D7%90-%D7%91%D7%9E%D7%90%D7%92%D7%A8%D7%99%D7%9D-%D7%AA%D7%95%D7%A8%D7%A0/)

#### Contractual and terms-of-use constraints

| Source | Bot or AI-relevant restriction | Source link |
|---|---|---|
| Sefaria | Licensed per version; treat "unknown" as CC-BY-NC | [Copyright and Data Use](https://developers.sefaria.org/docs/usage-of-our-name-and-logo) |
| Otzaria library | No API or LLM use without written permission | [otzaria.org/license](https://otzaria.org/license) |
| HebrewBooks.org | Personal use only; no scrapers, robots or spiders | [terms](https://hebrewbooks.org/media/terms.html) |
| Al-HaTorah | No robots or spiders; no copying without consent | [terms](https://alhatorah.org/About:Terms_of_Use) |
| Kipa | All rights reserved; scraping prohibited | [terms](https://www.kipa.co.il/%d7%aa%d7%a0%d7%90%d7%99-%d7%a9%d7%99%d7%9e%d7%95%d7%a9/) |
| Mechon Mamre | Private study and teaching only | [copy.htm](https://mechon-mamre.org/copy.htm) |
| Torat Emet | Non-commercial (CC BY-NC-SA 2.5) except GFDL Wikisource books | [copyrights](https://www.toratemetfreeware.com/contents/copyrights2.html) |
| Chabad.org | Republishing requires contact or permission | [policy](https://www.chabad.org/library/article_cdo/aid/77062/jewish/Copyright-Policy.htm) |
| Otzar HaChochma | Ovadia Yosef and Oz VeHadar packages: no printing or text conversion | [price list](https://otzar.org/internetsite/23/pricelist_eng.pdf) |
| Bar-Ilan | No public API or data license; tender requires vendors' AI calls not to expose university information for model training | [tender](https://tiful.biu.ac.il/sites/tiful/files/michrazim/%D7%A4%D7%99%D7%AA%D7%95%D7%97-%D7%9E%D7%A2%D7%A8%D7%9B%D7%AA-%D7%A2%D7%91%D7%95%D7%A8-%D7%A4%D7%A8%D7%95%D7%99%D7%A7%D7%98-%D7%94%D7%A9%D7%95%D7%AA-%D7%9C%D7%A4%D7%A8%D7%A1%D7%95%D7%9D.pdf) |

#### Normative guardrails adopted by others
- Sefaria will not use AI to give halakhic rulings or personal advice, and aims to surface multiple views without picking "a single right answer". — [Sefaria AI](https://www.sefaria.org/ai)
- Dicta's Illuy says it is "not a substitute for a rabbi". — [iluy.dicta.org.il](https://iluy.dicta.org.il)
- OHRBIT runs only on a closed, vetted library and is designed to "admit when it has nothing rather than improvise". — [Times of Israel blog](https://blogs.timesofisrael.com/i-spent-a-day-trying-to-break-the-ous-torah-ai/)

### Inferences
- **Recommended pipeline:**
  1. Normalize the query and the corpus: strip nikud and ta'amim, expand abbreviations (a curated dictionary plus Dicta tools), and handle ktiv male/chaser.
  2. Retrieve with a hybrid of BM25 and domain embeddings over segment-level chunks (Patot-style), with modern-language summaries.
  3. Generate answers that cite canonical refs.
  4. Verify every ref through `/api/v3/texts`, check that quoted strings exist in the segment, and record the edition or numbering scheme (e.g. Maharam Cremona vs Prague).
  5. Label machine translations.
  6. Refuse psak and present multiple opinions with sources.
- **Legal design:**
  - ingest only content cleared by license (PD/CC0/CC-BY/CC-BY-SA, plus Dicta and Wikisource), keeping license and attribution metadata;
  - do not scrape HebrewBooks, Kipa, Yeshiva.org.il, Al-HaTorah or Otzaria;
  - for modern poskim, use citation-level references and short quotations unless licensed.
- The riskiest scenario under both the MOJ opinion and halakhic norms is a "Rav X bot" trained or indexed on one living-copyright author's complete responsa and used in that author's or publisher's market. A diverse, citation-oriented assistant is lower risk, but outputs that reproduce long verbatim passages are not covered by the opinion.
- Even where Israeli law may permit use, Orthodox publishers and rabbinic courts may treat unlicensed digitization as hasagat gevul. Securing publisher permission is also a matter of community legitimacy.

### Gaps
- No Israeli court ruling on AI training or outputs was found. The MOJ opinion is guidance only.
- No contemporary halakhic ruling specifically on training AI on sefarim was found.
- The reported 1998 Bnei Brak beit din edict against software piracy (signed by R. Elyashiv, R. Ovadia Yosef and R. Karelitz, as described in Netanel's book "From Maimonides to Microsoft") was not re-verified from a primary or online source this session.
- Whether short verbatim quotations in AI answers fall under the §19 "quotation" purpose has not been tested in Israeli courts.
- No open, licensed rabbinic abbreviation lexicon or edition-concordance dataset (e.g. mapping Maharam Prague to Cremona numbering) was found.
