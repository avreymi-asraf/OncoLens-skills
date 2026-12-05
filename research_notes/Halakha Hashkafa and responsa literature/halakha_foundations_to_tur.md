# Foundational layers of Halakha: from the Written Torah through the Rishonim and R. Ya'akov ben Asher's Arba'ah Turim (c. 1340)

## Q1. What are the canonical layers from Tanakh to the Tur, with dates, structure, standard citation conventions and common Hebrew abbreviations?

### Takeaway
The canon runs in eras: Tanakh, then the Tannaim (c. 10–220 CE: Mishnah, Tosefta, baraitot, halakhic midrashim), the Amoraim (c. 200–500: Yerushalmi, then Bavli), the Savoraim (c. 500–600), the Geonim (589–1038: She'iltot, Halakhot Pesukot, Halakhot Gedolot, early siddurim, Iggeret Rav Sherira) and the Rishonim (c. 11th century to 1563). Rishonic works fall into three regional schools (North Africa/Spain, Ashkenaz/France, Provence) and come together in the Rosh and the Tur. Each layer has its own way of being cited: chapter:mishnah; daf + amud (a/b); chapter:halakha plus Venice folio and column for the Yerushalmi; book/hilkhot chapter:halakha for the Mishneh Torah; section + siman for the Tur. Acronyms (רי"ף, רא"ש, רמב"ם, סמ"ג, בה"ג …) are the normal way to name Rishonim and Geonic works.

### Cited Findings

#### 1.0 Source base for these notes
- I pulled structured metadata (Hebrew title, authors, composition date and place, first printing, description, and every text version with its license) from Sefaria's public API on 5 Dec 2026 for about 60 representative titles, plus Sefaria's full table of contents (6,677 titles). Reference: [Sefaria TOC API](https://www.sefaria.org/api/index); per-title records use the pattern `https://www.sefaria.org/api/v2/raw/index/<Title>`, versions `https://www.sefaria.org/api/texts/versions/<Title>`, and authors `https://www.sefaria.org/api/v2/topics/<slug>`. These "Sefaria index/versions/author" links are cited below.
- Sefaria's composition dates are ranges assigned by Sefaria's editors. Where they disagree with encyclopedic sources, both are given.

#### 1.1 Periodization and the idea of a hierarchy of eras

| Era | Hebrew | Dates (as stated by source) | What it produced / key facts | Source |
|---|---|---|---|---|
| Zugot ("Pairs") | זוגות | Before the Tannaim; Hillel and Shammai were "the last generation of the Zugot" | Disputes between the Houses of Hillel and Shammai "are found throughout the Mishnah" (WP marks this sentence [citation needed]) | [WP: Tannaim](https://en.wikipedia.org/wiki/Tannaim) |
| Tannaim | תנאים | c. 10–220 CE (about 210 years); 5 generations; about 120 known Tannaim | Sages whose views are recorded in the Mishnah | [WP: Tannaim](https://en.wikipedia.org/wiki/Tannaim) |
| Amoraim | אמוראים | c. 200–500 CE; 761 named Amoraim (367 in the Land of Israel c. 200–350; 394 in Babylonia 200–500) | Gemara. First Babylonian Amoraim: Rav and Shmuel. Last: Ravina I, Rav Ashi, Ravina II (c. 500) | [WP: Amoraim](https://en.wikipedia.org/wiki/Amoraim) |
| Savoraim | סבוראים | c. 500 to c. 600 CE | "may have played a large role in giving the Talmud its current structure". Per Sherira, Rav Yose was the last Savora. Modern scholars speak of anonymous "Stammaim" | [WP: Savoraim](https://en.wikipedia.org/wiki/Savoraim) |
| Geonim | גְאוֹנִים | 589–1038 CE. Last gaon of Sura: Samuel b. Hofni (d. 1034). Last of Pumbedita: Hezekiah (d. 1040) | Heads of the Sura and Pumbedita academies. Recognized as the highest legal authorities of their time | [WP: Geonim](https://en.wikipedia.org/wiki/Geonim) |
| Rishonim | ראשונים | c. 11th–15th centuries, before the Shulchan Arukh (1563) and after the Geonim | Talmud commentaries, codes, novellae | [WP: Rishonim](https://en.wikipedia.org/wiki/Rishonim) |
| Acharonim | אחרונים | "roughly the 16th century to the present, and more specifically since the writing of the Shulchan Aruch … in 1563" (the same article dates the Rishonim "between the 11th and the 16th century") | Outside the scope of these notes (forward link only) | [WP: Acharonim](https://en.wikipedia.org/wiki/Acharonim) |

- **The Talmud marks its own close**: it states that Ravina and Rav Ashi were the "end of instruction" (Bava Metzia 86a). Many take this to mean they compiled the Bavli. — [WP: Savoraim](https://en.wikipedia.org/wiki/Savoraim); the Rambam gives the same account and Touger's note cites Bava Metzia 86a — [Sefaria: MT, Transmission of the Oral Law, seg. 23 (Touger)](https://www.sefaria.org/api/v3/texts/Mishneh_Torah,_Transmission_of_the_Oral_Law?version=english)
- **Hierarchy between eras**: "According to a widely held view in Orthodox Judaism, the Acharonim generally cannot dispute the rulings of rabbis of previous eras unless they find support from other rabbis in previous eras". This view "is not formally a part of halakha itself", and Menachem Elon argued it conflicts with *hilkheta kevatra'ei* (see Q2). — [WP: Rishonim](https://en.wikipedia.org/wiki/Rishonim); [WP: Acharonim](https://en.wikipedia.org/wiki/Acharonim)
- The same article adds that the Talmud does not let a later era argue with an earlier one without support. Amoraim challenged by Tannaitic sources (מיתיבי) often cannot "deflect the challenge". — [WP: Acharonim](https://en.wikipedia.org/wiki/Acharonim)
- "The distinction between the Rishonim and the Geonim is meaningful historically; in halakha … the distinction is less important." — [WP: Rishonim](https://en.wikipedia.org/wiki/Rishonim)

#### 1.2 Tanakh as halakhic source; the 613 commandments and their enumerations
- In Rabbinic Judaism the Talmud is "second in authority only to the Hebrew Bible (Tanakh)". — [WP: Talmud](https://en.wikipedia.org/wiki/Babylonian_Talmud)
- In rabbinic tradition the Oral Torah and the written Torah were "revealed alongside each other to Moses at Mount Sinai". The Mishnah is "arranged topically … rather than as a running commentary on Scripture", while the halakhic midrashim "organize legal material according to the sequence of biblical verses". Some laws are received traditions (*halakhah le-Moshe mi-Sinai*). — [WP: Mishnah](https://en.wikipedia.org/wiki/Mishnah)
- Genesis is the only book of the Torah "consisting almost entirely of stories, with just three explicit laws" (an illustration of uneven legal density across the Torah). — [Sefaria index: Genesis](https://www.sefaria.org/api/v2/raw/index/Genesis)
- 613 (תרי״ג מצוות): first recorded from R. Simlai, Makkot 23b (3rd century). 248 positive and 365 negative. One standard reckoning finds 77 positive and 194 negative commandments observable today, of which 26 apply only in the Land of Israel. The 613 "do not constitute a formal code of present-day halakha": the Shulchan Arukh does not refer to it, but the Mishneh Torah is prefaced by a count. — [WP: 613 commandments](https://en.wikipedia.org/wiki/613_commandments)
- Dissent: Ibn Ezra denied it was an authentic tradition. Ramban considered the count a rabbinic controversy but concedes it may be "a tradition from Moses at Mount Sinai". Rashbatz, Gersonides and the Vilna Gaon also qualified it. — [WP: 613 commandments](https://en.wikipedia.org/wiki/613_commandments)

| Enumeration | Hebrew | Author, date, place | Method / notes | Sources |
|---|---|---|---|---|
| Halakhot Gedolot (introduction) | הלכות גדולות (בה"ג) | Geonic; Sefaria dates 760–920, Babylonia; dominant attribution Shimon Kayyara | "earliest extant enumeration". First rabbinic work with an introduction | [WP: 613](https://en.wikipedia.org/wiki/613_commandments); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Halakhot_Gedolot) |
| Saadia Gaon's Sefer ha-Mitzvot | — | Geonic, 10th c. | "a simple list", later expanded by R. Yerucham Fishel Perlow (Sefaria has a "Commentary on Sefer Hamitzvot of Rasag") | [WP: 613](https://en.wikipedia.org/wiki/613_commandments); [Sefaria TOC](https://www.sefaria.org/api/index) |
| Rambam, Sefer HaMitzvot | ספר המצוות | Rambam, Fustat, 1167–1179; written in Arabic | 14 guiding principles (shorashim). Sharply criticizes earlier counts, especially BeHaG. Ramban wrote critical glosses (Hasagot HaRamban; on Sefaria) | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sefer_HaMitzvot); [WP: 613](https://en.wikipedia.org/wiki/613_commandments) |
| Sefer Yere'im | ספר יראים | Eliezer of Metz (c. 1115–1175); 1135–1165 | Based on BeHaG's count. 417 headings because commandments are grouped. Incorporates ethics | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sefer_Yereim); [Sefaria author](https://www.sefaria.org/api/v2/topics/eliezer-of-metz) |
| Semag | ספר מצוות גדול (סמ"ג) | Moses of Coucy, France, 1243–1247 | Based on the Mishneh Torah, "quoted on every page". Marks the entry of Rambam into Ashkenazi law | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sefer_Mitzvot_Gadol) |
| Semak | ספר מצוות קטן (סמ"ק) | Isaac of Corbeil (d. 1280); 1263–1277 | Abridges the Semag. Omits commandments not applicable after the Temple; mixes law, stories and ethics | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sefer_Mitzvot_Katan) |
| Sefer HaChinukh | ספר החינוך | Anonymous "Levite of Barcelona", 13th c. (Sefaria 1255–1285) | Rambam's count arranged in Torah-portion order. Each mitzvah: source, "shoresh" (rationale), law summary (from the MT), applicability. The editio princeps (Venice 1523) attribution to "Aaron" / R. Aharon HaLevi is rejected by scholars | [WP: Sefer ha-Chinuch](https://en.wikipedia.org/wiki/Sefer_ha-Chinuch); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sefer_HaChinukh) |
| (forward link) Chafetz Chaim's Sefer ha-Mitzvot | — | 20th c. | Rambam's count, limited to commandments applicable today | [WP: 613](https://en.wikipedia.org/wiki/613_commandments) |

#### 1.3 Tannaitic layer (Oral Torah)

| Work | Hebrew | Date / redactor / place | Structure and citation | Notes | Sources |
|---|---|---|---|---|---|
| Mishnah | מִשְׁנָה | Redacted by R. Judah ha-Nasi, late 2nd/early 3rd c., at Beit Shearim or Sepphoris (Sefaria 190–230). Mostly Mishnaic Hebrew. First printed Naples 1492 | 6 orders (sedarim): Zeraim 11, Moed 12, Nashim 7, Nezikin 10, Kodashim 11, Tohorot 12 = **63 tractates**, then chapters (perakim), then paragraphs (mishnayot). Mnemonic "Z'MaN NaKaT". Also called "Shas" (six orders). Cited Tractate chapter:mishnah (Sefaria: "Mishnah Berakhot 1:1"; Hebrew משנה ברכות) | Anonymous rulings traditionally ascribed to R. Meir / R. Akiva's school; contains some later additions | [WP: Mishnah](https://en.wikipedia.org/wiki/Mishnah); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Mishnah_Berakhot); Sefaria TOC lists 63 Mishnah tractates ([TOC](https://www.sefaria.org/api/index)) |
| Tosefta | תוספתא | Late 2nd c. material, redacted after the Mishnah. Majority of Geonim/Rishonim (Sherira, Rav Nissim, Rambam, Rashi) attribute it to R. Hiyya; Meiri says Bar Kappara | Same orders and tractates as the Mishnah, but no Tamid, Middot, Kinnim or Avot. About 3 times as long. Chapter and halakha numbering differ from the Mishnah. Two text bases on Sefaria: Vilna edition (61 entries, since Kelim is split in 3) and Lieberman edition (33 tractates: Zeraim, Moed, Nashim and Bava Kamma/Metzia/Batra) | Often attributes anonymous Mishnaic rulings to named Tannaim; sometimes contradicts the Mishnah | [WP: Tosefta](https://en.wikipedia.org/wiki/Tosefta); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Tosefta_Berakhot); [Sefaria TOC](https://www.sefaria.org/api/index) |
| Baraita (pl. baraitot) | בָּרַיְתָא | Tannaitic traditions "outside" the Mishnah | In the Talmud, introduced by *tanya* / *tanu rabbanan* (Mishnah quotes by *tnan*). Main collections: Tosefta and the halakhic midrashim | "somewhat less" authority than the Mishnah | [WP: Baraita](https://en.wikipedia.org/wiki/Baraita) |
| Mekhilta de-Rabbi Yishmael | מכילתא דרבי ישמעאל | c. 3rd c., Land of Israel, school of R. Yishmael. First printed Istanbul 1515 | Halakhic midrash on Exodus. Covers about a quarter of Exodus's chapters, beginning with the first commandment | "quoted often" in later literature | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Mekhilta_DeRabbi_Yishmael) |
| Mekhilta de-Rabbi Shimon b. Yochai | מכילתא דרבי שמעון בן יוחאי | No full manuscript survives. Reconstructed from Midrash HaGadol citations and 3 partial manuscripts (Hoffmann, Frankfurt 1905) | Exodus | Quoted far less than the Mekhilta de-R. Yishmael. Sefaria's own short and long descriptions contradict each other on whether it is from R. Akiva's or R. Yishmael's school (see Gaps) | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Mekhilta_DeRabbi_Shimon_Ben_Yochai) |
| Sifra | ספרא | Sefaria 250–350. Mostly in the style of R. Akiva's school | Leviticus | "frequently quoted in the Talmud" | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sifra) |
| Sifrei Bamidbar | ספרי במדבר | c. 3rd c., Land of Israel, mainly R. Yishmael's school | Numbers, starting from chapter 5 | Much aggadic material | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sifrei_Bamidbar) |
| Sifrei Devarim | ספרי דברים | Sefaria dates it c. 200. Halakhic core from R. Akiva's school | Deuteronomy. Opens and closes with aggadic sections "that resemble the style of the school of Rabbi Yishmael" | Finkelstein critical edition (JTS) | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sifrei_Devarim) |
| Sifrei Zuta | ספרי זוטא | 3rd c. Lost for centuries; reconstructed from quotations and Genizah fragments; published Leipzig 1917 | Numbers | R. Akiva's group of midrashim, but with a unique style | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sifrei_Zuta) |
| Midrash Tannaim | מדרש תנאים על ספר דברים | Sefaria's text is the Berlin 1908 edition | Deuteronomy | — | [Sefaria versions](https://www.sefaria.org/api/texts/versions/Midrash_Tannaim_on_Deuteronomy) |

- Rambam's account: R. Yishmael composed the Mekhilta from "These are the names" (Exodus) to the end of the Torah, and R. Akiva "also composed a Mechilta" (Touger's spelling) (Touger notes this is known today as Mekhilta de-Rashbi). All of these predate the Bavli. — [Sefaria: MT, Transmission of the Oral Law, seg. 28](https://www.sefaria.org/api/v3/texts/Mishneh_Torah,_Transmission_of_the_Oral_Law?version=english)
- The Rambam names his sources for the Mishneh Torah as "both Talmuds, Tosefta, and the halachic Midrashim, principally Sifra and Sifre". — [WP: Mishneh Torah](https://en.wikipedia.org/wiki/Mishneh_Torah)

#### 1.4 Amoraic layer: the two Talmuds; the minor tractates

| Work | Hebrew | Date / place | Structure and citation | Notes | Sources |
|---|---|---|---|---|---|
| Talmud Yerushalmi (Jerusalem / Palestinian Talmud) | תַּלְמוּד יְרוּשַׁלְמִי | Compiled late 4th to first half of 5th c. in Galilee (Tiberias, Caesarea, Sepphoris), in Galilean Aramaic. Sefaria 375–425. First printed Venice 1523 | **39 tractates** with Gemara (Sefaria TOC; Venice list = Zeraim 11, Moed 12, Nashim 7, Nezikin 8, plus Niddah). The Venice editio princeps came in four volumes, one per order, and is paginated by folio plus a letter **a–d** (e.g., Berakhot 2a–14d), unlike the Bavli's a/b. Also cited by chapter:halakha | Leiden MS Or. 4720 (copied 1289 by Jehiel b. Jekuthiel Anav) is the only complete manuscript. Predates the Bavli "by about a century" | [WP: Jerusalem Talmud](https://en.wikipedia.org/wiki/Jerusalem_Talmud); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Jerusalem_Talmud_Berakhot); [Sefaria TOC](https://www.sefaria.org/api/index) |
| Talmud Bavli (Babylonian Talmud) | תלמוד בבלי | Traditionally compiled by Rav Ashi and Ravina II c. 500, "more likely … the middle of the sixth century". Sefaria 450–550. First printed tractate: Berakhot, Soncino 1483 | **37 tractates** with Gemara (Sefaria TOC). **2,711 pages** in the Daf Yomi count, which takes Tractate Shekalim from the Jerusalem Talmud (2,702 until 1975, when a longer edition of Shekalim was adopted). Cited Tractate + daf + amud: "Berakhot 2a" (Sefaria's first ref). Hebrew amud marks "." / ":" or ע"א / ע"ב. Pages start at daf ב | "considered the more authoritative" of the two | [WP: Talmud](https://en.wikipedia.org/wiki/Babylonian_Talmud); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Berakhot); [Sefaria versions (firstSectionRef "Berakhot 2a")](https://www.sefaria.org/api/texts/versions/Berakhot); [WP: Daf Yomi](https://en.wikipedia.org/wiki/Daf_Yomi); [heWP: צורת הדף](https://he.wikipedia.org/wiki/צורת_הדף) |

- Rambam: "Rav Ashi composed the Babylonian Talmud in Shin'ar approximately one hundred years after Rabbi Yochanan composed the Jerusalem Talmud." — [Sefaria: MT, Transmission of the Oral Law, seg. 23](https://www.sefaria.org/api/v3/texts/Mishneh_Torah,_Transmission_of_the_Oral_Law?version=english)
- **Minor tractates** (מסכתות קטנות) are "normally printed at the end of Seder Nezikin". The 7 "minor" ones are Sefer Torah, Mezuzah, Tefillin, Tzitzit, Avadim, Gerim and Kutim. Wikipedia says there are also seven "external tractates" (not part of the Mishnah canon, "occasionally used in halakhic discussions"), but its list names six: Avot de-Rabbi Natan, Soferim, Kallah, Kallah Rabbati, Derekh Eretz Rabbah and Derekh Eretz Zuta. Soncino published a full translation in two volumes; the Yale Judaica Series translated ADRN and Semahot. — [WP: Minor tractates](https://en.wikipedia.org/wiki/Minor_tractates)
- Sefaria defines the minor tractates as "works written in the style of the Mishnah on topics for which there is no specific tractate in the Mishnah or Talmud", and classes Semachot (Evel Rabbati) among them, which supplies the seventh external tractate. — [Sefaria: Soferim](https://www.sefaria.org/api/v2/raw/index/Tractate_Soferim); [Semachot](https://www.sefaria.org/api/v2/raw/index/Tractate_Semachot)
- Dates per Sefaria: Soferim was "likely compiled in the eighth century in Israel" (laws of Torah scrolls and public reading). Semachot (originally "Evel Rabbati", laws of death and mourning) dates somewhere between the 3rd and 8th centuries. Avot de-Rabbi Natan dates 650–950, with its date and relationship to Avot debated. — [Sefaria: Soferim](https://www.sefaria.org/api/v2/raw/index/Tractate_Soferim); [Semachot](https://www.sefaria.org/api/v2/raw/index/Tractate_Semachot); [ADRN](https://www.sefaria.org/api/v2/raw/index/Avot_DeRabbi_Natan)

#### 1.5 Geonic halakhic literature (excluding responsa)

| Work | Hebrew | Author / date / place | Genre and structure | Reception / notes | Sources |
|---|---|---|---|---|---|
| She'iltot de-Rav Achai | שאילתות דרב אחאי גאון | Achai (Aha) of Shabcha (רב אחא [אחאי] משַׁבָּחָא). Never actually gaon; left Babylonia for the Land of Israel c. 752–753. Sefaria dates 705–745 (place given as "Talmudic Israel"). First printed Venice 1546 | Aramaic legal homilies arranged by **Torah order**. Each *sheilta* opens with a commandment, then poses a legal question | "First extant rabbinic work written after the Talmud's completion" | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sheiltot_d%27Rav_Achai_Gaon); [WP: Achai Gaon](https://en.wikipedia.org/wiki/Achai_Gaon) |
| Halakhot Pesukot | הלכות פסוקות | Attributed to Yehudai Gaon (Sura, blind, dictated to scribes). Some say Makhir of Narbonne; R. Brody argues it was written outside Mesopotamia. 8th c. | Condensed chapters on common halakhic themes, in Jewish Babylonian Aramaic | Hai Gaon: what the sages "did not hear from his mouth they do not attribute to him when it contains a difficulty, nor do we rely on it". Editions: Schlossberg (Versailles 1886, Oxford MS); Sassoon MS (published 1951) | [WP: Halachot Pesukot](https://en.wikipedia.org/wiki/Halachot_Pesukot) |
| Halakhot Gedolot (BeHaG) | הלכות גדולות (בה"ג) | Dominant view: Shimon Kayyara (Sherira, Hai, Ramban). "Other authors, in particular from France, Germany and Italy" ascribe it to Yehudai Gaon; Ginzberg held that the Babylonian recension is Yehudai's and the Spanish recension Kayyara's expansion. Sefaria 760–920, Babylonia. First printed Venice 1548 | Comprehensive summary of Talmudic law "in the language and style of the Babylonian Talmud". First rabbinic work with an introduction, which contains one of the first 613 counts. Several recensions (Babylonian and Spanish) | Sources reportedly include the She'iltot and Halakhot Pesukot | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Halakhot_Gedolot); [WP: Halachot Gedolot](https://en.wikipedia.org/wiki/Halachot_Gedolot) |
| Seder (Siddur) Rav Amram | (סדר רב עמרם; Hebrew title form not in fetched sources) | Amram b. Sheshna, gaon of Sura (d. 875). c. 850 | A long responsum to the Jews of al-Andalus. Prayer texts plus Talmudic and Geonic regulations as running commentary | "First to arrange a complete liturgy". Foundation of both the Spanish-Portuguese and German-Polish rites. Heavily interpolated; the selichot part is later. First complete print Warsaw 1865 | [WP: Amram Gaon](https://en.wikipedia.org/wiki/Amram_Gaon); [WP: Siddur](https://en.wikipedia.org/wiki/Siddur) |
| Siddur Rav Saadia Gaon | — | Saadia Gaon (Sura), about half a century after Amram (10th c.) | Siddur whose rubrics (instructions) are in Judeo-Arabic | With Seder Rav Amram, a basis of Machzor Vitry | [WP: Siddur](https://en.wikipedia.org/wiki/Siddur) |
| Iggeret Rav Sherira Gaon | אגרת רב שרירא גאון | Sherira b. Hanina (c. 906–c. 1006), gaon of Pumbedita 968–998. Written 987 in reply to the community of Kairouan | History of the Oral Torah from the Mishnah to the Geonim. Several versions exist (Sefaria presents two) | The traditional authority for Rebbi's redaction of the Mishnah, Rav Yose as last Savora, and Tosefta-vs-Mishnah authority | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Epistle_of_Rav_Sherira_Gaon); [WP: Sherira Gaon](https://en.wikipedia.org/wiki/Sherira_Gaon); [WP: Mishnah](https://en.wikipedia.org/wiki/Mishnah); [WP: Savoraim](https://en.wikipedia.org/wiki/Savoraim) |

#### 1.6 Rishonim: North Africa and Spain

| Work (Hebrew) | Author (Hebrew), dates, place | Genre / structure | Reception / notes | Sources |
|---|---|---|---|---|
| Commentary of Rabbeinu Chananel (רבינו חננאל) | Chananel b. Chushiel (רבנו חננאל), 965–1055, Kairouan. "One of the first rishonim"; studied under the last Geonim | Talmud commentary. In the Vilna edition it is printed on the page in many tractates, mainly Moed and Nezikin. Fragments of Nezikin, Berakhot and Chullin were printed recently from manuscript | Sefaria calls it "the first commentary ever written on the Talmud" (a Sefaria claim) | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Rabbeinu_Chananel_on_Pesachim); [Sefaria author](https://www.sefaria.org/api/v2/topics/rabeinu-chananel) |
| Rav Nissim Gaon on Berakhot (רב נסים גאון) | Nissim b. Jacob, 990–1062, Kairouan | Commentary; printed in the Vilna Berakhot margin | Sefaria files him under Rishonim despite the "Gaon" title | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Rav_Nissim_Gaon_on_Berakhot); [Sefaria author](https://www.sefaria.org/api/v2/topics/nissim-gaon); [heWP: צורת הדף](https://he.wikipedia.org/wiki/צורת_הדף) |
| **Rif**: Sefer HaHalakhot / Hilkhot HaRif (רי"ף) | R. Yitzchak Alfasi (ר׳ יצחק אלפסי), 1013 Qal'at Bani Hammad (Algeria) to 1103 Lucena. Studied in Kairouan under R. Nissim and R. Chananel; moved to Fez in 1045 | Talmud-shaped digest of the practical law. Drops the deliberation and all non-halakhic material; covers only tractates relevant to practice in his day (Sefaria has 25 entries, incl. Halakhot Ketanot). Sefaria dates 1085–1105; first printed Constantinople 1509 | "the first fundamental work of halakhic literature". Rambam: it "contains all the decisions and laws we need in our day". One of the three pillars | [WP: Isaac Alfasi](https://en.wikipedia.org/wiki/Isaac_Alfasi); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Rif_Berakhot); [Sefaria TOC](https://www.sefaria.org/api/index) |
| Ri Migash, Chiddushim (חדושי הר"י מיגאש) | Joseph ibn Migash (יוסף אבן מיגאש), 1077 Seville to 1141 Lucena; student of the Rif | Analytical Talmud commentary. Covered at least half the Talmud; Bava Batra and Shevuot survive | Rambam introduces the opinions of the Rif and Ri Migash with "my teachers have decided" (Wikipedia adds that no direct source confirms Ri Migash as Rambam's teacher) | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Ri_Migash_on_Bava_Batra); [Sefaria author](https://www.sefaria.org/api/v2/topics/joseph-ibn-migash); [WP: Mishneh Torah](https://en.wikipedia.org/wiki/Mishneh_Torah) |
| Rambam, Commentary on the Mishnah (פירוש המשנה; Sefaria: רמב"ם על משנה) | R. Moshe b. Maimon (רמב"ם), 1137 Córdoba to 1204 Fustat | First commentary on the entire Mishnah. Judeo-Arabic (read in Hebrew translation). Begun at 23 in Spain, finished 7 years later in Egypt (1160–1168). Often gives the halakhic ruling | — | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Rambam_on_Mishnah_Berakhot); [Sefaria author](https://www.sefaria.org/api/v2/topics/rambam) |
| **Mishneh Torah** / Yad HaChazakah (מִשְׁנֵה תוֹרָה; ספר יד החזקה) | Rambam, Egypt, 1170–1180 (Wikipedia); Sefaria gives 1176–1178. The introduction dates itself "1108 years after the destruction of the Temple, 4937 years after the creation", which Touger converts to 1177 CE, adding that the Rambam apparently composed and revised the work over a number of years. First printed Rome 1474 (Sefaria) | Hebrew code in **14 books, 1,000 chapters**: books, then sections (*hilkhot*), then chapters, then paragraphs (*halakhot*). Covers all of Jewish law, including Temple-era law. States only final rulings and almost never cites sources. Cited "Mishneh Torah, Hilkhot Shabbat 1:1" (Sefaria: משנה תורה, הלכות שבת) | Strong early opposition (Ra'avad, R. Yonah) over the missing sources and fear it would replace Talmud study. One of the three pillars | [WP: Mishneh Torah](https://en.wikipedia.org/wiki/Mishneh_Torah); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Mishneh_Torah,_Sabbath); [Sefaria: MT intro, Touger notes 34–35](https://www.sefaria.org/api/v3/texts/Mishneh_Torah,_Transmission_of_the_Oral_Law?version=english) |
| Ramban: Chiddushei HaRamban (חידושי רמב"ן); Milchemet Hashem (מלחמת השם); Hasagot on Sefer HaMitzvot; Torat HaAdam; Hilkhot Niddah; Hilkhot HaRamban on Nedarim | R. Moshe b. Nachman (רמב״ן), 1194 Girona to 1270 Akko | Talmud novellae (Sefaria 1220–1270). Milchemet Hashem defends the Rif against the Ba'al HaMa'or (Sefaria base texts: Rif and HaMa'or; dated 1212, Girona; printed 1552) | One of the five secondary authorities in the Beit Yosef (see Q2) | [Sefaria index: Chiddushei Ramban](https://www.sefaria.org/api/v2/raw/index/Chiddushei_Ramban_on_Shabbat); [Milchemet Hashem](https://www.sefaria.org/api/v2/raw/index/Milchemet_Hashem_on_Berakhot); [Sefaria author](https://www.sefaria.org/api/v2/topics/ramban); [Sefaria TOC](https://www.sefaria.org/api/index) |
| Rashba: Chiddushei HaRashba (רשב״א); Torat HaBayit HaArokh / HaKatzar (תורת הבית) | R. Shlomo ibn Adret (רשב"א), 1235–1310, Barcelona; Ramban's student | Novellae with definitive rulings (1270–1310). Torat HaBayit covers home ritual law (kashrut, niddah, mikveh). The Ra'ah attacked it in *Bedek HaBayit*; the Rashba replied in *Mishmeret HaBayit* | Beit Yosef secondary authority | [Sefaria index: Rashba](https://www.sefaria.org/api/v2/raw/index/Rashba_on_Berakhot); [Torat HaBayit](https://www.sefaria.org/api/v2/raw/index/Torat_HaBayit_HaAroch); [Sefaria author](https://www.sefaria.org/api/v2/topics/rashba1) |
| Ra'ah: Chiddushei HaRa'ah (חדושי הרא"ה); Bedek HaBayit | R. Aharon HaLevi (אהרן הלוי), b. 1235 Girona. Died 1290 per Sefaria, c. 1303 per Wikipedia. Ramban's student; descendant of the Ba'al HaMa'or | Commentary on Ketubot (plus Sukkah and Beitzah). His other "Chiddushim" are essentially on the Rif | — | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Chiddushei_HaRa%27ah_on_Ketubot); [Sefaria author](https://www.sefaria.org/api/v2/topics/aharon-halevi); [WP: Sefer ha-Chinuch](https://en.wikipedia.org/wiki/Sefer_ha-Chinuch) |
| Ritva: Chiddushei HaRitva (ריטב"א) | R. Yom Tov b. Avraham Ishbili, b. c. 1250 Seville, d. 1320 (Sefaria) | Concise Talmud novellae (1280–1320) | "a mainstay of yeshiva study to this day" | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Ritva_on_Berakhot); [Sefaria author](https://www.sefaria.org/api/v2/topics/ritva) |
| Ran (ר"ן) on the Rif and on Talmud (Nedarim) | R. Nissim b. Reuven of Girona, c. 1320 Barcelona to c. 1376 | Practical-halakha commentary (1325–1375). His Nedarim commentary is printed on the Vilna page as the main commentary there, since the "Rashi" on Nedarim is of doubtful authorship | "the preeminent Spanish halakhic authority of his generation". Beit Yosef secondary authority | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Ran_on_Nedarim); [Sefaria author](https://www.sefaria.org/api/v2/topics/nissim-of-gerona-%28ran%29) |
| Nimukei Yosef (נימוקי יוסף) on the Rif | R. Yosef ibn Habib (Chaviva) (יוסף חביבא), c. 1340–1420, Spain | Commentary on Hilkhot HaRif (Sefaria's Hebrew description: "פירוש מהמאה ה-15"; composition dated 1330–1410). First printed Constantinople 1509 | Printed around the Rif in Vilna | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Nimukei_Yosef_on_Bava_Kamma); [Sefaria author](https://www.sefaria.org/api/v2/topics/yosef-ibn-habib) |
| Talmidei Rabbeinu Yonah on the Rif, Berakhot (רבינו יונה על ברכות) | School of R. Yonah of Girona (Sefaria 1220–1300) | Commentary on Rif Berakhot | Printed around the Rif at the back of Vilna Berakhot | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Rabbeinu_Yonah_on_Berakhot); [heWP: צורת הדף](https://he.wikipedia.org/wiki/צורת_הדף) |
| Maggid Mishneh (מגיד משנה) on the MT | Vidal of Tolosa (וידאל די טולושא), b. 1283 in Tolosa, d. 1360 (Sefaria, which places the work in Girona); Wikipedia: "Vidal de Toulouse" | Covered the whole MT originally; only part survives (1310–1360). First printed Constantinople 1509 | Karo explains obscure passages of the Rambam "על פי מה שפירשו בו מגיד משנה והר"ן" (by what the Maggid Mishneh and the Ran explained; my translation) (Beit Yosef intro) | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Maggid_Mishneh_on_Mishneh_Torah,_Sabbath); [Sefaria author](https://www.sefaria.org/api/v2/topics/vidal-of-tolosa); [Beit Yosef intro](https://images.shulcloud.com/29/uploads/Approaches-to-Psak-Halacha/Beis_Yosef.pdf) |
| Migdal Oz (מגדל עוז) on the MT | Shem Tov ibn Gaon, 1283 Soria to c. 1330; Rashba's student | Defends Rambam against Ra'avad (1298–1322). "The first systematic attempt to trace the sources" of the MT | — | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Migdal_Oz_on_Mishneh_Torah,_Sabbath); [Sefaria author](https://www.sefaria.org/api/v2/topics/shem-tov-ben-avraham-ibn-gaon) |
| Rabbeinu Yerucham: Sefer Meisharim; Toldot Adam ve-Chava | Yerucham b. Meshullam (רבנו ירוחם), c. 1290 (born in Provence) to 1350; student of the Rosh | Two halakhic works, published together | Not on Sefaria. Sefaria's "Issur V'Heter L'Rabbeinu Yerucham" is **misattributed**: it is by a French Yerucham, student of R. Peretz | [Sefaria author](https://www.sefaria.org/api/v2/topics/rabbenu-yeruham); [Sefaria index: Issur V'Heter](https://www.sefaria.org/api/v2/raw/index/Issur_V%27Heter_L%27Rabbeinu_Yerucham) |
| Sefer Abudarham (אבודרהם) | R. David b. Yosef Abudarham, Seville (Sefaria 1330–1340) | Laws, customs and commentary on the prayers. First printed Lisbon 1489 | Among the most widely accepted liturgical commentaries | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Abudarham); [Sefaria author](https://www.sefaria.org/api/v2/topics/abudarham) |
| Meiri, Beit HaBechirah (בית הבחירה; Sefaria: מאירי על …) | R. Menachem b. Shlomo HaMeiri (המאירי), 1249–1315, Perpignan | Talmud commentary on 35 tractates | Largely unavailable until modern times (Sefaria: "rediscovered in the early 20th century"; Meiri on Berakhot first printed Warsaw 1911). Sefaria files him under Provence; Wikipedia calls him Catalan | [WP: Menachem Meiri](https://en.wikipedia.org/wiki/Menachem_Meiri); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Meiri_on_Berakhot); [Sefaria author](https://www.sefaria.org/api/v2/topics/menachem-meiri) |

#### 1.7 Rishonim: Ashkenaz and Northern France (plus one Italian work)

| Work (Hebrew) | Author, dates, place | Genre / structure | Reception / notes | Sources |
|---|---|---|---|---|
| Rashi on the Talmud (רש״י) | R. Shlomo b. Yitzchak, 1040–1105, Troyes; studied in Worms and Mainz | Concise running commentary on the plain meaning (Sefaria 1065–1115) | Printed on the inner margin of the Talmud page | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Rashi_on_Berakhot); [Sefaria author](https://www.sefaria.org/api/v2/topics/rashi); [WP: Tosafot](https://en.wikipedia.org/wiki/Tosafot) |
| Tosafot (תוספות) | The Tosafists, 12th–13th c., France and Germany (Sefaria 1150–1350). The first were Rashi's sons-in-law and grandsons | "Critical and explanatory glosses". Their comments on almost every tractate "were collected, edited, augmented and passed on for generations" | Printed on the outer margin, opposite Rashi, in almost all editions. Related works on Sefaria: Tosafot HaRosh, Tosafot Rid, Piskei Tosafot | [WP: Tosafot](https://en.wikipedia.org/wiki/Tosafot); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Tosafot_on_Berakhot); [Sefaria TOC](https://www.sefaria.org/api/index) |
| Rabbeinu Tam, Sefer HaYashar (halakhic) | R. Ya'akov b. Meir (רבינו תם), 1100 Ramerupt to 1171 Troyes; Rashi's grandson | Novellae and responsa. Aims to resolve Talmudic textual problems without emending the text. All current editions are fragments, and "even the best editions show considerable corruption" | One of the French Tosafists and "a leading authority on Halakha". Tefillin dispute with Rashi over the order of the passages: per the article, the Shulchan Arukh requires Rashi's order, recommends wearing both sets, and reportedly limits wearing Tam's to those known to be very pious. His responsa were published by Yosef Kafih (1968) | [WP: Rabbeinu Tam](https://en.wikipedia.org/wiki/Rabbeinu_Tam) |
| Machzor Vitry (מחזור ויטרי) | R. Simchah of Vitry (d. 1105), Rashi's disciple | Prayer book with legal rulings (1055–1105) | Built on Seder Rav Amram and Saadia's siddur | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Machzor_Vitry); [WP: Siddur](https://en.wikipedia.org/wiki/Siddur) |
| Ra'avan, Even HaEzer (also Tzafnat Pa'neach / Sefer Ra'avan) | R. Eliezer b. Nathan of Mainz (ראב״ן), 1090–1170; early Tosafist | Responsa in two sections at the beginning and end, with legal decisions in the middle "arranged … as a commentary to the Babylonian Talmud". His introduction names "the legal books of Moed, Nezikin, and Nashim". First edition Prague 1610 | Great-grandfather of the Rosh. Not on Sefaria | [WP: Eliezer ben Nathan](https://en.wikipedia.org/wiki/Eliezer_ben_Nathan) |
| Ra'avyah, Sefer Avi HaEzri / Sefer Ra'avyah | R. Eliezer b. Yoel HaLevi of Bonn (ראבי״ה), c. 1140–1225; rabbi of Cologne from 1200; Ra'avan's grandson | Compendium of halakhic essays developed into a book | Strong influence on the Rosh; signatory of the Takkanot SHUM. Not on Sefaria | [WP: Eliezer ben Joel HaLevi](https://en.wikipedia.org/wiki/Eliezer_ben_Joel_HaLevi) |
| Sefer Yere'im (ספר יראים) | R. Eliezer of Metz, c. 1115–1175 | Mitzvot-based code with ethics (see 1.2) | — | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sefer_Yereim) |
| Sefer HaTerumah (ספר התרומה) | R. Baruch b. Yitzchak (c. 1140 France to 1212 Land of Israel per Sefaria, which notes he is often confused with a namesake). Sefaria places the work in Worms, 1190–1210 | Concise, practical statements of law with a summarizing table of contents: shechitah, Shabbat, marriage, Land-of-Israel agricultural law. First printed Venice 1523 | "often cited as auth[oritative]" by later authorities | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sefer_HaTerumah); [Sefaria author](https://www.sefaria.org/api/v2/topics/barukh-ben-isaac-of-worms) |
| Or Zarua (אור זרוע) | R. Yitzchak b. Moshe of Vienna, c. 1180–1250 | Traces laws from the Talmudic passage onward (Sefaria 1240–1280). First printed Zhitomir 1862 | Key preserver of Tosafist opinions, though not widely circulated in the Middle Ages | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Ohr_Zarua); [Sefaria author](https://www.sefaria.org/api/v2/topics/yitzchak-ben-moshe-of-vienna) |
| Semag; Semak (ספר מצוות גדול / קטן) | Moses of Coucy; Isaac of Corbeil | See 1.2. Sefaria also has the Haggahot Rabbeinu Peretz on the Semak | Semag is a Beit Yosef secondary authority | [Sefaria index: Semag](https://www.sefaria.org/api/v2/raw/index/Sefer_Mitzvot_Gadol); [Semak](https://www.sefaria.org/api/v2/raw/index/Sefer_Mitzvot_Katan) |
| The Mordechai (מרדכי) | R. Mordechai b. Hillel HaKohen, c. 1250 (Sefaria: 1240) to 1298, killed in Nuremberg in the Rintfleisch massacres; student of Maharam of Rothenburg | Halakhic compilation on the Talmud citing about 350 authorities; for many Ashkenazi authors it is now the only source | Wide authority; a source of the Shulchan Arukh; printed as an appendix to the Talmud. A Beit Yosef secondary authority | [WP: Mordecai ben Hillel](https://en.wikipedia.org/wiki/Mordecai_ben_Hillel); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Mordechai_on_Bava_Batra) |
| Hagahot Maimoniyot (הגהות מיימוניות; abbreviated הגהמי״י) | R. Meir HaKohen of Rothenburg, late 13th c.; Maharam's student | Running notes on the MT recording Ashkenazi rulings, plus *Teshuvot Maimoniyot* at the end of each book | "one of the most important sources for the halachic rulings of medieval Ashkenazi rabbis". Printed at the bottom of the page in many MT editions. Not on Sefaria | [WP: Meir HaKohen](https://en.wikipedia.org/wiki/Meir_HaKohen); [WP: Mishneh Torah](https://en.wikipedia.org/wiki/Mishneh_Torah) |
| Shibbolei HaLeket (שבלי הלקט) (Italy) | R. Tzidkiyah b. Avraham Anav, c. 1210–1280, Rome; studied in Würzburg | Mainly Orach Chaim topics. Built on Geonic responsa, Rashi's school and Isaiah di Trani | — | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Shibbolei_HaLeket); [Sefaria author](https://www.sefaria.org/api/v2/topics/zedekiah-ben-abraham-harofei) |

#### 1.8 Rishonim: Provence

| Work | Author, dates, place | Genre / structure | Notes | Sources |
|---|---|---|---|---|
| Ra'avad (ראב"ד): Hasagot on the Mishneh Torah; Hasagot on the Rif | R. Avraham b. David of Posquières, c. 1125–1198 | Critical glosses: on the MT (1175–1195) and on Hilkhot HaRif | His MT glosses are "printed parallel to virtually all editions" of the MT | [Sefaria index: MT glosses](https://www.sefaria.org/api/v2/raw/index/Hasagot_HaRa%27avad_on_Mishneh_Torah,_Sabbath); [on Rif](https://www.sefaria.org/api/v2/raw/index/Hasagot_HaRa%27avad_Bava_Kamma); [Sefaria author](https://www.sefaria.org/api/v2/topics/raavad); [WP: Mishneh Torah](https://en.wikipedia.org/wiki/Mishneh_Torah) |
| Ba'al HaMa'or: Sefer HaMa'or (HaMa'or HaKatan on Berakhot, Moed and Chullin; HaMa'or HaGadol on Nashim and Nezikin) | R. Zerachiah HaLevi (זרחיה הלוי), c. 1130 Girona to 1186 Lunel | Critical commentary on the Rif (Sefaria 1130–1170). First printed Venice 1552 | Ramban's Milchemet Hashem answers it (Sefaria lists HaMa'or among its base texts) | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/HaMaor_HaKatan_on_Berakhot); [Sefaria author](https://www.sefaria.org/api/v2/topics/zerachiah-ha-levi-of-girona); [Sefaria TOC](https://www.sefaria.org/api/index) |
| HaIttur (Ittur Soferim) | R. Yitzchak b. Abba Mari of Marseille, c. 1122–c. 1193 | Code in 3 parts (1170–1193): jurisprudence incl. marriage and divorce; shechitah, milah, tzitzit, tefillin and weddings; "Aseret HaDibrot" on the festivals. Part 1 printed Venice 1608; complete edition Lemberg 1860 | Corresponded with Rabbeinu Tam. Not on Sefaria | [WP: Isaac ben Abba Mari](https://en.wikipedia.org/wiki/Isaac_ben_Abba_Mari) |
| Sefer HaManhig (Manhig Olam) | R. Avraham b. Natan HaYarchi ("of Lunel"); studied at Dampierre; settled in Toledo 1204 | Responsa, plus extracts from the Rif, Ibn Ghiyyat and HaIttur (begun 1204) | Little halakhic influence, but a unique record of customs in France, Germany, Provence, England and Spain. Not on Sefaria | [WP: Abraham ben Nathan](https://en.wikipedia.org/wiki/Abraham_ben_Nathan) |
| Orchot Chaim (halakhic) | R. Aharon b. Ya'akov HaKohen of Narbonne; exiled 1306; wrote on Majorca before 1327 | Compilation of Talmudic law. Part 1 (prayer, Shabbat, festivals) printed Florence 1752 | Soon superseded by the Tur. Not on Sefaria (name clash: Sefaria's "Orchot Chaim" is the Rosh's ethical will) | [WP: Aaron ben Jacob ha-Kohen](https://en.wikipedia.org/wiki/Aaron_ben_Jacob_ha-Kohen); [Sefaria index: Orchot Chaim L'HaRosh](https://www.sefaria.org/api/v2/raw/index/Orchot_Chaim_L%27HaRosh) |
| Kol Bo (כל בו) | Anonymous. Karo and the Chida saw it as an abridgment of Orchot Chaim; Benjacob as an earlier draft of it | Unordered code ending with mourning laws (No. 115), followed by miscellanea: takkanot of Rabbeinu Gershom and Rabbeinu Tam, Geonic decisions and more | Sefaria dates 1250–1450; oldest edition has no place or date | [WP: Kol Bo](https://en.wikipedia.org/wiki/Kol_Bo); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Kol_Bo) |

#### 1.9 The Rosh and the Arba'ah Turim
- **Rosh** (רא״ש), R. Asher b. Yechiel, c. 1250/1259 (probably Cologne) to 1327 Toledo; student of Maharam of Rothenburg and a descendant of the Ra'avan. After Rudolf I's persecution of 1286 and Maharam's imprisonment, he took Maharam's place in Worms. He was then "forced to emigrate", in all likelihood through government blackmail; via Provence he reached Toledo, where he became rabbi on the Rashba's recommendation. — [WP: Asher ben Jehiel](https://en.wikipedia.org/wiki/Asher_ben_Jehiel)
- **Piskei HaRosh** (פסקי הרא"ש): modeled on the Rif. It abstracts the Talmud, skipping intermediate discussion, to reach practical halakha, and brings in both German and Spanish authorities (Sefaria 1275–1325). Cited by tractate chapter:siman, e.g., "Piskei Ha'Rosh, Bava Metzia 3:10". Sefaria also lists his Tosafot HaRosh and his commentaries on Nedarim, Nazir and Tamid. — [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Rosh_on_Berakhot); [WP: Acharonim (Elon citation)](https://en.wikipedia.org/wiki/Acharonim); [Sefaria TOC](https://www.sefaria.org/api/index)
- **Arba'ah Turim** (אַרְבָּעָה טוּרִים), by R. Ya'akov b. Asher (Ba'al HaTurim), Cologne c. 1270 to Toledo c. 1340. Wikipedia gives these dates; Sefaria's author record gives born 1269, died 1343 at Chios (see Gaps).
  - The four sections, with siman counts: **Orach Chayim** (prayer, synagogue, Shabbat, holidays; 697 simanim), **Yoreh De'ah** (ritual laws such as shechitah and kashrut; 403), **Even Ha'ezer** (marriage and divorce; 178), **Choshen Mishpat** (finance, damages, procedure; 426).
  - Method: takes the Rif's code as its starting point and compares the Rambam and the Ashkenazi traditions of the Tosafist literature. Unlike the MT it "is not limited to normative positions, but compares the various opinions on any disputed point". In most disputes it follows the Rosh. It covers only law applicable in exile; Sefaria words this as excluding "laws that are only relevant in Temple times".
  - Citation: "Tur Orach Chayim, siman 22". The Shulchan Arukh kept the Tur's structure "down to the siman". Some Tur editions add the Shulchan Arukh's se'if numbers "to enable point-by-point comparison".
  - Printing: David and Samuel Nahmias printed it in Istanbul in 1493, "one of the first Hebrew books produced in Southeast Europe and the Near East". Sefaria lists an earlier printing in 1475 at "Pieve di Sacco" (i.e., Piove di Sacco) and dates composition 1300–1340.
  - — [WP: Arba'ah Turim](https://en.wikipedia.org/wiki/Arba%27ah_Turim); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Tur); [Sefaria author](https://www.sefaria.org/api/v2/topics/jacob-ben-asher)
- Forward links: commentaries on the Tur include Beit Yosef (Karo), Bayit Chadash (Sirkes), Darkhei Moshe (Isserles) and Perishah/Derishah (Falk). — [WP: Arba'ah Turim](https://en.wikipedia.org/wiki/Arba%27ah_Turim)

#### 1.10 Citation and abbreviation cheat-sheet

| Corpus | Citation convention | Example / Hebrew form | Source |
|---|---|---|---|
| Mishnah | Tractate chapter:mishnah | "Mishnah Berakhot 1:1" / משנה ברכות | [WP: Mishnah](https://en.wikipedia.org/wiki/Mishnah); [Sefaria TOC](https://www.sefaria.org/api/index) |
| Tosefta | Tractate chapter:halakha; **numbering depends on edition** (Vilna vs. Lieberman) | תוספתא ברכות | [WP: Tosefta](https://en.wikipedia.org/wiki/Tosefta); [Sefaria TOC](https://www.sefaria.org/api/index) |
| Bavli | Tractate + daf + amud (a/b). Hebrew uses "." / ":" or ע"א / ע"ב | "Berakhot 2a" | [Sefaria versions](https://www.sefaria.org/api/texts/versions/Berakhot); [heWP: צורת הדף](https://he.wikipedia.org/wiki/צורת_הדף) |
| Yerushalmi | Venice folio + column a–d, and chapter:halakha | "Berakhot 2a–14d" (Venice range) | [WP: Jerusalem Talmud](https://en.wikipedia.org/wiki/Jerusalem_Talmud) |
| Piskei HaRosh | Tractate chapter:siman | "Bava Metzia 3:10" | [WP: Acharonim](https://en.wikipedia.org/wiki/Acharonim) |
| Mishneh Torah | Hilkhot [section] chapter:halakha | משנה תורה, הלכות שבת | [WP: Mishneh Torah](https://en.wikipedia.org/wiki/Mishneh_Torah); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Mishneh_Torah,_Sabbath) |
| Tur | Tur [section] siman | "Tur Orach Chayim, siman 22" | [WP: Arba'ah Turim](https://en.wikipedia.org/wiki/Arba%27ah_Turim) |
| Acronyms attested in fetched sources | רי"ף, רא"ש, ר"ן, ריטב"א, רשב"א, רמב"ן, רמב"ם, ראב"ד, רש"י (Sefaria titles); בה"ג, סמ"ג, סמ"ק (Sefaria Hebrew descriptions); ראבי״ה, ראב״ן, הגהמי״י (Wikipedia); ש"ס = "Six Orders"; תרי״ג | — | [Sefaria TOC](https://www.sefaria.org/api/index); [Sefaria: Halakhot Gedolot](https://www.sefaria.org/api/v2/raw/index/Halakhot_Gedolot); [WP: Eliezer ben Joel HaLevi](https://en.wikipedia.org/wiki/Eliezer_ben_Joel_HaLevi); [WP: Eliezer ben Nathan](https://en.wikipedia.org/wiki/Eliezer_ben_Nathan); [WP: Meir HaKohen](https://en.wikipedia.org/wiki/Meir_HaKohen); [WP: Mishnah](https://en.wikipedia.org/wiki/Mishnah) |

### Inferences
- For retrieval, the Rishonim fall into four families by base text:
  - commentaries on the Talmud page: Rashi, Tosafot, R. Chananel, Ramban, Rashba, Ritva, Ra'ah, Meiri, Ri Migash;
  - codes shaped like the Talmud: Rif, Rosh, Mordechai, with their satellite commentaries (Ran, Nimukei Yosef, Ma'or, Milchemet Hashem, Ra'avad's glosses);
  - topical or mitzvah-based codes: MT, Semag, Semak, Yere'im, Chinukh, Terumah, Ittur, Orchot Chaim, Kol Bo, Tur;
  - commentaries on the MT: Ra'avad, Maggid Mishneh, Migdal Oz, Hagahot Maimoniyot.
  The skill's index should record each work's base text, because citation format follows the base text.
- Several Sefaria titles collide with other works and need disambiguation rules:
  - "Sefer HaYashar" on Sefaria is an ethical work misattributed to Rabbeinu Tam, not his halakhic Sefer HaYashar ([Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sefer_HaYashar)). A separate midrash "Sefer HaYashar (midrash)" also exists.
  - "Orchot Chaim" on Sefaria is the Rosh's ethical will, not Aharon HaKohen's code.
  - "Issur V'Heter L'Rabbeinu Yerucham" is misattributed.
  - "Even HaEzer" is both a Tur/Shulchan Arukh section and the Ra'avan's book.
  - "Tur HaArokh" (הטור הארוך) is Ba'al HaTurim's Torah commentary, not the Arba'ah Turim ([Sefaria TOC](https://www.sefaria.org/api/index)).
  - "Rosh" may mean Piskei HaRosh, Tosafot HaRosh or the Rosh's Mishnah/Talmud commentaries.
- Geonic codes are thinly digitized (Halakhot Pesukot, Seder Rav Amram and Siddur Rav Saadia are absent from Sefaria). An agent will mostly meet Geonic halakha second-hand, through Rishonim who quote it.

### Gaps
- I could not open Encyclopaedia Judaica, Elon's *Jewish Law*, Hecht et al. or Steinsaltz's *Reference Guide*. Wikipedia (which often derives from the Jewish Encyclopedia or EJ), Hebrew Wikipedia, Sefaria editorial metadata, Daat and primary texts were used instead.
- Date conflicts left unresolved:
  - Ra'ah's death: 1290 (Sefaria) vs c. 1303 (Wikipedia).
  - Mordechai's birth: 1240 (Sefaria) vs c. 1250 (Wikipedia). His first printing: Wikipedia says he has been printed with the Talmud "since the Soncino edition of 1482", while Sefaria gives a 1557 Cremona printing. Note that 1482 also predates Sefaria's 1483 date for the first Soncino tractate.
  - MT composition: 1170–1180 (Wikipedia) vs 1176–1178 (Sefaria). These are compatible with the introduction's self-dating to 1177 and Touger's note that the work was revised over years; the real tension is with Sefaria's own description, which says the MT was "written over a period of ten years".
  - Tur: Sefaria has Ya'akov b. Asher dying in 1343 at Chios; Wikipedia has Toledo c. 1340.
  - Abudarham: Sefaria gives born 1320 against composition 1330–1340, which is implausible.
  - Kol Bo first edition: undated per Wikipedia; Sefaria gives Naples 1590.
  - She'iltot: Sefaria puts composition in the Land of Israel, 705–745.
- Halakhot Pesukot vs Halakhot Gedolot priority conflicts between sources. The confusion goes back to Abraham ibn Daud, who dated Kayyara's work to 741 and said Yehudai compiled Halakhot Pesukot from it; the Halachot Gedolot article calls this unreliable, since Kayyara lived in the following century. The Halachot Pesukot article says it follows Halakhot Gedolot, which "antedates it by about 20 years". The Halachot Gedolot article says Kayyara used Halakhot Pesukot as a source. ([WP: Halachot Pesukot](https://en.wikipedia.org/wiki/Halachot_Pesukot); [WP: Halachot Gedolot](https://en.wikipedia.org/wiki/Halachot_Gedolot)).
- Mekhilta de-Rashbi's school: Sefaria's English and Hebrew short descriptions say R. Akiva's school, while its long English description says R. Yishmael's.
- Yerushalmi:
  - Halakha numbering: the Wikipedia passage on per-chapter halakha division was cut off in my fetch, so the chapter:halakha convention above rests on general practice.
  - The fetched sources show the Venice a–d page letters (e.g., 2a–14d) without explaining them. That they mark four columns per folio is my understanding, not a sourced claim.
- Sefer Yere'im's first printing: Sefaria gives 1889 (Vilna), which looks like the date of the edition Sefaria uses (its text is "Sefer Yereim HaShalem, Vilna, 1892–1901"). I did not verify an earlier first printing.
- Minor tractates: the Wikipedia list I fetched names six external tractates although its text says seven. Semachot as the seventh comes from Sefaria's classification.
- Citation conventions for the halakhic midrashim (parasha/pisqa, edition-dependent), the Mordechai (siman/remez), the Semag (aseh/lo ta'aseh numbers) and the She'iltot (sheilta numbers) were not verified.
- Not researched: the halakhic status of Prophets/Writings (*divrei kabbalah*) as a legal source.

## Q2. Which works carry binding or near-binding authority in practical halakha today, and why (acceptance of the Bavli, "hilkheta kevatra'ei", the three pillars)?

### Takeaway
The Bavli binds the whole Jewish people because it was universally accepted (Rambam). It overrides the Yerushalmi because it is later and its sages knew the Yerushalmi (Rif). Later Amoraim from Abaye and Rava on prevail by the Geonic rule *hilkheta kevatra'ei*. Post-Talmudic Geonic and Rishonic rulings bind only by acceptance. For codification, R. Yosef Karo made the Rif, Rambam and Rosh the "three pillars", ruling by majority of two, with Ramban, Rashba, Ran, Mordechai and Semag as tie-breakers. Community reception is not uniform: Sephardim/Mizrahim accepted Karo; Yemenite Baladi follow the Rambam; Ashkenazim follow the Rosh and Tosafot tradition through the Rema.

### Cited Findings

#### 2.1 Tanakh, Mishnah, baraitot
- The Talmud is second in authority only to Tanakh. — [WP: Talmud](https://en.wikipedia.org/wiki/Babylonian_Talmud)
- The Mishnah "is viewed as authoritative and binding revelation by most Orthodox Jews". — [WP: Mishnah](https://en.wikipedia.org/wiki/Mishnah)
- Baraitot carry "somewhat less" authority than the Mishnah, though they are the main proof-texts the Talmud uses to analyze it. — [WP: Baraita](https://en.wikipedia.org/wiki/Baraita)
- Sherira Gaon (987): where Rebbi recorded only R. Meir's view anonymously in the Mishnah and R. Hiyya's Tosefta records a dispute, "we follow the Mishnah". — [WP: Tosefta](https://en.wikipedia.org/wiki/Tosefta)

#### 2.2 Why the Bavli binds, and why it beats the Yerushalmi
- **Rambam, Introduction to the Mishneh Torah:**
  - Ravina, Rav Ashi and their colleagues "represent the final era of the great Sages of Israel who transmitted the Oral Law". Their decrees "spread out among the entire Jewish people", and because they were universally accepted, observing them became mandatory (Touger's note) (seg. 29).
  - Courts established after the Talmud were "considered to be individuals" whose practices were not accepted throughout the Jewish people. If a Gaon's interpretation is contradicted by a later court, "whichever [position] appears to be correct — whether the first or the last — is accepted" (segs. 32–33).
  - "However, all the matters mentioned by the Babylonian Talmud are incumbent on the entire Jewish people to follow", and every city and country must be compelled to accept them (seg. 34).
  - — [Sefaria: MT, Transmission of the Oral Law (Touger)](https://www.sefaria.org/api/v3/texts/Mishneh_Torah,_Transmission_of_the_Oral_Law?version=english)
- Touger's note on seg. 34 links "the Babylonian Talmud" to the principle that "whenever there is a difference between the decisions of the Babylonian and the Jerusalem Talmuds, those of the Babylonian Talmud are followed". — [same source](https://www.sefaria.org/api/v3/texts/Mishneh_Torah,_Transmission_of_the_Oral_Law?version=english)
- **The Rif (Eruvin)** states the rule explicitly: "דכיון דסוגיין דגמרא דילן להתירא לא איכפת לן במאי דאסרי בגמרא דבני מערבא דעל גמרא דילן סמכינן דבתרא הוא ואינהו הוי בקיאי בגמ' דבני מערבא טפי מינן". In English: since our Gemara's discussion permits, we are not concerned with what the Western [Jerusalem] Gemara forbids; we rely on our Gemara because it is later, and they were more expert in the Western Gemara than we are. The context is a ruling on making noise on Shabbat, against those who relied on Yerushalmi Beitzah 5:2. Sefaria ref: Rif Eruvin 35b:8 (Vilna Rif pagination). — [Sefaria: Rif Eruvin 35b:8](https://www.sefaria.org/Rif_Eruvin.35b.8) (text retrieved via [API](https://www.sefaria.org/api/v3/texts/Rif_Eruvin))
- Hebrew Wikipedia: in Bavli–Yerushalmi disputes "הלכה כדעת הבבלי" (the law follows the Bavli), because the Bavli was edited later, which is the same logic as *hilkheta kevatra'ei*. — [heWP: הלכתא כבתראי](https://he.wikipedia.org/wiki/הלכתא_כבתראי)

#### 2.3 Hilkheta kevatra'ei and the inter-era hierarchy
- Definition: הלכתא כבתראי means "the law follows the later ones". When two Amoraim disagree and no ruling is recorded, the later one prevails.
  - Origin: it does not appear in the Talmud; it comes from the Geonim and appears in Geonic and Rishonic literature.
  - Scope: disputes from Abaye and Rava (4th generation) onward. Before them the opposite rule applies, "אין הלכה כתלמיד במקום הרב" (the law does not follow the student where the teacher is present).
  - Rationale: later authorities knew their predecessors' reasoning as well as their own.
  - — [heWP: הלכתא כבתראי](https://he.wikipedia.org/wiki/הלכתא_כבתראי)
- Post-Talmudic use is contested.
  - Some apply it to later poskim (common among 15th-century Ashkenazim). Others limit it to Talmudic sages. A middle view applies it only when the gap between the authorities resembles the gap between late and early Amoraim.
  - Limits: it does not apply if the later scholar was unaware of the earlier ruling. The Maharik and Radbaz extended this limitation.
  - **The Rema's critique of the Beit Yosef**, for following the Rif and Rambam against later authorities, rested centrally on this rule.
  - — [heWP: הלכתא כבתראי](https://he.wikipedia.org/wiki/הלכתא_כבתראי)
- Elon: the rule "dates from the Geonic period", and "from that time onward, the halakhic opinions of post-talmudic scholars would prevail over the contrary opinions of a previous generation" (citing Piskei HaRosh, Bava Metzia 3:10, 4:21; Shabbat 23:1). — [WP: Acharonim](https://en.wikipedia.org/wiki/Acharonim)

#### 2.4 The three pillars (Rif, Rambam, Rosh) and Karo's rules of decision
- **Karo's own words (Beit Yosef, Introduction):** "ולכן הסכמתי בדעתי כי להיות שלשת עמודי ההוראה אשר הבית בית ישראל נשען עליהם בהוראותיהם הלא המה הרי"ף והרמב"ם והרא"ש ז"ל אמרתי אל לבי שבמקום ששנים מהם מסכימים לדעת אחת נפסוק הלכה כמותם אם לא במקצת מקומות שכל חכמי ישראל או רובם חולקין על הדעת ההוא ולכן פשט המנהג בהיפך". In English: since the Rif, Rambam and Rosh are the three pillars of instruction on which the house of Israel leans, wherever two agree we rule with them, except in a few places where all or most Israelite sages disagree and custom spread the other way.
  - If one pillar is silent and the other two disagree, decide by majority of "הרמב"ן והרשב"א והר"ן והמרדכי וסמ"ג" (Ramban, Rashba, Ran, Mordechai, Semag).
  - If all three are silent, rule "כדברי החכמים המפורסמים שכתבו" (like the famous sages who wrote [on it]; my translation).
  - Where some lands customarily forbid, they keep their custom (Pesachim 51a).
  - — [Beit Yosef, Introduction (transcription PDF)](https://images.shulcloud.com/29/uploads/Approaches-to-Psak-Halacha/Beis_Yosef.pdf); [heWP: בית יוסף](https://he.wikipedia.org/wiki/בית_יוסף)
- Why the Tur and not the Rambam as the base text: Karo first thought of attaching his work to the Rambam, "הפוסק היותר מפורסם בעולם" (the most famous posek in the world). He chose the Tur because the Rambam "אינו מביא אלא סברא אחת" (brings only one view), whereas the Tur "כולל רוב דעות הפוסקים" (includes most of the poskim's views). Translations are mine. — [Beit Yosef, Introduction](https://images.shulcloud.com/29/uploads/Approaches-to-Psak-Halacha/Beis_Yosef.pdf)
- Karo justified the three pillars by their actual acceptance: communities were already ruling by them, and Hebrew Wikipedia notes the method "איננה חידושו של ר' יוסף קארו" (was not Karo's innovation) but was already known in his region. — [heWP: בית יוסף](https://he.wikipedia.org/wiki/בית_יוסף)
- R. Avraham Sherman (Daat) gathers earlier evidence of this acceptance and explains Karo's majority rule as resting on the three's practical acceptance (not just their greatness):
  - **Rashba** (responsum quoted by Sherman): "במקום שנהגו לעשות כל מעשיהם על פי הלכות רב אלפסי … ובמקומות שנהגו לעשות כל מעשיהם על פי חבור הרמב"ם" (places that conduct all their affairs according to the Halakhot of Alfasi, and places that do so according to the Rambam's code).
  - **Radbaz** (Responsa II:626) wrote (my translation) that "all these regions accepted upon themselves the Rif, the Rambam and the Rosh" (כל הגלילות האלו קבלו עליהם את הרי"ף ואת הרמב"ם ואת הרא"ש), so that their decisions are decisive whether lenient or strict.
  - Sherman's reading: the Rashba and Radbaz treat the three as binding only in communities that accepted them as their teacher. The Beit Yosef instead used their method as decisive "על כל בית ישראל אף באותם מקומות שלא קבלו" them (for all Israel, even in places that had not accepted them). Sherman also notes that the Rema read Karo's rule as deference to the three's greatness, and rejects that reading.
  - — [R. Avraham Sherman, "יסודות כללי ההוראה והפסיקה", Niv HaMidrashia 18–19 (1985–86), on Daat](https://www.daat.ac.il/daat/kitveyet/niv/yesodot1-2.htm)
- The Rif article: "Joseph Caro later regarded Alfasi, Maimonides and Asher ben Jehiel as the three pillars of learning … and used their works as the foundation for his own Shulḥān Arukh." — [WP: Isaac Alfasi](https://en.wikipedia.org/wiki/Isaac_Alfasi)
- Ashkenazi objection: majority-of-three usually aligns the Rif and Rambam against the Rosh, whose Tosafot-based positions Ashkenazi communities generally follow. Hebrew Wikipedia flags this sentence "[source needed]". The Rema was the leading Ashkenazi opponent of the method. — [heWP: בית יוסף](https://he.wikipedia.org/wiki/בית_יוסף)
- Sephardi acceptance of Maran: the Chida (Shem HaGedolim, "Beit Yosef") reports a tradition, received via R. Chaim Abulafia, that "close to 200 rabbis in his generation" (קרוב למאתים רבנים בדורו) agreed to Karo's rule of following "the three pillars of the house of Israel, the Rif, the Rambam and the Rosh". — [heWP: קבלת הוראות מרן](https://he.wikipedia.org/wiki/קבלת_הוראות_מרן)

#### 2.5 Reception of individual works by community
- Mishneh Torah:
  - "It became a rule of the Oriental Jews to follow" the Rambam, while European Jews, especially Ashkenazim, generally preferred the Rosh.
  - It was the leading authority among Yemenite Baladi Jews by local custom. The Dor Daim movement (Yiḥyah Qafiḥ) and Yosef Qafiḥ are "Rambamists".
  - "According to several authorities, a decision may not be rendered in opposition to a view of Maimonides."
  - — [WP: Mishneh Torah](https://en.wikipedia.org/wiki/Mishneh_Torah)
- The Mordechai "acquired wide authority, and was one of the sources of the Shulchan Aruch"; Ashkenazi and Italian authorities were "great admirers". — [WP: Mordecai ben Hillel](https://en.wikipedia.org/wiki/Mordecai_ben_Hillel)
- Hagahot Maimoniyot, a running commentary on the MT printed in many editions, is "one of the most important sources for the halachic rulings of medieval Ashkenazi rabbis". — [WP: Meir HaKohen](https://en.wikipedia.org/wiki/Meir_HaKohen); [WP: Mishneh Torah](https://en.wikipedia.org/wiki/Mishneh_Torah)
- The Tur: its structure, down to the siman, became the Shulchan Arukh's, and it "continues to play an important role in Halakha". — [WP: Arba'ah Turim](https://en.wikipedia.org/wiki/Arba%27ah_Turim)
- Karo uses the Maggid Mishneh and the Ran as the standard explanations of obscure passages in the Rambam. — [Beit Yosef, Introduction](https://images.shulcloud.com/29/uploads/Approaches-to-Psak-Halacha/Beis_Yosef.pdf)
- The 613-lists (Sefer HaMitzvot, Semag, Chinukh) "do not constitute a formal code of present-day halakha". — [WP: 613 commandments](https://en.wikipedia.org/wiki/613_commandments)

### Inferences
- A defensible authority ranking for the skill, highest first:
  - (1) Torah/Tanakh.
  - (2) Mishnah and Bavli. Binding; the Bavli prevails over the Yerushalmi, Tosefta and halakhic midrash wherever it decides.
  - (3) Yerushalmi, Tosefta, baraitot and halakhic midrashim. Persuasive and supplementary, especially where the Bavli is silent.
  - (4) Geonim. Highly respected but not absolutely binding (Rambam's intro).
  - (5) Rishonim. Within this tier the Rif, Rambam and Rosh weigh most, then Ramban, Rashba, Ran, Mordechai and Semag, then the rest.
  - (6) The Tur, as the bridge to the codes.
  Practical halakha today is actually decided through the Shulchan Arukh, Rema and later Acharonim (other researchers' scope). The skill should present Rishonim as sources behind current practice, not as the final ruling.
- Weighting should depend on community:
  - Sephardi/Mizrahi users: Rambam plus Karo's majority method (Maran).
  - Yemenite Baladi users: Rambam.
  - Ashkenazi users (Lithuanian, Chassidic, German, Modern Orthodox, Religious Zionist): the Rosh/Tosafot/Mordechai line as filtered by the Rema, with *hilkheta kevatra'ei* allowing later authorities to prevail.
- When sources disagree across eras, the agent should state which hierarchy rule it is applying (Bavli over Yerushalmi, *hilkheta kevatra'ei*, majority of the three pillars, or custom) rather than ranking silently.

### Gaps
- Rambam's own statement on following the Yerushalmi where the Bavli is silent, and the Geonic sources of *hilkheta kevatra'ei* (e.g., Seder Tannaim va-Amoraim), were not fetched.
- The exact text of the Rema's Darkhei Moshe introduction (his critique of the Beit Yosef) was not fetched; it is summarized only via Hebrew Wikipedia.
- Wikipedia's claim that "several authorities" forbid ruling against the Rambam is not attributed to named authorities in the fetched text.

## Q3. How are the standard printed editions laid out (Vilna Shas page with Rashi, Tosafot, Rif and Rosh; the standard Mishneh Torah edition with its commentaries such as Ra'avad, Maggid Mishneh, Kesef Mishneh), and which commentaries accompany each work?

### Takeaway
The Romm Vilna Shas (late 19th century) fixed the page. Mishnah and Gemara sit in the center, Rashi on the inner margin, Tosafot on the outer margin, and a ring of reference tools around them (Ein Mishpat, Torah Or, Masoret HaShas, Hagahot HaBach, Gilyon HaShas, Hagahot HaGra), plus Rabbeinu Chananel in many tractates. The Rif, with the Ran, Nimukei Yosef or Talmidei Rabbeinu Yonah around it, is printed at the back of each tractate, and Sefaria's "Vilna Edition" sources show the Rosh and Mordechai belong to the same set. Standard Mishneh Torah editions print the Ra'avad's glosses beside the text, with Maggid Mishneh, Migdal Oz, Kesef Mishneh, Lechem Mishneh, Mishneh LaMelekh, Radbaz and Hagahot Maimoniyot (at the foot of the page).

### Cited Findings

#### 3.1 The Vilna (Romm) Talmud page (צורת הדף)
- **Center**: Mishnah and Gemara; each tractate opens with a framed incipit word. — [heWP: צורת הדף](https://he.wikipedia.org/wiki/צורת_הדף)
- **Inner margin, Rashi; outer margin, Tosafot**, opposite each other. Folio Berakhot 2a illustrates this. — [WP: Tosafot](https://en.wikipedia.org/wiki/Tosafot)
- **Reference apparatus**:
  - *Ein Mishpat* (עין משפט, R. Yehoshua Boaz): references to the Mishneh Torah, Arba'ah Turim and Shulchan Arukh.
  - *Torah Or* (תורה אור, also R. Yehoshua Boaz): locations of biblical verses.
  - *Masoret HaShas* (מסורת הש"ס): parallels in other tractates. Originally called "Masoret HaTalmud", renamed because of Christian censorship. Expanded by R. Yosef Shmuel of Krakow (5474–5477, c. 1714–1717) and R. Yeshayah Pick Berlin (5560–5564, c. 1800–1804). Their additions are printed in square brackets and in the Vilna Shas are usually signalled by an asterisk.
  - *Hagahot HaBach* (R. Yoel Sirkes): corrections of errors in Rashi and Tosafot.
  - *Gilyon HaShas* (R. Akiva Eiger): cross-references and brief questions.
  - *Hagahot HaGra* (Vilna Gaon): emendations.
  - — [heWP: צורת הדף](https://he.wikipedia.org/wiki/צורת_הדף)
- **Extra commentaries on the page**: Rabbeinu Chananel in the margin of most tractates (per Hebrew Wikipedia; Sefaria says many tractates, mainly Moed and Nezikin); Rabbeinu Gershom on Bava Batra; Rav Nissim Gaon on Berakhot; Shitah Mekubetzet in Kodashim; Tosafot Yeshanim on Yevamot; Tosafot ר"ש משאנץ (R. Shimshon of Sens) on Sotah. — [heWP: צורת הדף](https://he.wikipedia.org/wiki/צורת_הדף); [Sefaria index: Rabbeinu Chananel](https://www.sefaria.org/api/v2/raw/index/Rabbeinu_Chananel_on_Pesachim)
- On Nedarim, the Ran's commentary on the page is the main commentary, because the attribution of the "Rashi" there is doubtful. — [Sefaria index: Ran on Nedarim](https://www.sefaria.org/api/v2/raw/index/Ran_on_Nedarim)
- **Back of each tractate**: the Rif, surrounded by the Ran, the Nimukei Yosef or Talmidei Rabbeinu Yonah, plus "dozens" of other Rif commentaries. — [heWP: צורת הדף](https://he.wikipedia.org/wiki/צורת_הדף)
- Commentaries on the Rif include the Ba'al HaMa'or (HaMa'or HaKatan/HaGadol), Ramban's Milchemet Hashem, the Ra'avad's glosses on the Rif and the Nimukei Yosef; Sefaria's TOC groups all of these under the Rif. — [Sefaria TOC](https://www.sefaria.org/api/index)
- The Mordechai "has also been printed as an appendix to the Talmud". — [WP: Mordecai ben Hillel](https://en.wikipedia.org/wiki/Mordecai_ben_Hillel)
- Sefaria's Hebrew texts of the Rosh, Mordechai, Rif, Ran, Nimukei Yosef, HaMa'or and the Ra'avad's Rif glosses are all titled "Vilna Edition". — [Sefaria versions: Rosh](https://www.sefaria.org/api/texts/versions/Rosh_on_Berakhot); [Mordechai](https://www.sefaria.org/api/texts/versions/Mordechai_on_Bava_Batra); [Rif](https://www.sefaria.org/api/texts/versions/Rif_Berakhot)
- **Pagination and print history**:
  - Pages are numbered with Hebrew letters, starting from ב (daf א apparently served as the title page).
  - Amudim are marked "." / ":", ע"א / ע"ב, or א' / ב'.
  - The first complete Talmud was printed in Venice, 1520–1523, and the page form was set in the Soncino and Venice printings.
  - The Vilna edition (late 19th century, "the Widow and Brothers Romm") became the uniform standard.
  - — [heWP: צורת הדף](https://he.wikipedia.org/wiki/צורת_הדף)
- The 2,711-folio count used by Daf Yomi was 2,702 for the first seven cycles; it changed in 1975 when the Shekalim edition was switched. — [WP: Daf Yomi](https://en.wikipedia.org/wiki/Daf_Yomi)

#### 3.2 The standard Mishneh Torah edition and its commentaries
- The Ra'avad's glosses are "printed parallel to virtually all editions". Other notable commentaries:
  - Maggid Mishneh (Vidal de Toulouse)
  - Migdal Oz (Shem Tov ibn Gaon)
  - Kesef Mishneh (Yosef Karo)
  - Mishneh LaMelekh (Judah Rosanes)
  - Lechem Mishneh (Abraham de Boton)
  - Radbaz (David ibn Zimra)
  - Haggahot Maimuniyyot (Meir HaKohen)
  - — [WP: Mishneh Torah](https://en.wikipedia.org/wiki/Mishneh_Torah)
- Hagahot Maimoniyot "commonly appears at the bottom of the page in many printed editions", with Teshuvot Maimoniyot at the end of each book. — [WP: Meir HaKohen](https://en.wikipedia.org/wiki/Meir_HaKohen)
- Sefaria has, as separate commentary layers keyed to MT sections: Hasagot HaRa'avad, Maggid Mishneh, Migdal Oz, Kessef Mishneh (כסף משנה), Lechem Mishneh (לחם משנה) and later Acharonim (e.g., Minchat Chinukh annotations). — [Sefaria TOC](https://www.sefaria.org/api/index); [Sefaria index: Migdal Oz](https://www.sefaria.org/api/v2/raw/index/Migdal_Oz_on_Mishneh_Torah,_Sabbath)
- Modern critical editions:
  - Shabsai Frankel's edition: classical commentaries, but its text relies mostly on printed editions.
  - Yosef Qafih's edition: mainly Yemenite manuscripts.
  - Yad Peshutah (N. Rabinovitch).
  - Yitzchak Shilat's "Exact Mishneh Torah" (no commentary).
  - A one-volume Or Vishua edition.
  - — [WP: Mishneh Torah](https://en.wikipedia.org/wiki/Mishneh_Torah)
- Hebrew Wikisource links two manuscripts it calls "accurate": Oxford 577, "the corrected book" (introduction, Madda, Ahavah), and a Lyon manuscript. — [he.wikisource: משנה תורה](https://he.wikisource.org/wiki/משנה_תורה)

#### 3.3 Other standard pairings
- Tur: printed with the Beit Yosef, Bach, Darkhei Moshe and Perishah/Derishah. Some editions print it together with the Shulchan Arukh and add se'if numbers for comparison. — [WP: Arba'ah Turim](https://en.wikipedia.org/wiki/Arba%27ah_Turim)
- Mishnah: Sefaria files the Rambam's Commentary and Bartenura under "Rishonim on Mishnah". — [Sefaria TOC](https://www.sefaria.org/api/index)
- Torat HaBayit: printed with the Ra'ah's Bedek HaBayit and the Rashba's Mishmeret HaBayit. — [Sefaria TOC](https://www.sefaria.org/api/index); [Sefaria index: Torat HaBayit](https://www.sefaria.org/api/v2/raw/index/Torat_HaBayit_HaAroch)
- Sefer HaMitzvot: printed with Ramban's glosses and later commentaries (Megillat Esther, Marganita Tava). — [Sefaria TOC](https://www.sefaria.org/api/index)

### Inferences
- An agent resolving a Talmud citation should treat the Vilna daf/amud as the canonical key, and Rashi and Tosafot as keyed to the same daf.
- Rif, Rosh and Mordechai have their own internal pagination or simanim even though they are bound into Vilna volumes. Mapping between them and the Talmud daf needs Sefaria's link graph or the Ein Mishpat apparatus.
- For the MT, linking each halakha to the Ra'avad, Maggid Mishneh, Kesef Mishneh and Hagahot Maimoniyot gives a ready four-way view: dissent (Ra'avad), source-tracing and explanation (Maggid Mishneh), Karo's view (Kesef Mishneh) and medieval Ashkenazi rulings (Hagahot Maimoniyot).

### Gaps
- The Hebrew Wikipedia layout article (as summarized) does not explicitly list the Rosh or Maharsha/Maharshal/Maharam at the back of Vilna volumes. Their presence is inferred from Sefaria's "Vilna Edition" source labels and general knowledge, not verified page-by-page.
- "Ein Mishpat Ner Mitzvah" is the commonly printed name. The fetched source says only "Ein Mishpat", and the Semag references in that apparatus were not verified.
- Hagahot Maimoniyot is not on Sefaria (no title found), so its digital availability is unverified.

## Q4. Which of these works are freely available as structured digital text, and which English translations exist under which licenses?

### Takeaway
Nearly every core Hebrew/Aramaic text in scope is on Sefaria as structured, addressable text, mostly from public-domain Vilna or other old editions. English is rich for the base texts and thin for Rishonim:

| Coverage | Works |
|---|---|
| Rich English | Tanakh (JPS 1917 public domain, plus several CC-BY-NC); Mishnah (Kulp CC-BY; Koren/William Davidson CC-BY-NC); Bavli (Koren–Steinsaltz William Davidson CC-BY-NC); Yerushalmi (Guggenheimer CC-BY); Mishneh Torah (Touger, CC-BY-NC on Sefaria though "all rights reserved" on Chabad.org; Nataf CC-BY for some books; old translations public domain); Sefer HaChinukh (Nataf CC0) |
| Little or none (crowd "Community Translation" at most) | Rif, Rosh, Mordechai, Tur, Ritva, Rashba, Ramban's Talmud novellae, Ra'avad and most other Rishonim |

### Cited Findings

#### 4.1 Sefaria availability and license by work (Sefaria's own version labels)

| Work | Hebrew/Aramaic text(s) on Sefaria (license label) | English on Sefaria (license label) | Source |
|---|---|---|---|
| Tanakh (Genesis sample) | Miqra according to the Masorah (CC-BY-SA); Tanach with Ta'amei Hamikra (Public Domain) | JPS 1917 (PD); JPS "Tanakh: The Holy Scriptures" (CC-BY-NC); Contemporary Torah 2006 (CC-BY-NC); JPS Gender-Sensitive (CC-BY-NC); Koren Jerusalem Bible (CC-BY-NC); Metsudah Chumash (CC-BY); Silverstein (CC-BY); Everett Fox (Copyright: Schocken); Kehot Chumash (Copyright) | [Sefaria versions: Genesis](https://www.sefaria.org/api/texts/versions/Genesis) |
| Mishnah | Romm Vilna 1913 (PD); Torat Emet (CC-BY-NC); Kehati 2016 (Copyright) | **William Davidson Edition – English (CC-BY-NC)**; **Mishnah Yomit by Dr. Joshua Kulp (CC-BY)**; Open Mishnah (CC-BY-SA); Eighteen Treatises (PD); Silverstein with Bartenura (CC-BY); Community Translation (CC0) | [Sefaria versions: Mishnah Berakhot](https://www.sefaria.org/api/texts/versions/Mishnah_Berakhot) |
| Tosefta | Mechon Mamre text (PD); Lieberman, JTS 2001 3rd ed. (CC-BY) | Tosefta Online (license unknown); Mike Feuer (CC-BY); Community (CC0) | [Sefaria versions: Tosefta Berakhot](https://www.sefaria.org/api/texts/versions/Tosefta_Berakhot); [Lieberman](https://www.sefaria.org/api/texts/versions/Tosefta_Berakhot_%28Lieberman%29) |
| Mekhilta de-R. Yishmael | Beeri ed., Koren 2019 (CC-BY-NC) | Silverstein (CC-BY) | [Sefaria versions](https://www.sefaria.org/api/texts/versions/Mekhilta_DeRabbi_Yishmael) |
| Mekhilta de-Rashbi | Hoffmann 1905 (PD) | Feuer (CC-BY) | [Sefaria versions](https://www.sefaria.org/api/texts/versions/Mekhilta_DeRabbi_Shimon_Ben_Yochai) |
| Sifra | Venice 1545 via Wikisource (unknown) | Silverstein (CC-BY) | [Sefaria versions](https://www.sefaria.org/api/texts/versions/Sifra) |
| Sifrei Bamidbar | Wikisource (CC-BY-SA) | Silverstein (CC-BY); Feuer (CC-BY) | [Sefaria versions](https://www.sefaria.org/api/texts/versions/Sifrei_Bamidbar) |
| Sifrei Devarim | Finkelstein, JTS 1969 (CC-BY); Wikisource (PD); Sefaria vocalized (CC0) | Marty Jaffee 2015 (CC-BY-NC); Silverstein (CC-BY) | [Sefaria versions](https://www.sefaria.org/api/texts/versions/Sifrei_Devarim) |
| Sifrei Zuta; Midrash Tannaim | Leipzig 1917 (PD); Berlin 1908 (PD) | none / Community (CC0) | [Sefaria: Sifrei Zuta](https://www.sefaria.org/api/texts/versions/Sifrei_Zuta); [Midrash Tannaim](https://www.sefaria.org/api/texts/versions/Midrash_Tannaim_on_Deuteronomy) |
| Bavli | William Davidson Aramaic and vocalized Aramaic (CC-BY-NC; vocalization by Dicta); Wikisource Talmud Bavli (CC-BY-SA) | **William Davidson Edition – English, from the Koren Noé Talmud with Steinsaltz commentary (CC-BY-NC)**; A. Cohen, *Berakot* (1921, PD) | [Sefaria versions: Berakhot](https://www.sefaria.org/api/texts/versions/Berakhot) |
| Yerushalmi | Guggenheimer, De Gruyter 1999–2015 (CC-BY); Mechon-Mamre (unknown); Venice ed. (unknown) | **Guggenheimer translation and commentary (CC-BY)** | [Sefaria versions](https://www.sefaria.org/api/texts/versions/Jerusalem_Talmud_Berakhot) |
| Minor tractates | Vilna 1883 (PD); ADRN Schechter 1887 (PD) | Soncino, trans. A. Cohen 1965 (CC-BY); ADRN, trans. David Kasher 2019 (CC-BY) | [Sefaria versions: Soferim](https://www.sefaria.org/api/texts/versions/Tractate_Soferim); [ADRN](https://www.sefaria.org/api/texts/versions/Avot_DeRabbi_Natan) |
| She'iltot; Halakhot Gedolot; Iggeret Rav Sherira | Vilna 1861 (PD); Warsaw 1874 (PD); Oxford 1888 (PD) | Community only (CC0) | [She'iltot](https://www.sefaria.org/api/texts/versions/Sheiltot_d%27Rav_Achai_Gaon); [BeHaG](https://www.sefaria.org/api/texts/versions/Halakhot_Gedolot); [Sherira](https://www.sefaria.org/api/texts/versions/Epistle_of_Rav_Sherira_Gaon) |
| Rif, Rashi, Tosafot, Rosh, Mordechai, Ran, Nimukei Yosef, HaMa'or, Ra'avad on Rif, R. Chananel, Rav Nissim Gaon, Rambam on Mishnah | "Vilna Edition" (PD) | Tosafot: **Jan Buckler (CC-BY)**; the rest Community only (CC0) | [Sefaria versions: Tosafot](https://www.sefaria.org/api/texts/versions/Tosafot_on_Berakhot); [Rif](https://www.sefaria.org/api/texts/versions/Rif_Berakhot); [Rosh](https://www.sefaria.org/api/texts/versions/Rosh_on_Berakhot) |
| Ritva; Ramban (Chiddushim); Rashba; Ra'ah; Ri Migash; Meiri | Warsaw 1863 (PD); Jerusalem 1928–29 (PD); Gerlitz/Oraita (labelled PD); Jerusalem 1956 (labelled PD); Warsaw 1884 (PD); Wikisource (unknown) | Community only, or none | [Ritva](https://www.sefaria.org/api/texts/versions/Ritva_on_Berakhot); [Ramban](https://www.sefaria.org/api/texts/versions/Chiddushei_Ramban_on_Shabbat); [Rashba](https://www.sefaria.org/api/texts/versions/Rashba_on_Berakhot); [Ra'ah](https://www.sefaria.org/api/texts/versions/Chiddushei_HaRa%27ah_on_Ketubot); [Ri Migash](https://www.sefaria.org/api/texts/versions/Ri_Migash_on_Bava_Batra); [Meiri](https://www.sefaria.org/api/texts/versions/Meiri_on_Berakhot) |
| Mishneh Torah | Torat Emet (CC-BY-NC); Wikisource (CC-BY-SA); Mechon Mamre (PD) | **Touger/Moznaim 1986–2007 (CC-BY-NC)**; **Nataf "Sefaria Edition" 2019 (CC-BY)** for some books; Glazer 1927 (PD); Hyamson 1937–49 (PD); Soloweyczik 1863 (PD); Birnbaum 1967 (unknown) | [Sefaria versions: MT Sabbath](https://www.sefaria.org/api/texts/versions/Mishneh_Torah,_Sabbath); [MT Foundations](https://www.sefaria.org/api/texts/versions/Mishneh_Torah,_Foundations_of_the_Torah); [MT Introduction](https://www.sefaria.org/api/texts/versions/Mishneh_Torah,_Transmission_of_the_Oral_Law) |
| MT commentaries | Ra'avad; Maggid Mishneh (ToratEmet, PD); Migdal Oz (Friedberg edition, PD label) | Maggid Mishneh: Community (CC0) | [Ra'avad](https://www.sefaria.org/api/texts/versions/Hasagot_HaRa%27avad_on_Mishneh_Torah,_Sabbath); [Maggid Mishneh](https://www.sefaria.org/api/texts/versions/Maggid_Mishneh_on_Mishneh_Torah,_Sabbath); [Migdal Oz](https://www.sefaria.org/api/texts/versions/Migdal_Oz_on_Mishneh_Torah,_Sabbath) |
| Sefer HaMitzvot; Sefer HaChinukh | Warsaw 1883 (PD); Chinukh: Sefaria vocalized (CC0) | Sefer HaMitzvot: Nataf 2021 (license "unknown"); **Chinukh: Nataf 2018 (CC0)** | [Sefer HaMitzvot](https://www.sefaria.org/api/texts/versions/Sefer_HaMitzvot); [Chinukh](https://www.sefaria.org/api/texts/versions/Sefer_HaChinukh) |
| Semag; Semak; Yere'im; Terumah; Or Zarua; Machzor Vitry; Shibbolei HaLeket | Munkatch 1901; Kopys 1820; Vilna 1892–1901; Warsaw 1897; Zhitomir 1862; Berlin 1893–97; Buber, Vilna 1886 (all PD) | Community only (CC0), or none | [Semag](https://www.sefaria.org/api/texts/versions/Sefer_Mitzvot_Gadol); [Semak](https://www.sefaria.org/api/texts/versions/Sefer_Mitzvot_Katan); [Yere'im](https://www.sefaria.org/api/texts/versions/Sefer_Yereim); [Terumah](https://www.sefaria.org/api/texts/versions/Sefer_HaTerumah); [Or Zarua](https://www.sefaria.org/api/texts/versions/Ohr_Zarua) |
| Torat HaBayit; Abudarham; Kol Bo | Gerlitz/Oraita (CC0); Lisbon 1489 plus Turin and British Library manuscripts (PD); Venice 1547 (PD) | Abudarham: Mark Greenspan 2023 (unknown); others Community | [Torat HaBayit](https://www.sefaria.org/api/texts/versions/Torat_HaBayit_HaAroch); [Abudarham](https://www.sefaria.org/api/texts/versions/Abudarham); [Kol Bo](https://www.sefaria.org/api/texts/versions/Kol_Bo) |
| Tur | Vilna 1923, all four sections (PD); OnYourWay (PD); Warsaw 1861 (PD) | Community (CC0); YU Torah miTzion excerpts (unknown) | [Sefaria versions: Tur](https://www.sefaria.org/api/texts/versions/Tur) |

- **Not found on Sefaria** in a title search of its full TOC: Halakhot Pesukot, Seder Rav Amram, Siddur Rav Saadia, Ra'avyah, Ra'avan's Even HaEzer, Sefer HaIttur, Sefer HaManhig, Aharon HaKohen's Orchot Chaim, Rabbeinu Tam's halakhic Sefer HaYashar, Rabbeinu Yerucham's Meisharim / Toldot Adam ve-Chava, and Hagahot Maimoniyot. — [Sefaria TOC](https://www.sefaria.org/api/index)
- The Bar-Ilan Responsa Project's online list includes "הלכות פסוקות". — [Bar-Ilan Responsa homepage](https://www.responsa.co.il/home.en-US.aspx)
- Sefaria's model: an open-source, free-content library launched in 2011. The William Davidson Talmud was released in 2017. Texts are "provided under a free license in the original and in translation if available", but the version-level labels above show that some are CC-BY-NC, copyrighted or unknown. — [WP: Sefaria](https://en.wikipedia.org/wiki/Sefaria); [Sefaria versions: Genesis](https://www.sefaria.org/api/texts/versions/Genesis)

#### 4.2 Touger's Mishneh Torah on Chabad.org, and other English translations of the Mishneh Torah
- Chabad.org presents the full Mishneh Torah "translated by Eliyahu Touger" with commentary, organized by the 14 books. — [Chabad.org MT index](https://www.chabad.org/library/article_cdo/aid/682956/jewish/Mishneh-Torah.htm)
- Each Chabad.org MT page carries:
  - "Published and copyright by Moznaim Publications, all rights reserved."
  - "© Copyright, all rights reserved", with distribution encouraged only under Chabad.org's copyright policy.
  - "Vowelized Hebrew text courtesy Torat Emet under CC 2.5 license."
  - — [Chabad.org, MT chapter page](https://www.chabad.org/library/article_cdo/aid/904960/jewish/Shabbat-Chapter-One.htm)
- English translations listed by Wikipedia:
  - Bernard (1832, selections)
  - Birnbaum (1944, excerpts)
  - Yale Judaica Series (1949 onward, "almost complete" except the Book of Knowledge)
  - Hyamson (Feldheim 1981, Books 1–2; "made from the traditional printed texts")
  - Touger (Moznaim, on chabad.org)
  - Horowitz's "Perush HaMeir" (announced 2006)
  - — [WP: Mishneh Torah](https://en.wikipedia.org/wiki/Mishneh_Torah)

#### 4.3 Other digital libraries
- **Mechon Mamre** hosts the Tanakh, the Rambam's Mishneh Torah and "other sources of the Law" online only ("We do not have printed versions"). Sefaria labels its MT and Tosefta Hebrew texts public domain. — [Mechon Mamre](https://mechon-mamre.org/); [Sefaria versions: MT Introduction](https://www.sefaria.org/api/texts/versions/Mishneh_Torah,_Transmission_of_the_Oral_Law)
- **Hebrew Wikisource** has the complete Mishneh Torah ("הטקסט בספר זה הושלם"), with a page of Rambam commentaries. It links two manuscripts it calls accurate: Oxford 577, "the corrected book" (introduction, Madda, Ahavah), and Lyon municipal library MSS 8–9 (introduction, Madda, Zeraim). — [he.wikisource: משנה תורה](https://he.wikisource.org/wiki/משנה_תורה)
- Wikisource-derived texts on Sefaria carry different labels: the MT, Bavli and Sifrei Bamidbar are CC-BY-SA, the Sifrei Devarim Hebrew is Public Domain, and the Sifra (Venice 1545) and Meiri texts are "unknown". — [Sefaria versions: Berakhot](https://www.sefaria.org/api/texts/versions/Berakhot); [Sifrei Bamidbar](https://www.sefaria.org/api/texts/versions/Sifrei_Bamidbar); [Sifrei Devarim](https://www.sefaria.org/api/texts/versions/Sifrei_Devarim); [Sifra](https://www.sefaria.org/api/texts/versions/Sifra); [Meiri](https://www.sefaria.org/api/texts/versions/Meiri_on_Berakhot)
- **Bar-Ilan Responsa Project** (commercial):
  - Began in 1963; online since January 2007; won the Israel Prize in 2007.
  - "over 1,000" seforim as of version 32+ (2024).
  - Tries to base its texts on "the most accurate printed editions" (though copyright sometimes prevents this), is reputed to be relatively error-free, and has about 360,000 internal hyperlinks plus a Hebrew-specific search engine.
  - Its additions lists include the Vilna Tosefta with commentaries, the Ein Yaakov, "Kovetz Shitot Kamai" (about 60 volumes of Rishonim) and Halakhot Pesukot.
  - — [WP: "Torah database" (served at the HebrewBooks.org redirect)](https://en.wikipedia.org/wiki/HebrewBooks.org); [Bar-Ilan Responsa homepage](https://www.responsa.co.il/home.en-US.aspx)
- **Al-HaTorah** "Mikraot Gedolot" offers the Tanakh with a very large selectable commentator set, including Midreshei Halakhah, "Mitzvot Links" (מוני המצוות), Torat HaGeonim, R. Chananel, Ramban and the Tur's Torah commentaries. — [Al-HaTorah Mikraot Gedolot](https://mg.alhatorah.org/)

### Inferences
- For an AI skill, the Sefaria API is the practical backbone. It provides:
  - stable references (Bavli daf/amud; Mishnah and MT chapter:paragraph; Tur siman);
  - Hebrew base texts, mostly public domain, for almost every work in scope;
  - version-level license labels that can be filtered automatically.
  Many of the best English translations (William Davidson Talmud and Mishnah, Touger MT, JPS 1985) are CC-BY-NC, which permits non-commercial use with attribution. That matters if the skill is ever monetized.
- Commercial-safe English options: Kulp's Mishnah (CC-BY); Guggenheimer's Yerushalmi (CC-BY); Nataf's MT books (CC-BY) and Chinukh (CC0); JPS 1917, Glazer, Hyamson and Soloweyczik (PD); Soncino minor tractates (CC-BY on Sefaria); Jan Buckler's Tosafot (CC-BY).
- The Touger license looks different on the two sites: Sefaria says CC-BY-NC, Chabad.org says "all rights reserved". A Sefaria-hosted copy probably reflects a specific grant to Sefaria, so the skill should take the text from Sefaria under its stated terms and not scrape Chabad.org.
- Weak English coverage for Rif, Rosh, Mordechai, Tur and the Spanish novellae means the agent will often have to read and translate Hebrew/Aramaic itself. It should mark such renderings as its own translation.

### Gaps
- HebrewBooks.org, Otzar HaChochma and Dicta coverage and terms were not verified: the Wikipedia pages for HebrewBooks and Otzar HaChochma failed or redirected. These are left to the digital-access researcher.
- License or copyright status was not verified for: the Yale Judaica Series MT, the Soncino Talmud (Bavli), Danby/Blackman/Neusner/Artscroll Mishnah translations, Kafih's Hebrew translation of the Commentary on the Mishnah, and Neusner's Tosefta.
- Not verified: whether Al-HaTorah offers a structured Mishneh Torah with commentaries (the page fetched was its Tanakh tool).
- "Sefaria Community Translation" (CC0) labels exist for many Rishonim, but the completeness and quality of these crowd translations were not assessed.
- Sefaria's "Public Domain" labels on some 20th-century Hebrew editions (e.g., Rashba "Gerlitz/Oraita"; Chiddushei HaRa'ah, Jerusalem 1956) are taken from Sefaria's labels and were not independently checked.
