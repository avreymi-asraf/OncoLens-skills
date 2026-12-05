# Modern Jewish Thought (Hashkafa), c. 1750 – December 2026: schools, canonical works, structure and citation, authority, debates, translations and digital availability

## What are the canonical works of each modern school of Jewish thought, and how are they structured and cited?

### Takeaway
Each modern school has a small core of works, and each work has a clear internal structure that can drive citation and retrieval. Chassidut works are mostly organized by weekly parsha, apart from the Tanya, Likutei Moharan and Bnei Yissaschar. Lithuanian and Mussar works are organized by gate, chapter or volume:page. The Rav Kook corpus is organized by section, paragraph or notebook, and was largely edited posthumously by R. Tzvi Yehuda Kook and the Nazir. Sefaria's schema gives a machine-readable reference pattern for most pre-1960 works. Most post-1950 Haredi works, and Soloveitchik's major essays apart from Kol Dodi Dofek, are not on Sefaria and must be cited by printed volume:page.

### Cited Findings

**Method and data notes (for the report writer)**
- Structure, dates and places below were pulled on 5 Dec 2026 from Sefaria's index, versions and shape APIs, with English and Hebrew Wikipedia and Wikidata for biography. Where sources disagree, both values are given. — [Sefaria TOC API](https://www.sefaria.org/api/index); [Sefaria index API example](https://www.sefaria.org/api/v2/raw/index/Tanya)
- Sefaria reference syntax is "Title, Node Section:Segment", e.g. "Tanya, Part I; Likkutei Amarim 2:1". Section names come from each work's schema (e.g., Likutei Moharan uses [Torah, Section, Comment]). — [Sefaria index: Tanya](https://www.sefaria.org/api/v2/raw/index/Tanya); [Sefaria index: Likutei Moharan](https://www.sefaria.org/api/v2/raw/index/Likutei_Moharan)
- Sefaria metadata has some errors. Keter Shem Tov carries a composition date of 1877–1883 alongside its 1794 first printing. Or Yisrael's index pubDate is 1890, but its source edition is "Vilna 1900". — [Sefaria index: Keter Shem Tov](https://www.sefaria.org/api/v2/raw/index/Keter_Shem_Tov); [Sefaria versions: Ohr Yisrael](https://www.sefaria.org/api/texts/versions/Ohr_Yisrael)

#### 1. Chassidut (Hasidism)

| Work (Hebrew / transliteration) | Author (dates, place) | First printing / genre | Structure and citation format | Sources |
|---|---|---|---|---|
| כתר שם טוב *Keter Shem Tov* | Teachings of R. Yisrael Ba'al Shem Tov (BeSHT), c. 1700–1760, Medzhybizh | Zolkiew 1794–95; anthology of BeSHT teachings | Sefaria schema [Volume, Chapter, Paragraph] | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Keter_Shem_Tov); [Wikipedia: Baal Shem Tov](https://en.wikipedia.org/wiki/Baal_Shem_Tov) |
| צוואת הריב"ש *Tzava'at HaRivash* (orig. "Tzava'at MeRivash ve-Hanhagot Yesharot") | Mostly teachings of the Maggid of Mezeritch, attributed to the BeSHT; title page says it was found among the writings of R. Yeshaya of Yanov | Probably Ostroh, 1793 | Numbered paragraphs: 143 on Sefaria vs. 144 per Hebrew Wikipedia. Only 16 are explicitly attributed to the BeSHT. A target of the anti-Hasidic bans; the Gra reportedly burned it publicly (1796). | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/צוואת_הריב%22ש); [Sefaria shape](https://www.sefaria.org/api/shape/Tzava'at_HaRivash) |
| מגיד דבריו ליעקב *Maggid Devarav le-Ya'akov* | R. Dov Ber, Maggid of Mezeritch (d. 1772); compiled by his disciple the Maggid of Lutsk | Korets 1781; 2nd ed. 1784; Kehot ed. 1973; critical ed. by Rivka Schatz-Uffenheimer 1976 | Numbered teachings ([Chapter, Paragraph]). The final letters of the title spell "Dov". | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/מגיד_דבריו_ליעקב); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Maggid_Devarav_leYaakov) |
| תולדות יעקב יוסף *Toldot Ya'akov Yosef* | R. Ya'akov Yosef ha-Kohen of Polonne (1710–1784) | Korets 1780: the first Hasidic book printed | By parsha. Printed without haskamot; drew sharp Misnagdic criticism for attacking scholars. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/תולדות_יעקב_יוסף); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Toldot_Yaakov_Yosef) |
| דגל מחנה אפרים *Degel Machaneh Ephraim* | R. Moshe Chaim Ephraim of Sudilkov (b. c. 1742 or 1748, d. 1800), grandson of the BeSHT | Korets 1810, posthumously, by his son | By parsha; many teachings heard directly from the BeSHT | [Hebrew Wikipedia (author)](https://he.wikipedia.org/wiki/משה_חיים_אפרים_מסדילקוב); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Degel_Machaneh_Ephraim) |
| נועם אלימלך *No'am Elimelekh* | R. Elimelekh of Lizhensk (1717–1787) | Lemberg 1787/88 (5548), by his son R. Elazar | Part 1 by parsha; Part 2 *Likutei Shoshana*; appended *Tzetel Katan* and *Iggeret HaKodesh*. "Many set a study of it every Shabbat." A first-edition copy sold in Nov 2026 for NIS 2.36m. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/נועם_אלימלך); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Noam_Elimelekh) |
| קדושת לוי *Kedushat Levi* | R. Levi Yitzchak of Berditchev (1740–1809) | Partly printed in his lifetime (Slavuta 1798; 2nd ed. 1806) | By parsha, plus *Kedushot*: 4 for Purim and 5 for Chanukah. Known for stressing the merit and uniqueness of Israel (*sanegoria*). | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/קדושת_לוי); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Kedushat_Levi) |
| מאור עינים *Me'or Einayim* | R. Menachem Nachum of Chernobyl (1730–1797), founder of Chernobyl Hasidism | Slavuta 1798 (with *Yismach Lev*); 17 editions before WWI | By parsha. Regarded as a foundational Hasidic book. | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Me'or_Einayim); [Hebrew Wikipedia (author)](https://he.wikipedia.org/wiki/מנחם_נחום_מצ'רנוביל) |
| תניא *Tanya* (Likutei Amarim) | R. Shneur Zalman of Liadi (1745–1812), founder of Chabad | Slavuta 1796 | Five parts: I Likutei Amarim (53 ch.), II Sha'ar HaYichud veHa'Emunah (12 ch.), III Iggeret HaTeshuvah (12 ch.), IV Iggeret HaKodesh (32 epistles), V Kuntres Acharon (9). Sefaria ref: "Tanya, Part I; Likkutei Amarim 2". | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Tanya); [Sefaria shape](https://www.sefaria.org/api/shape/Tanya,_Part_IV;_Iggeret_HaKodesh); [Wikipedia](https://en.wikipedia.org/wiki/Shneur_Zalman_of_Liadi) |
| תורה אור / לקוטי תורה *Torah Ohr / Likkutei Torah* | R. Shneur Zalman | Kopys 1837 / 1848 | Ma'amarim by parsha ([Chapter, Paragraph]) | [Sefaria index: Torah Ohr](https://www.sefaria.org/api/v2/raw/index/Torah_Ohr); [Sefaria index: Likkutei Torah](https://www.sefaria.org/api/v2/raw/index/Likkutei_Torah) |
| לקוטי שיחות *Likkutei Sichot* | R. Menachem Mendel Schneerson, Lubavitcher Rebbe (1902–1994) | 39 volumes, Kehot. Vols 1–2 were assembled in 1962 from weekly booklets begun in 1958. | Talks edited and proofed by the Rebbe; unedited talks appear in *Torat Menachem – Hitva'aduyot*. Vols 1–4 are plain Yiddish; vols 5–9 and 15–29 Yiddish; vols 10–14 and 30–39 Hebrew. The later volumes hold 1,228 *likkutim*. A 2004 re-edition has 46 parsha volumes and 16 festival volumes. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/לקוטי_שיחות); [Chabad.org](https://www.chabad.org/therebbe/article_cdo/aid/68159/jewish/Likkutei-Sichot.htm) |
| ליקוטי מוהר"ן *Likutei Moharan* | R. Nachman of Breslov (1772–1810); recorded by R. Natan Sternhartz of Nemirov (1780–1844) | Part I Ostroh 1808, in R. Nachman's lifetime; Part II (*Tinyana*) Mogilev 1811; combined edition 1821 | Lessons ("torah", "siman" or "ma'amar"): Part I has 286, Part II 125. Sefaria refs: "Likutei Moharan 282", "Likutei Moharan, Part II 24"; schema [Torah, Section, Comment]. | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Likutei_Moharan); [Sefaria shape](https://www.sefaria.org/api/shape/Likutei_Moharan,_Part_II); [Hebrew Wikipedia](https://he.wikipedia.org/wiki/ליקוטי_מוהר%22ן) |
| סיפורי מעשיות *Sippurei Ma'asiyot* | R. Nachman (told in Yiddish); edited by R. Natan | 1815/16, bilingual Hebrew (top of page) and Yiddish (bottom) | 13 tales, cited by tale number; plus "talks after the tales" and additional tales | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/סיפורי_מעשיות_(ספר)); [Sefaria shape](https://www.sefaria.org/api/shape/Sippurei_Maasiyot) |
| שיחות הר"ן *Sichot HaRan* | R. Natan's record of R. Nachman's talks | First printed as an appendix to Sippurei Ma'asiyot (1815) | 308 numbered talks in the full version | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/שיחות_הר%22ן) |
| ליקוטי הלכות *Likutei Halakhot* | R. Natan of Breslov | 1843–1861 | Follows the order of the Shulchan Arukh (OC/YD/EH/CM) | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Likutei_Halakhot) |
| בני יששכר *Bnei Yissaschar* | R. Tzvi Elimelekh Spira of Dinov (1783–1841) | Zolkiew 1845/46 (Part 2, anonymously, because of the censor); Part 1 Lemberg 1850 | Arranged by the 12 months, Shabbatot and Rosh Chodesh. Sefaria schema [Essay (ma'amar), Se'if, Paragraph]. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/בני_יששכר); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Bnei_Yissaschar) |
| מי השלוח *Mei HaShiloach* | R. Mordechai Yosef Leiner of Izbica (1801–1854) | Vol. I Vienna 1859/60, compiled by his grandson; Vol. II 1922 | Two volumes, by parsha. Scholars call it "deterministic"; it drew wide criticism from Kotzk, the Galician courts and Misnagdim. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/מי_השלוח); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Mei_HaShiloach) |
| צדקת הצדיק, פרי צדיק ועוד *Tzidkat HaTzadik, Peri Tzadik*, etc. | R. Tzadok HaKohen Rabinowitz of Lublin (1823–1900), of the Izbica–Radzin school, from a Misnagdic family | Mostly posthumous (Tzidkat HaTzadik 1902) | Tzidkat HaTzadik: 264 numbered paragraphs. Peri Tzadik: by parsha and festival. Sefaria hosts 18 of his titles. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/צדוק_הכהן_מלובלין); [Sefaria shape](https://www.sefaria.org/api/shape/Tzidkat_HaTzadik); [Sefaria TOC](https://www.sefaria.org/api/index) |
| שפת אמת *Sefat Emet* | R. Yehudah Aryeh Leib Alter of Ger (1847–1905) | Piotrków 1905–08, right after his death | Five parts on Torah and festivals (the new "Or Etzion" edition has 7 volumes), plus Talmud novellae. Terse and hard to study; Ger opposes explanatory editions. Sefaria [Section, Comment] within each parsha. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/שפת_אמת_(ספר)); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Sefat_Emet) |
| שם משמואל *Shem MiShmuel* | R. Shmuel Bornsztain, 2nd Sochatchover Rebbe (1856–1926), grandson of the Kotzker | Discourses of 1910–1926, printed Piotrków 1927–34; 9 volumes | By parsha and festival | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Shem_MiShmuel); [Hebrew Wikipedia (author)](https://he.wikipedia.org/wiki/שמואל_בורנשטיין) |
| נתיבות שלום *Netivot Shalom* | R. Shalom Noach Berezovsky, Slonimer Rebbe (1911–2000) | Volumes 1985–1995 | Five volumes on the Torah, one on fundamentals of Judaism in Hasidic light, one on festivals; later booklets and extra volumes (2013, 2014) | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/נתיבות_שלום) |
| אש קודש *Esh Kodesh* | R. Kalonymus Kalman Shapira, Piaseczno Rebbe (1889–1943, murdered) | Warsaw Ghetto sermons 1939–42; printed Jerusalem 1960. Critical 2-vol. ed. *Derashot mi-Shnot HaZa'am* (2017), from the manuscript in the Ringelblum Archive. | By year (5700–5702) and parsha; 86 discourses | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Esh_Kodesh); [Hebrew Wikipedia](https://he.wikipedia.org/wiki/אש_קודש) |
| חובת התלמידים *Chovat HaTalmidim* | Same author | Warsaw 1932 | His only work published in his lifetime; "a standard textbook in contemporary yeshivot" | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Chovat_HaTalmidim) |
| ויואל משה *VaYoel Moshe* | R. Yoel Teitelbaum, Satmar Rebbe (1887–1979) | 1959 (first ma'amar only); 1961 (all three) | Three ma'amarim: (1) the Three Oaths; (2) Yishuv Eretz Yisrael; (3) Lashon HaKodesh, a reply to R. Pinchas Hirschprung | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/ויואל_משה) |

#### 2. The Lithuanian (Misnagdic) school

| Work | Author | Date / genre | Structure and citation | Sources |
|---|---|---|---|---|
| (No systematic hashkafa work) | Vilna Gaon, R. Eliyahu b. Shlomo Zalman (1720–1797), foremost leader of Misnagdic Jewry | Sefaria hosts *Iggeret HaGra*, an ethical will, and Gra commentaries on Kabbalah | — | [Wikipedia](https://en.wikipedia.org/wiki/Vilna_Gaon); [Sefaria TOC](https://www.sefaria.org/api/index) |
| קול התור *Kol HaTor* | Attributed to R. Hillel Rivlin, Gra disciple (or disciple's son) | Printed 1968 | Chapter:paragraph. The authenticity of the views it ascribes to the Gra is disputed. | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Kol_HaTor) |
| נפש החיים *Nefesh HaChaim* | R. Chaim of Volozhin (1749–1821), founder of the Volozhin yeshiva | Vilna 1824; the 1837 edition added the "Perakim" (8 ch.) between Gates III and IV | Gate I (22 ch.), II (18), III (14), Perakim (8), IV (34, on Torah study). Cite Gate:chapter, e.g. "Nefesh HaChaim 4:1". Written as a critique of, and alternative to, Hasidism; the Perakim hold its frontal critique. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/נפש_החיים); [Sefaria shape](https://www.sefaria.org/api/shape/Nefesh_HaChayim,_Gate_IV) |
| אמונה וביטחון *Emunah u-Bitachon* | Chazon Ish, R. Avraham Yeshayahu Karelitz (1878–1953; Bnei Brak) | Printed by him as an appendix; as a separate book after his death in 1953 | Short and unfinished; the chapter on prophecy breaks off. Official editions omit §§28–29, which criticize the Mussar movement. Included in the "Am HaSefer" series of 27 foundational books. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/אמונה_וביטחון_(ספר)) |
| עקבתא דמשיחא *Ikveta di-Meshicha* | R. Elchanan Wasserman (b. 1874 per English Wikipedia, 1875 per Wikidata; d. 6 Jul 1941; Baranovich; murdered in the Holocaust) | Essay | Cited by paragraph. ¶4: in the "footsteps of Messiah" period, descendants of the *erev rav* will lead the people (aimed at secular Zionism). | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/עקבתא_דמשיחא); [Wikipedia](https://en.wikipedia.org/wiki/Elchonon_Wasserman) |
| פחד יצחק *Pachad Yitzchak* | R. Yitzchak Hutner (1906–1980; Slabodka/Hebron; Rabbi Chaim Berlin, Brooklyn) | Series of ma'amarim in the Maharal's style | Rich, poetic Hebrew, though the talks were given in Yiddish; mostly written down by his daughter Bruria David | [Hebrew Wikipedia (author)](https://he.wikipedia.org/wiki/יצחק_הוטנר) |
| מכתב מאליהו *Michtav MeEliyahu* | R. Eliyahu Eliezer Dessler (1892–1953; London/Gateshead; mashgiach of Ponevezh from 1947) | 5 vols, 1955–1997, ed. R. Aryeh Carmell and R. Chaim Friedlander; Chanukah/Purim volume 2015 | Cited by volume:page. Translated into English, parts into French. "Widespread in the yeshiva world." | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/מכתב_מאליהו); [Wikipedia](https://en.wikipedia.org/wiki/Eliyahu_Eliezer_Dessler) |
| עלי שור *Alei Shur* | R. Shlomo Wolbe (1914–2005; Berlin, Sweden, Jerusalem) | Vol. I 1966; Vol. II about 20 years later; both anonymous. New editions 2014 (I) and 2021 (II). | Two volumes divided into *she'arim*, e.g. Gate 1 "entering the world of Torah", Gate 2 "general self-education". A basic guide for the yeshiva student. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/עלי_שור); [Wikipedia](https://en.wikipedia.org/wiki/Shlomo_Wolbe) |
| שיחות מוסר *Sichot Mussar* | R. Chaim Shmuelevitz (1902–1979; Mir, Shanghai, Jerusalem) | Mir talks, written down in his lifetime by his son R. Refael and nephew R. Aryeh Finkel | — | [Hebrew Wikipedia (author)](https://he.wikipedia.org/wiki/חיים_שמואלביץ) |
| שפתי חיים *Siftei Chaim* | R. Chaim Friedlander (1923–1986; mashgiach of Ponevezh) | Posthumous series from 1986, ed. his son-in-law R. Gavriel Zloshinsky and son R. Nechemia; the first volume is "Emunah" | — | [Hebrew Wikipedia (author)](https://he.wikipedia.org/wiki/חיים_פרידלנדר) |
| — | R. Aharon Kotler (1892–1962), founder of Beth Medrash Govoha, Lakewood | — | — | [Wikipedia](https://en.wikipedia.org/wiki/Aharon_Kotler) |

#### 3. The Mussar movement

| Work | Author | Date | Structure and citation | Sources |
|---|---|---|---|---|
| אור ישראל *Or Yisrael* | R. Yisrael Salanter (Lipkin) (1809/10–1883); compiled by his student R. Yitzchak (Itzele) Blazer | Vilna 1900 (Sefaria's source edition) | Sections: Sha'arei Or; letters; *Iggeret HaMussar*; *Netivot Or*; *Kokhavei Or* | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Ohr_Yisrael); [Sefaria versions](https://www.sefaria.org/api/texts/versions/Ohr_Yisrael) |
| אגרת המוסר *Iggeret HaMussar* | Salanter | Königsberg 1858 | A single letter, now printed inside Or Yisrael | [Hebrew Wikipedia: Mussar movement](https://he.wikipedia.org/wiki/תנועת_המוסר) |
| Kelm school | R. Simcha Zissel Ziv, the Alter of Kelm (1824–1898), founder of the Kelm Talmud Torah | — | (*Chokhmah u-Mussar* not verified; see Gaps) | [Wikipedia](https://en.wikipedia.org/wiki/Simcha_Zissel_Ziv) |
| אור הצפון *Or HaTzafun* | R. Nosson Tzvi Finkel, the Alter of Slabodka (1849–1927) | Kaunas 1928 | Titled essays arranged by parsha | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Ohr_HaTzafun); [Wikipedia](https://en.wikipedia.org/wiki/Nosson_Tzvi_Finkel_(Slabodka)) |
| מדרגת האדם *Madregat HaAdam* | R. Yosef Yozel Horowitz, the Alter of Novardok (1847–1919) | Booklets printed in the 1910s–20s in Poland and Ukraine; now one volume | Named ma'amarim (e.g., *Tekufat HaOlam*, *Madregat HaAdam be-Tikkun HaMiddot*). Novardok yeshivot studied one booklet per month (Tekufat HaOlam in Tishrei, and so on). Central theme: *bitachon*. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/מדרגת_האדם); [Wikipedia](https://en.wikipedia.org/wiki/Yosef_Yozel_Horwitz) |
| מאמר מזכה הרבים *Ma'amar Mezakeh HaRabim* | Same | Piotrków 1922/24 | Chapters | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Ma'amar_Mezakeh_HaRabim) |
| Mir mashgichim | R. Yerucham Levovitz (c. 1873/75–1936); R. Yechezkel Levenstein (1885–1974) | — | (Works not verified; see Gaps) | [Wikipedia: Levovitz](https://en.wikipedia.org/wiki/Yeruchom_Levovitz); [Wikipedia: Levenstein](https://en.wikipedia.org/wiki/Yechezkel_Levenstein) |
| שמירת הלשון *Shemirat HaLashon* | Chafetz Chaim, R. Yisrael Meir Kagan (1838–1933, Radun) | 1876 | Book I (*Sha'ar HaZechirah*, *Sha'ar HaTevunah*, *Sha'ar HaTorah*, epilogue) and Book II. The ethical companion to the halakhic *Chafetz Chaim*. | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Shemirat_HaLashon) |
| אהבת חסד *Ahavat Chesed* | Same | 1888 | Part I (laws of loans, pledges, wages) and Part II (chapters) | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Ahavat_Chesed) |
| Shorter Chafetz Chaim essays | Same | 20th c. | *Ahavat Yisrael*; *Ma'amar Tzipita LeYeshuah* (on actively awaiting the Messiah); *Kuntres Chovat HaShemirah*; *Ma'amar Torat HaBayit* | [Sefaria TOC](https://www.sefaria.org/api/index) |
| (pre-1750 but core) מסילת ישרים *Mesillat Yesharim* | Ramchal | 18th c. | Studied in virtually every yeshiva since the Mussar movement brought formal mussar study into the curriculum | [Wikipedia](https://en.wikipedia.org/wiki/Mesilat_Yesharim) |

#### 4. German Orthodoxy (Torah im Derekh Eretz / Neo-Orthodoxy)

| Work | Author | Date | Structure and citation | Sources |
|---|---|---|---|---|
| אגרות צפון *Iggerot Tzafun / The Nineteen Letters* | R. Samson Raphael Hirsch (1808–1888; Oldenburg, Emden, Moravia, Frankfurt secessionist community from 1851) | Altona 1836, in German, under the pseudonym "Ben Uziel" | 19 letters ([Letter, Paragraph]): fictional correspondence between a young rabbi and a young intellectual | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Nineteen_Letters); [Wikipedia](https://en.wikipedia.org/wiki/Samson_Raphael_Hirsch) |
| חורב *Horeb* | Hirsch | Written in Oldenburg 1835; Altona 1837 | 719 numbered paragraphs (cite "Horeb §n"); divides the commandments into six categories | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Horeb); [Sefaria shape](https://www.sefaria.org/api/shape/Horeb) |
| רש"ר הירש על התורה *Commentary on the Pentateuch* | Hirsch | Frankfurt, from 1867 | Book chapter:verse | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Rav_Hirsch_on_Torah) |
| Neo-Orthodoxy | Founders: Hirsch and R. Azriel Hildesheimer (1820–1899; "a founder of Modern Orthodox Judaism") | 19th c. | Hirsch's major polemics concerned dogma (Torah from Heaven), not halakha | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/נאו-אורתודוקסיה_(יהדות)); [Wikipedia: Hildesheimer](https://en.wikipedia.org/wiki/Azriel_Hildesheimer) |
| מלמד להועיל *Melammed LeHo'il* (responsa; context) | R. David Zvi Hoffmann | Frankfurt 1926–32 | Responsa by part and siman | [Sefaria versions](https://www.sefaria.org/api/texts/versions/Melammed_Lehoil_Part_I) |

#### 5. Religious Zionism

**Precursors**
- R. Zvi Hirsch Kalischer (1795–1874) argued on religious grounds for Jewish resettlement of the Land of Israel, before Herzl. — [Wikipedia](https://en.wikipedia.org/wiki/Zvi_Hirsch_Kalischer)
- R. Judah Alkalai (1798–1878) was a Bosnian Sephardi precursor of modern Zionism. — [Wikipedia](https://en.wikipedia.org/wiki/Judah_Alkalai)
- R. Yitzchak Yaacov Reines (1839–1915) founded the Mizrachi movement and corresponded with Herzl. — [Wikipedia](https://en.wikipedia.org/wiki/Yitzchak_Yaacov_Reines)

**Rav Kook corpus.** R. Avraham Yitzchak HaKohen Kook (1865–1935; Zeimel, Boisk, Jaffa, London, St. Gallen, Jerusalem). Few of his books were written as books. Most were compiled by disciples from his notebooks or printed in the order he wrote them. — [Hebrew Wikipedia: Orot HaKodesh](https://he.wikipedia.org/wiki/אורות_הקודש)

| Work | Editing / dates | Structure and citation | Sources |
|---|---|---|---|
| אורות *Orot* | First ed. Av 1920 (Degel Yerushalayim), ed. R. Tzvi Yehuda Kook, mainly from Shemonah Kevatzim; expanded ed. 1950 (Mossad HaRav Kook) | *Orot me-Ofel* (Eretz Yisrael, 8 ch.; HaMilchamah, 10 ch.; Yisrael u-Techiyato, 32 ch.); *Orot HaTechiyah* (72 ch.); *Le-Mahalach ha-Ide'ot be-Yisrael*, etc. Cite section and chapter, e.g. "Orot, Orot HaTechiyah 18". | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/אורות_(ספר)); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Orot) |
| אורות הקודש *Orot HaKodesh* | Ed. the Nazir (R. David Cohen). Vols I–II ("Chokhmat HaKodesh") 1938; vol. III ("Musar HaKodesh") 1950; vol. IV 1990 | Vol. I: gates Chokhmat HaKodesh and Higayon HaKodesh. Vol. II: five ma'amarim. Vol. III: Musar HaKodesh and Derekh HaKodesh. Vol. IV: five ma'amarim. Sefaria [Volume, Gate, Section, Paragraph]. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/אורות_הקודש); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Orot_HaKodesh) |
| אורות התשובה *Orot HaTeshuvah* | Ed. R. Tzvi Yehuda; the first three chapters were written as such by Rav Kook. Printed 1924/25; more than 10 editions. | Chapter:paragraph (e.g., ch. 1–3 typology of repentance; ch. 4–6 collective teshuvah) | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/אורות_התשובה); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Orot_HaTeshuvah) |
| שמונה קבצים *Shemonah Kevatzim* | Eight manuscript notebooks, 1904–1919; first published 1999 (3 vols), 2004 (2 vols), 2020 (Mossad HaRav Kook, ed. R. Moshe Tzuriel) | Kovetz:paragraph (Kovetz 1 has 903 paragraphs; Kovetz 2 = *Arpilei Tohar*, 261 paragraphs). Sefaria [Kovetz, Paragraph, Segment]. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/שמונה_קבצים); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Shemonah_Kevatzim) |
| עין אי"ה *Ein Ayah* | On the aggadot of Berakhot and Shabbat (and Mishnayot Zera'im) as found in Ein Ya'akov; begun in Zeimel, unfinished (manuscript breaks off at Shabbat 108). 4 vols ed. R. Ya'akov Filber, Machon HaRatzyah, from 1986. | Numbered paragraphs by tractate and chapter (Sefaria [Chapter, Section, Comment]) | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/עין_איה); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Ein_Ayah) |
| עולת ראיה *Olat Re'iyah* | Siddur and Haggadah commentary, ed. R. Tzvi Yehuda; Sefaria pubDate 1949 | By prayer section; opens with essays on prayer | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Olat_Reiyah); [Sefaria TOC](https://www.sefaria.org/api/index) |
| אגרות הראי"ה *Iggerot HaRe'iyah* | 3 vols, Mossad HaRav Kook, ed. R. Tzvi Yehuda (letters to c. 1919). Vol. 4 1984 (Machon HaRatzyah, ed. Ya'akov Filber; long considered incomplete and unproofed; corrected e-edition 2016). New series from 2018 (Machon HaRatzyah with Beit HaRav, ed. R. Ze'ev Neuman): vols 4–7, 1920–1924. 5691 volume (Har Bracha, 2020). The last decade (1926–1935) is unpublished. R. Shlomo Aviner's topical arrangement *Halichot HaRe'iyah* appeared in 2005 (4 vols). | Volume and letter number | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/אגרות_הראיה) |
| Others on Sefaria | *Musar Avikha* (written 1896, printed 1946; 4 chapters); *Middot HaRa'ayah*; *LeNevukhei HaDor*; *Ma'amar HaDor*; *Midbar Shur*; *Orot HaTorah* | — | [Sefaria TOC](https://www.sefaria.org/api/index); [Sefaria shape: Musar Avikha](https://www.sefaria.org/api/shape/Musar_Avikha) |
| Halakhic responsa (context) | *Mishpat Kohen*, *Da'at Kohen*, *Ezrat Kohen*, *Orach Mishpat*. Some letters are split between these and Iggerot HaRe'iyah. | — | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/אגרות_הראיה) |

**Disciples and later Religious Zionist thinkers**

| Thinker | Facts | Sources |
|---|---|---|
| R. Tzvi Yehuda Kook (1891–1982) | Rosh yeshiva of Mercaz HaRav. Co-credited with "Kookian Zionism"; shaped Gush Emunim, founded by his students. Edited his father's Orot, Orot HaTeshuvah, Olat Re'iyah and Iggerot. | [Wikipedia](https://en.wikipedia.org/wiki/Zvi_Yehuda_Kook); [Hebrew Wikipedia: Orot](https://he.wikipedia.org/wiki/אורות_(ספר)) |
| The Nazir, R. David Cohen (1887–1972) | Talmudist, philosopher, kabbalist; took a Nazirite vow at the outbreak of WWI; editor of Orot HaKodesh | [Wikipedia](https://en.wikipedia.org/wiki/David_Cohen_(rabbi)) |
| R. Ya'akov Moshe Charlap (1882–1951) | Rosh yeshiva of Mercaz HaRav; author of the *Mei Marom* series | [Wikipedia](https://en.wikipedia.org/wiki/Yaakov_Moshe_Charlap) |
| R. Yissachar Shlomo Teichtal (d. 1945) | *Em HaBanim Semechah* (Budapest 1943): redemption only through uniting to rebuild the Land. Moved from anti-Zionism to Religious Zionism during the Holocaust. | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Em_HaBanim_Semecha); [Sefaria versions](https://www.sefaria.org/api/texts/versions/Em_HaBanim_Semecha); [Wikipedia: Holocaust theology](https://en.wikipedia.org/wiki/Holocaust_theology) |
| R. Yehuda Amital (1924–2010) | Rosh yeshiva of Har Etzion. The hesder concept is attributed to him (Israel Prize to the hesder program, 1991). Served as a cabinet minister; associated with the Israeli Left. | [Wikipedia](https://en.wikipedia.org/wiki/Yehuda_Amital) |
| R. Aharon Lichtenstein (1933–2015) | Har Etzion; Israel Prize. Works: *By His Light* (Maggid 2016 rev.); *Leaves of Faith* vols 1–2; *Varieties of Jewish Experience*; *Minchat Aviv* (2014); *Mussar Aviv* (2016); *Return and Renewal* (2018) | [Wikipedia](https://en.wikipedia.org/wiki/Aharon_Lichtenstein) |
| R. Shagar, Shimon Gershon Rosenberg (1949–2007) | Religious postmodern, neo-Hasidic thinker; founded Siach Yitzchak (1996, later Efrat). Sefaria hosts *Panekha Avakesh* (Alon Shvut 2008), *Zikaron leYom Rishon*, *Pur Hu HaGoral* and a Shemitah Talmud series. His *Shiurim al Likutei Moharan* (2 vols) expound R. Nachman. | [Wikipedia](https://en.wikipedia.org/wiki/Shimon_Gershon_Rosenberg); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Panekha_Avakesh); [Hebrew Wikipedia: Likutei Moharan](https://he.wikipedia.org/wiki/ליקוטי_מוהר%22ן) |
| R. Eliezer Melamed (b. 1961) | Rosh yeshiva of Har Bracha. *Peninei Halakhah, Emunah u-Mitzvoteha* is on Sefaria (CC-BY-NC). | [Wikipedia](https://en.wikipedia.org/wiki/Eliezer_Melamed); [Sefaria versions](https://www.sefaria.org/api/texts/versions/Peninei_Halakhah,_Emunah_Umitzvoteha) |

#### 6. North American and Anglo Orthodoxy

| Work / thinker | Facts (structure, dates, editions) | Sources |
|---|---|---|
| R. Joseph B. Soloveitchik (1903–1993) | His thought synthesizes neo-Kantian existentialism with the centrality of halakha. | [Wikipedia](https://en.wikipedia.org/wiki/Joseph_B._Soloveitchik) |
| איש ההלכה *Halakhic Man* | Written in Hebrew; first printed in *Talpiot*, spring 1944. Reprinted in Israel in *Be-Sod ha-Yachid ve-ha-Yachad* (1976) and *Ish ha-Halakhah – Galuy ve-Nistar* (1979). Two parts: the worldview of halakhic man, and his creative capacity. English trans. Lawrence Kaplan (JPS, 1983); National Jewish Book Award 1985. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/איש_ההלכה); [Wikipedia](https://en.wikipedia.org/wiki/Joseph_B._Soloveitchik) |
| *The Lonely Man of Faith* | Written in English in the 1950s. *Tradition* 7:2 (1965); Doubleday 1992; Jason Aronson 1997; Koren rev. 2011. Hebrew translations: Mossad HaRav Kook (1968) and Yedioth (2019, Kalman Neuman). Adam I ("majestic man") vs. Adam II ("covenantal man"). | [Wikipedia](https://en.wikipedia.org/wiki/Joseph_B._Soloveitchik); [Hebrew Wikipedia](https://he.wikipedia.org/wiki/איש_האמונה_הבודד) |
| קול דודי דופק *Kol Dodi Dofek* | Yom HaAtzmaut address at Yeshiva University, 1956; printed Jerusalem 1961. Sections include "The Righteous Suffer", "Six Knocks", "Covenant of Destiny". English trans. David Z. Gordon (YU/Ktav 2006). "A classic of religious Zionist philosophy." | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Kol_Dodi_Dofek); [Wikipedia](https://en.wikipedia.org/wiki/Joseph_B._Soloveitchik) |
| ובקשתם משם *U-Vikkashtem mi-Sham* | Drafted after Halakhic Man; published 1978. English *And From There You Shall Seek*, trans. Naomi Goldblum (Ktav 2008). Soloveitchik considered it superior to Halakhic Man. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/ובקשתם_משם); [Wikipedia](https://en.wikipedia.org/wiki/Joseph_B._Soloveitchik) |
| על התשובה *Al HaTeshuvah / On Repentance* | Redacted by Pinchas Peli from Soloveitchik's annual Yiddish teshuvah lectures (heard 1962–74); Jerusalem 1979. Seven chapters; not composed by Soloveitchik himself. English editions: Jason Aronson (rev.), Maggid 2017. | [Wikipedia](https://en.wikipedia.org/wiki/Joseph_B._Soloveitchik); [Jewish Link](https://jewishlink.news/rav-soloveitchik-the-personal-ruminations-included-in-al-ha-teshuvah/); [Koren PDF](https://korenpub.co.il/cdn/shop/files/9781592644780.pdf) |
| Other Soloveitchik | *The Halakhic Mind* (written 1944, published 1986); MeOtzar HaRav series: *Family Redeemed* (2004), *Out of the Whirlwind* (2004), *Worship of the Heart* (2004), *Emergence of Ethical Man* (2005) | [Wikipedia](https://en.wikipedia.org/wiki/Joseph_B._Soloveitchik) |
| R. Norman Lamm (1927–2020), *Torah Umadda* (1990) | Presents six models of Torah Umadda, with Hirsch's as the "cultural" model. Holds the two concepts largely complementary, but "Torah Umadda does not imply ... coequality." Focuses on the individual (per Sacks's 1990 review). | [Wikipedia](https://en.wikipedia.org/wiki/Norman_Lamm); [Wikipedia: Torah Umadda](https://www.wikipedia.org/wiki/Torah_Umada); [Rabbi Sacks archive](https://rabbisacks.org/archive/torah-umadda-the-unwritten-chapter-leylah/) |
| R. Eliezer Berkovits (1908–1992; Nagyvárad, Jerusalem) | Sefaria hosts *With God in Hell* (1979), *Crisis and Faith*, *Man and God*, *Jewish Women in Time and Torah*, *The Scientific and the Religious World View*, *Major Themes in Modern Philosophies of Judaism*, *A Jewish Critique of the Philosophy of Martin Buber*, *Towards Historic Judaism*, *Unity in Judaism*, and others | [Wikipedia](https://en.wikipedia.org/wiki/Eliezer_Berkovits); [Sefaria TOC](https://www.sefaria.org/api/index) |
| R. Aryeh Kaplan (1934–1983) | *Living Torah*, Kabbalistic commentaries, NCSY pamphlets (a factor in the ba'al teshuvah movement); translator for the Breslov Research Institute (*Rabbi Nachman's Wisdom* 1973; *Rabbi Nachman's Stories* 1983) | [Wikipedia](https://en.wikipedia.org/wiki/Aryeh_Kaplan); [Wikipedia: BRI](https://en.wikipedia.org/wiki/Breslov_Research_Institute) |
| R. Adin Steinsaltz (1937–2020) | Chabad rabbi; Talmud edition (Hebrew, then Koren English, completed); Israel Prize 1988. Sefaria hosts his Tanakh commentary and a Tanya version from the Steinsaltz Center (license unknown). | [Wikipedia](https://en.wikipedia.org/wiki/Adin_Steinsaltz); [Sefaria versions: Tanya](https://www.sefaria.org/api/texts/versions/Tanya) |
| Rabbi Lord Jonathan Sacks (1948–2020) | Chief Rabbi of the UK and Commonwealth 1991–2013. Sefaria hosts about 25 of his books (*Covenant & Conversation*, *The Dignity of Difference*, *The Great Partnership*, *Not in God's Name*, *Morality*, *Crisis and Covenant*, ...). | [Wikipedia](https://en.wikipedia.org/wiki/Jonathan_Sacks); [Sefaria TOC](https://www.sefaria.org/api/index) |

#### 7. Sephardi, Mizrahi and Italian thought

| Thinker / work | Facts | Sources |
|---|---|---|
| R. Yosef Hayyim of Baghdad, the Ben Ish Chai (1835–1909; Wikidata gives 1833) | *Ben Ish Chai*: halakha by weekly parsha, with mystical insights, for the masses. *Ben Yehoyada*: commentary on the aggadot of the Talmud, by tractate (on Sefaria; Hebrew CC0 from the Jerusalem 1897 ed.). *Od Yosef Chai – Derashot* (1910); *Imrei Binah* (riddles and instruction). | [Wikipedia](https://en.wikipedia.org/wiki/Yosef_Hayyim); [Sefaria versions: Ben Yehoyada on Berakhot](https://www.sefaria.org/api/texts/versions/Ben_Yehoyada_on_Berakhot); [Sefaria index: Od Yosef Chai](https://www.sefaria.org/api/v2/raw/index/Od_Yosef_Chai;_Derashot) |
| R. Eliyahu Benamozegh (1823–1900; Livorno, about 50 years as rabbi) | *Em LaMikra* (Livorno 1862–63): a Torah commentary using philology, archaeology and history while defending rabbinic tradition; it elicited controversy. *Israel and Humanity* (1863), English trans. 1995. Central idea: unity of humankind on universalist Jewish foundations. Scholem said nothing like one of his books had been written since the Guide. Most of his writings are unpublished in Hebrew. | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Em_LaMikra); [Wikipedia](https://en.wikipedia.org/wiki/Elijah_Benamozegh); [Hebrew Wikipedia](https://he.wikipedia.org/wiki/אליהו_בן-אמוזג) |
| Abuchatzeira family (Morocco and Israel) | R. Ya'akov Abuchatzeira, the *Abir Ya'akov* (1806–1880). R. David Abuchatzeira, "Baba Du" (1866–1919), executed in Tafilalt; his books were re-issued in 2014 at the initiative of R. David Chai Abuchatzeira. R. Yisrael Abuchatzeira, the Baba Sali (1889–1984), kabbalist known for miracle-working prayer; his Netivot grave is a shrine. A charismatic-mystical tradition rather than systematic hashkafa (inference). | [Wikipedia: Abir Yaakov](https://en.wikipedia.org/wiki/Yaakov_Abuhatzeira); [Hebrew Wikipedia: R. David](https://he.wikipedia.org/wiki/דוד_אבוחצירא); [Wikipedia: Baba Sali](https://en.wikipedia.org/wiki/Baba_Sali) |
| R. Ben-Zion Meir Chai Uziel (1880–1953) | Sephardi Chief Rabbi of Mandatory Palestine 1939–48 and of Israel 1948–53. *Hegyonei Uziel* (1953–54), gates on divine recompense, the nation, pure faith, free will, providence and fear of God, and Gate VIII "the believer and the free-thinker in the nation's revival". *Mishpetei Uziel* (responsa). | [Wikipedia](https://en.wikipedia.org/wiki/Ben-Zion_Meir_Hai_Uziel); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Hegyonei_Uziel) |
| R. Chaim David HaLevi (1924–1998) | Posek and thinker; Sephardi Chief Rabbi of Rishon LeZion (1951–73) and Chief Rabbi of Tel Aviv-Yafo (1973–98); Israel Prize and Rav Kook Prize. His *Kitzur Shulchan Arukh Mekor Chaim* (1975) is a main halakha textbook in state-religious schools. Disciple and personal secretary of R. Uziel. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/חיים_דוד_הלוי) |
| R. Yosef Messas (1892–1974) | Moroccan-Israeli posek, poet and historian; rabbi of Tlemcen, later Sephardi rabbi of Haifa | [Wikipedia](https://en.wikipedia.org/wiki/Joseph_Messas) |
| R. Yehuda Léon Ashkenazi, "Manitou" (1922–1996; Oran, France, Jerusalem) | With Levinas and Neher, a leader of the "Paris School of Jewish Thought". Absorbed elements from kabbalists including R. Yehuda Ashlag. Sought to bridge Jewish tradition and Western concepts for distanced Jews. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/יהודא_ליאון_אשכנזי) |
| R. Ovadia Yosef (1920–2013) | Sephardi Chief Rabbi 1972–83; founder and leader of Shas. Held that Sephardim in Israel follow R. Yosef Karo's Shulchan Arukh. His land-for-peace responsum puts *pikuach nefesh* over retaining territory, which Chief Rabbi Goren opposed. A partisan source claims he reversed it in 2003 (unconfirmed). | [Wikipedia](https://en.wikipedia.org/wiki/Ovadia_Yosef); [JTA archive](https://www.jta.org/archive/rabbis-at-odds-over-withdrawal); [JewishIdeas PDF](https://jewishideas.org/print/pdf/node/3003); [Jewish Press](https://jewishpress.com/letter-reveals-rav-ovadia-reversed-land-for-peace-ruling-in-2003/) |
| R. Meir Mazuz (27 Mar 1945 – 19 Apr 2025) | Tunisian-Israeli posek; head of Kisse Rachamim; spiritual leader of the Yachad party from 2014 | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/מאיר_מאזוז); [Wikipedia](https://en.wikipedia.org/wiki/Meir_Mazuz) |
| Yemenite figures | R. Yichye Qafih (1850–1931), chief rabbi of Sana'a and advocate of educational reform; R. Yosef Qafih (1917–2000); R. Shalom Sharabi, the Rashash (1720–1777), Yemenite kabbalist, head of Beit El yeshiva in Jerusalem | [Wikipedia: Yichye Qafih](https://en.wikipedia.org/wiki/Yihya_Qafih); [Wikipedia: Sharabi](https://en.wikipedia.org/wiki/Shalom_Sharabi) |
| Scholarship on Sephardic "moderation" | Zvi Zohar: *Rabbinic Creativity in the Modern Middle East* (2013), on Iraq, Syria and Egypt. Rabbis there responded neither with "the New is forbidden by Torah" nor with Reform; the difference stems from distinct ideals of "the ideal Jew". Also *Tradition and Change* (Ben Zvi Inst., 1993) and "Sephardic Rabbinic Responses to Modernity" (in *Jews among Muslims*). Zohar himself asks whether the moderation was abandoned by recent Sephardi leaders. R. Marc D. Angel (b. 1945), rabbi emeritus of Shearith Israel, NY. | [JBC](https://www.jewishbookcouncil.org:443/book/rabbinic-creativity-in-the-modern-middle-east); [Bar-Ilan CRIS](https://cris.biu.ac.il/en/publications/sephardic-rabbinic-responses-to-modernity-some-central-characteri/); [Hartman Institute](https://www.hartman.org.il/sephardic-halachic-rulings-from-moderation-and-inclusion-to-extremism-and-separatism/); [Wikipedia: Angel](https://en.wikipedia.org/wiki/Marc_D._Angel) |

#### 8. Modern Kabbalah

| Work / thinker | Facts | Sources |
|---|---|---|
| R. Yehuda Leib HaLevi Ashlag, the Ba'al HaSulam (1885/86–1954; Łuków, then the Land of Israel from 1922) | *Talmud Eser HaSefirot* (TES): Lurianic Kabbalah in 16 parts, each with *Or Penimi* (line commentary) and *Histaklut Penimit*, plus question-and-answer tables. Published Jerusalem from 1937; "the central textbook for students of Kabbalah". *HaSulam*: Hebrew translation and commentary on the Zohar, 1943–53, printed from 1945. Introductions and *Kuntres Mattan Torah* are also on Sefaria. Promoted mass dissemination of Kabbalah. | [Sefaria index: TES](https://www.sefaria.org/api/v2/raw/index/Talmud_Eser_HaSefirot); [Sefaria index: Sulam](https://www.sefaria.org/api/v2/raw/index/Sulam_on_Zohar); [Wikipedia](https://en.wikipedia.org/wiki/Yehuda_Ashlag) |
| לשם שבו ואחלמה *Leshem Shevo ve-Achlamah* | R. Shlomo Elyashiv, the "Ba'al HaLeshem" (1841–1926), Lithuanian kabbalist and grandfather of R. Yosef Shalom Elyashiv; a study-partner of Rav Kook in Zeimel. Four main parts, including *Sefer HaKadosh* (*Hakdamot u-She'arim*), *Sefer HaDe'ah* (the world of Tohu) and *Chelek HaBiurim* (on *Etz Chaim*); plus posthumous *Gilyonei Leshem* and *Niglot Leshem*. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/שלמה_אלישיב); [Wikipedia](https://en.wikipedia.org/wiki/Shlomo_Elyashiv) |
| R. Ya'akov Moshe Hillel (b. 1945: 29 Aug per English Wikipedia, 8 Aug per Wikidata) | Head of the kabbalistic yeshiva Ahavat Shalom, Jerusalem. *VaYashav HaYam* (responsa); *Tamim Tihyeh*, in English *Faith and Folly: The Occult in Torah Perspective* (Feldheim 1990); multi-volume Lurianic works. Students include R. Shimshon Dovid Pincus. | [Wikipedia](https://en.wikipedia.org/wiki/Yaakov_Moshe_Hillel); [Ktav](https://ktav.com/products/faith-folly) |
| R. Yitzhak Kaduri (c. 1898–2006) | Haredi kabbalist; taught and practiced the *kavanot* of the Rashash | [Wikipedia](https://en.wikipedia.org/wiki/Yitzhak_Kaduri) |

### Inferences
- **Citation templates for the skill.** Parsha-organized Chassidic works (Toldot, Degel, Noam Elimelech, Kedushat Levi, Me'or Einayim, Sefat Emet, Shem MiShmuel, Mei HaShiloach, Peri Tzadik) should be cited as "Work, Parsha [+ section/paragraph or year]". Tanya: "Tanya, Likutei Amarim ch. N" (or Iggeret HaKodesh epistle N). Likutei Moharan: "LM I:N" or "LM II:N". Nefesh HaChaim: Gate:chapter. Rav Kook: Orot section and chapter; Orot HaKodesh vol./page or Sefaria node; Shemonah Kevatzim Kovetz:paragraph. Michtav MeEliyahu and Alei Shur: vol.:page. Likkutei Sichot: vol.:page. This follows from the structures documented above.
- **Edition sensitivity.** Several Kook works exist in posthumous editions that differ in content: Orot 1920 vs. 1950, Shemonah Kevatzim 1999/2004/2020, Iggerot vols 1–3 vs. the new series. A grounded agent should record which edition a quotation comes from.
- **Corpus layering.** Many "canonical" works are compilations by students: Or Yisrael (Blazer), Michtav MeEliyahu (Carmell/Friedlander), Pachad Yitzchak (Bruria David), Siftei Chaim, Sichot Mussar, Likutei Moharan and Sippurei Ma'asiyot (R. Natan), Tzava'at HaRivash (attribution disputed), On Repentance (Peli). Attribution should be phrased as "teachings of X as recorded by Y".

### Gaps
- Not verified in this research: the structure of Pachad Yitzchak (believed to be volumes by festival, with ma'amar numbering); the volume count and title of Sichot Mussar; the Kelm *Chokhmah u-Mussar*; Levovitz's *Da'at Chochmah u-Mussar*; Levenstein's *Or Yechezkel*; Wasserman's *Kovetz Ma'amarim*; R. Aharon Kotler's thought writings (*Mishnat Rabbi Aharon*); R. Tzvi Yehuda Kook's works (e.g., *LiNtivot Yisrael*); the Nazir's *Kol HaNevuah*; R. Amital's books; R. Yosef Messas's major works; Kalischer's *Derishat Tziyon*; Hildesheimer's Rabbinerseminar.
- The compiler of Keter Shem Tov (traditionally R. Aharon HaKohen of Apta) could not be checked: the Wikipedia lookup returned no page.
- Hebrew Wikipedia rate-limited automated fetches (HTTP 429). Articles for Tanya, Keter Shem Tov, Or Yisrael, Iggeret HaMussar, Or HaTzafun, Shemirat HaLashon, Ahavat Chesed, Ben Yehoyada, Hegyonei Uziel, TES, the Sulam, Horeb, Nineteen Letters and the Mitnagdim article were not retrieved, so Sefaria metadata was used for these.

## Which thinkers and works are authoritative in each contemporary Orthodox community, and how do the communities differ on key hashkafic questions?

### Takeaway
Authority is community-specific. Chabad studies the Tanya and the Rebbe's corpus daily through Chitas. Breslov centres on Likutei Moharan, and each other Hasidic court on its own dynasty's books (Ger on Sefat Emet, Slonim on Netivot Shalom, Satmar on VaYoel Moshe). The Lithuanian yeshiva world relies on Nefesh HaChaim, Mesillat Yesharim and the mussar canon, with the Chazon Ish and living roshei yeshiva as bearers of da'at Torah. Religious Zionism centres on Rav Kook, Modern Orthodoxy on Soloveitchik, Lamm and Sacks, and Sephardi Haredim on R. Ovadia Yosef's halakhic programme, now carried on by his sons. The sharpest divides are over Zionism, from Kookian redemption to the Satmar Three Oaths, and over secular study, rabbinic authority, science, women's learning and messianism.

### Cited Findings

#### A. Authority map by community (status as of 5 Dec 2026)

**Chabad-Lubavitch**
- Core corpus: the Tanya and the Lubavitcher Rebbe's teachings, which run to over 400 published volumes, including Likkutei Sichot. — [Wikipedia: Menachem Mendel Schneerson](https://en.wikipedia.org/wiki/Menachem_Mendel_Schneerson); [Hebrew Wikipedia: Likkutei Sichot](https://he.wikipedia.org/wiki/לקוטי_שיחות)
- Daily "Chitas" (Chumash, Tehillim, Tanya). The Tanya is divided into a yearly cycle with separate leap-year tracks, and the schedule is printed as an appendix ("Moreh Shiur"). — [Chabad.org: What Is Chitas](https://www.chabad.org/library/article_cdo/aid/6031317/jewish/What-Is-Chitas-The-Daily-Study-Program.htm); [Wikipedia: Chitas](https://en.wikipedia.org/wiki/Chitas)
- R. Yoel Kahn (14 Feb 1930 – 15 Jul 2021) was "a senior Chabad rabbi who worked for the Lubavitcher Rebbe". R. Yitzchak Ginsburgh (b. 14 Nov 1944, living) is "affiliated with the Chabad movement" and was regarded in 1996 as one of Chabad's leading authorities on Jewish mysticism. — [Wikipedia: Yoel Kahn](https://en.wikipedia.org/wiki/Yoel_Kahn); [Wikipedia: Yitzchak Ginsburgh](https://en.wikipedia.org/wiki/Yitzchak_Ginsburgh)

**Breslov**
- Likutei Moharan is the movement's foundational book; a daily-page study cycle has run since 1997. — [Hebrew Wikipedia: Likutei Moharan](https://he.wikipedia.org/wiki/ליקוטי_מוהר%22ן)
- R. Shalom Arush (b. 15 Apr 1952, living) founded Chut Shel Chessed and spreads R. Nachman's teachings "among Jews and non-Jews", stressing faith and joy. — [Wikipedia: Shalom Arush](https://en.wikipedia.org/wiki/Shalom_Arush)
- **Flag:** R. Eliezer Berland (b. 26 Dec 1937, living) is a Breslov-affiliated rosh yeshiva (Shuvu Bonim) and a "convicted sex offender and fraudster". — [Wikipedia: Eliezer Berland](https://en.wikipedia.org/wiki/Eliezer_Berland)

**Polish Hasidism (Ger, Izbica–Radzin, Sochatchov, Slonim, Piaseczno)**
- Ger guards the Sefat Emet text and opposes explanatory editions. — [Hebrew Wikipedia: Sefat Emet](https://he.wikipedia.org/wiki/שפת_אמת_(ספר))
- Chovat HaTalmidim is "a standard textbook in contemporary yeshivot". — [Sefaria index: Chovat HaTalmidim](https://www.sefaria.org/api/v2/raw/index/Chovat_HaTalmidim)
- Slonim: R. Shalom Noach Berezovsky (d. 2000) was Slonimer Rebbe, founded Beit Avraham, and wrote Netivot Shalom (7 vols, 1985–95). — [Hebrew Wikipedia: Berezovsky](https://he.wikipedia.org/wiki/שלום_נח_ברזובסקי); [Hebrew Wikipedia: Netivot Shalom](https://he.wikipedia.org/wiki/נתיבות_שלום)

**Galician and Hungarian Hasidism; Satmar**
- Many study No'am Elimelekh every Shabbat. The "Toldot Aharon" edition of Bnei Yissaschar is considered the corrected text. — [Hebrew Wikipedia: No'am Elimelekh](https://he.wikipedia.org/wiki/נועם_אלימלך); [Hebrew Wikipedia: Bnei Yissaschar](https://he.wikipedia.org/wiki/בני_יששכר)
- Satmar's doctrinal text is VaYoel Moshe (see B3). R. Yoel Teitelbaum (1887–1979) called Zionism heretical and rejected modernity. — [Hebrew Wikipedia: VaYoel Moshe](https://he.wikipedia.org/wiki/ויואל_משה); [Wikipedia: Joel Teitelbaum](https://en.wikipedia.org/wiki/Joel_Teitelbaum)

**Lithuanian ("Litvish") yeshiva world**
- Mussar sessions and the *mashgiach* remain institutions of Lithuanian yeshivot "to this day". Mesillat Yesharim is learned in virtually every yeshiva. — [Hebrew Wikipedia: Mussar movement](https://he.wikipedia.org/wiki/תנועת_המוסר); [Wikipedia: Mesillat Yesharim](https://en.wikipedia.org/wiki/Mesilat_Yesharim); [Wikipedia: Mashgiach ruchani](https://en.wikipedia.org/wiki/Mashgiach_ruchani)
- Michtav MeEliyahu is "widespread in the yeshiva world". Alei Shur is a "musar classic". Emunah u-Bitachon is in the "Am HaSefer" series of 27 foundational books. — [Hebrew Wikipedia: Michtav MeEliyahu](https://he.wikipedia.org/wiki/מכתב_מאליהו); [Wikipedia: Shlomo Wolbe](https://en.wikipedia.org/wiki/Shlomo_Wolbe); [Hebrew Wikipedia: Emunah u-Bitachon](https://he.wikipedia.org/wiki/אמונה_וביטחון_(ספר))
- R. Gershon Edelstein (18 Apr 1923 – 30 May 2023) was rosh yeshiva of Ponevezh, president of the Vaad HaYeshivos and spiritual leader of Degel HaTorah, and was "widely considered to be a Gadol Hador" in the Litvish world. R. Chaim Kanievsky (8 Jan 1928 – 18 Mar 2022), "a leading authority in Haredi Jewish society on legal and ethical practice", was known as the "Gadol HaDor". — [Wikipedia: Gershon Edelstein](https://en.wikipedia.org/wiki/Gershon_Edelstein); [Wikipedia: Chaim Kanievsky](https://en.wikipedia.org/wiki/Chaim_Kanievsky)
- Living leaders: R. Dov Lando (b. 5 Apr 1930) and R. Moshe Hillel Hirsch (b. 26 Oct 1936) are co-roshei yeshiva of Slabodka in Bnei Brak. Lando is a rabbi of Chug Chazon Ish. Hirsch became co-chairman of the Moetzes Gedolei HaTorah in Israel after Edelstein's death. — [Wikipedia: Dov Lando](https://en.wikipedia.org/wiki/Dov_Lando); [Wikipedia: Moshe Hillel Hirsch](https://en.wikipedia.org/wiki/Moshe_Hillel_Hirsch)
- In America, R. Matisyahu Salomon (28 Nov 1937 – 2 Jan 2024) was mashgiach of Beth Medrash Govoha, Lakewood. R. Avigdor Miller (1908–2001) was mashgiach of Chaim Berlin and a Haredi author and lecturer. — [Wikipedia: Matisyahu Salomon](https://en.wikipedia.org/wiki/Matisyahu_Salomon); [Wikipedia: Avigdor Miller](https://en.wikipedia.org/wiki/Avigdor_Miller)

**Religious Zionism (Israel)**
- Har Bracha teaches the Kuzari, Mesillat Yesharim, the Maharal and the Hasidic masters, with Rav Kook as the "central focus". Hesder programmes add Tanakh and Jewish philosophy. — [Yeshivat Har Bracha: About](https://en.yhb.org.il/about-the-yeshiva/); [Har Bracha: post-army program](https://en.yhb.org.il/post-army-program/); [Wikipedia: Hesder](https://en.wikipedia.org/wiki/Hesder)
- Most Zionist yeshivot teach Rav Kook "openly"; the "Yeshivot HaKav" do so more dogmatically. — [Yeshiva.co Q&A](https://www.yeshiva.co/ask/8776)
- Orot is foundational for Religious Zionism, "erroneous" in the eyes of many Haredim, and rare in Haredi yeshiva libraries. — [Hebrew Wikipedia: Orot](https://he.wikipedia.org/wiki/אורות_(ספר))
- R. Haim Drukman (15 Nov 1932 – 25 Dec 2022) was "the most senior spiritual leader of the Religious Zionist community at the time of his death". He was rosh yeshiva of Or Etzion and head of the Center for Bnei Akiva Yeshivot. — [Wikipedia: Haim Drukman](https://en.wikipedia.org/wiki/Haim_Drukman)
- Living figures, all with Wikipedia entries: R. Shlomo Aviner (b. 1943), rosh yeshiva of Ateret Yerushalayim, "considered one of the spiritual leaders of the Religious Zionist" movement; R. Zvi Thau (b. 1938), disciple of R. Tzvi Yehuda Kook and president of Har HaMor; R. Dov Lior (b. 30 Oct 1933), former Chief Rabbi of Kiryat Arba, described as part of "a far-right, nationalist movement"; R. Yaakov Ariel (b. 16 Oct 1937), former chief rabbi of Ramat Gan and a cofounder of Gush Emunim; R. Eliezer Melamed (b. 28 Jun 1961), Har Bracha; R. Yuval Cherlow (b. 1957), Tzohar co-founder; R. Mosheh Lichtenstein (b. 7 Jul 1961), co-rosh yeshiva of Har Etzion; R. Shmuel Eliyahu (b. 29 Nov 1956), Chief Rabbi of Safed; R. Haim Sabato (b. 1952). — [Aviner](https://en.wikipedia.org/wiki/Shlomo_Aviner); [Thau](https://en.wikipedia.org/wiki/Zvi_Thau); [Lior](https://en.wikipedia.org/wiki/Dov_Lior); [Ariel](https://en.wikipedia.org/wiki/Yaakov_Ariel); [Melamed](https://en.wikipedia.org/wiki/Eliezer_Melamed); [Cherlow](https://en.wikipedia.org/wiki/Yuval_Cherlow); [M. Lichtenstein](https://en.wikipedia.org/wiki/Mosheh_Lichtenstein); [Eliyahu](https://en.wikipedia.org/wiki/Shmuel_Eliyahu); [Sabato](https://en.wikipedia.org/wiki/Haim_Sabato)
- Also living: R. Elyakim Levanon (b. 27 Sep 1949), known for a letter urging refusal during the 2005 disengagement; R. Benny Lau (b. 20 Oct 1961), head of the 929 Tanakh project. — [Hebrew Wikipedia: Levanon](https://he.wikipedia.org/wiki/אליקים_לבנון); [Hebrew Wikipedia: Lau](https://he.wikipedia.org/wiki/בנימין_לאו)

**Modern and Centrist Orthodoxy (North America, UK)**
- R. Joseph B. Soloveitchik is described as "the leader of American Jewry who identified with what became known as Modern Orthodoxy". — [Wikipedia: Meir Soloveichik](https://en.wikipedia.org/wiki/Meir_Soloveichik)
- Rabbi Lord Sacks was Chief Rabbi of the United Hebrew Congregations of the Commonwealth (1991–2013). The Haredi Union of Orthodox Hebrew Congregations did not recognise him. — [Wikipedia: Jonathan Sacks](https://en.wikipedia.org/wiki/Jonathan_Sacks,_Baron_Sacks)
- Living figures: R. Hershel Schachter (b. 28 Jul 1941), rosh yeshiva at RIETS and halakhic adviser to the OU; R. Meir Soloveichik (b. 29 Jul 1977); R. Shalom Carmy (b. 1 May 1949), YU, editor emeritus of *Tradition*; R. Moshe Weinberger (b. 1 Jun 1957), a Hasidic rabbi, founding rabbi of Aish Kodesh (Woodmere) and former mashpia at RIETS; R. Marc D. Angel (b. 1945), rabbi emeritus of Shearith Israel. — [Schachter](https://en.wikipedia.org/wiki/Hershel_Schachter); [M. Soloveichik](https://en.wikipedia.org/wiki/Meir_Soloveichik); [Carmy](https://en.wikipedia.org/wiki/Shalom_Carmy); [Weinberger](https://en.wikipedia.org/wiki/Moshe_Weinberger); [Angel](https://en.wikipedia.org/wiki/Marc_D._Angel)

**Sephardi and Mizrahi (Israel)**
- R. Ovadia Yosef (1920 – 7 Oct 2013) was Sephardi Chief Rabbi 1972–83 and founder of Shas. He held that Sephardim in Israel follow R. Yosef Karo's Shulchan Arukh. — [Wikipedia: Ovadia Yosef](https://en.wikipedia.org/wiki/Ovadia_Yosef); [JewishIdeas PDF](https://jewishideas.org/print/pdf/node/3003)
- R. David Yosef (b. 10 Aug 1957) is the Sephardi Chief Rabbi and Rishon LeZion; his *Halacha Berura* is based mainly on his father's rulings. R. Yitzhak Yosef (b. 16 Jan 1952) is former Sephardi Chief Rabbi, rosh yeshiva of Hazon Ovadia, and has joined Moetzet Chachmei HaTorah. — [Wikipedia: David Yosef](https://en.wikipedia.org/wiki/David_Yosef); [Wikipedia: Yitzhak Yosef](https://en.wikipedia.org/wiki/Yitzhak_Yosef)
- R. Meir Mazuz (27 Mar 1945 – 19 Apr 2025) headed Kisse Rachamim and was spiritual leader of the Yachad party. — [Hebrew Wikipedia](https://he.wikipedia.org/wiki/מאיר_מאזוז); [Wikipedia](https://en.wikipedia.org/wiki/Meir_Mazuz)
- R. Chaim David HaLevi's *Kitzur Shulchan Arukh Mekor Chaim* is a main halakha textbook in state-religious schools. — [Hebrew Wikipedia](https://he.wikipedia.org/wiki/חיים_דוד_הלוי)
- Popular-mystical authority: the Baba Sali's grave in Netivot is a shrine. Amulets of the kabbalist R. Yitzhak Kaduri (d. 28 Jan 2006) were distributed to voters before the May 1996 election in exchange for votes. — [Wikipedia: Baba Sali](https://en.wikipedia.org/wiki/Baba_Sali); [Wikipedia: Yitzhak Kaduri](https://en.wikipedia.org/wiki/Yitzhak_Kaduri)

**Kabbalist circles**
- R. Ya'akov Moshe Hillel (living) heads Ahavat Shalom and is "a prolific author and publisher", mostly of kabbalistic works. Ashlag's followers disseminate Kabbalah to the masses. — [Wikipedia: Hillel](https://en.wikipedia.org/wiki/Yaakov_Moshe_Hillel); [Wikipedia: Ashlag](https://en.wikipedia.org/wiki/Yehuda_Ashlag)

#### B. The key debates

**B1. Hasidim vs. Misnagdim**
- In 1772 Vilna excommunicated the Hasidim, and the Gaon "declared war" at Passover 1772. The campaign lasted about three decades and "failed utterly after one stormy generation". R. Chaim of Volozhin later reframed the dispute as a conceptual one. — [YIVO Encyclopedia: Misnagdim](https://encyclopedia.yivo.org/article/9); [Wikipedia: Misnagdim](https://en.wikipedia.org/wiki/Misnagdim); [Assaf, Hasidism: Historical Overview (PDF)](https://www.tau.ac.il/~dassaf/articles/Hasidism,%20Historical%20Overview.pdf)
- Tzava'at HaRivash was the focus of the bans and was burned; the Gra reportedly had it burned in 1796. Toldot Ya'akov Yosef (1780) was printed without approbations and attacked by Misnagdim. — [Hebrew Wikipedia: Tzava'at HaRivash](https://he.wikipedia.org/wiki/צוואת_הריב%22ש); [Hebrew Wikipedia: Toldot Ya'akov Yosef](https://he.wikipedia.org/wiki/תולדות_יעקב_יוסף)
- Nefesh HaChaim (1824) was written as an alternative to Hasidism. Its "Perakim", added in 1837, contain its frontal critique. — [Hebrew Wikipedia: Nefesh HaChaim](https://he.wikipedia.org/wiki/נפש_החיים)
- Crossovers: R. Tzadok HaKohen came from a Misnagdic family and joined Izbica. Within the Lithuanian camp, official editions of the Chazon Ish's Emunah u-Bitachon omit §§28–29, which criticise Mussar. — [Hebrew Wikipedia: R. Tzadok](https://he.wikipedia.org/wiki/צדוק_הכהן_מלובלין); [Hebrew Wikipedia: Emunah u-Bitachon](https://he.wikipedia.org/wiki/אמונה_וביטחון_(ספר))

**B2. Secular study: Torah im Derekh Eretz vs. Torah Umadda vs. Haredi rejection**
- Neo-Orthodoxy, founded by Hirsch and Hildesheimer, built Torah im Derekh Eretz. Hildesheimer is called "a founder of Modern Orthodox Judaism". Hirsch led a separatist Frankfurt community from 1851 and published the journal *Jeschurun*. — [Hebrew Wikipedia: Neo-Orthodoxy](https://he.wikipedia.org/wiki/נאו-אורתודוקסיה_(יהדות)); [Wikipedia: Hildesheimer](https://en.wikipedia.org/wiki/Azriel_Hildesheimer); [Wikipedia: Hirsch](https://en.wikipedia.org/wiki/Samson_Raphael_Hirsch)
- In 1934 R. Shimon Schwab called Hirsch's embrace of general culture a *hora'at sha'ah*, a temporary emergency measure; this became the Haredi reading of Hirsch. After the war, Hirsch's followers dispersed to Religious Zionism, Modern Orthodoxy or the Lithuanian Haredi world. — [Hebrew Wikipedia: Neo-Orthodoxy](https://he.wikipedia.org/wiki/נאו-אורתודוקסיה_(יהדות))
- Lamm's *Torah Umadda* (1990) sets out six models, with Hirsch's the "cultural" one. It is "largely complementary" to Torah im Derekh Eretz, but "does not imply ... coequality" of Torah and madda. Sacks reviewed it, and the Lehrhaus published a 30-year retrospective. — [Wikipedia: Norman Lamm](https://en.wikipedia.org/wiki/Norman_Lamm); [Wikipedia: Torah Umadda](https://en.wikipedia.org/wiki/Torah_Umadda); [Rabbi Sacks archive](https://rabbisacks.org/archive/torah-umadda-the-unwritten-chapter-leylah/); [Lehrhaus](https://thelehrhaus.com/scholarship/torah-u-madda-thirty-years-later/)
- Haredi pole: Satmar "rejected modernity". The Chazon Ish secured the Israeli military exemption for yeshiva students. — [Wikipedia: Joel Teitelbaum](https://en.wikipedia.org/wiki/Joel_Teitelbaum); [Wikipedia: Chazon Ish](https://en.wikipedia.org/wiki/Avrohom_Yeshaya_Karelitz)

**B3. Religious Zionism vs. Haredi non-Zionism vs. Satmar anti-Zionism**
- Precursors and founders: Kalischer and Alkalai, religious proto-Zionists; Reines, who founded Mizrachi. — [Wikipedia: Kalischer](https://en.wikipedia.org/wiki/Zvi_Hirsch_Kalischer); [Wikipedia: Alkalai](https://en.wikipedia.org/wiki/Judah_Alkalai); [Wikipedia: Reines](https://en.wikipedia.org/wiki/Yitzchak_Yaacov_Reines)
- Kookian line: Orot is foundational and R. Tzvi Yehuda Kook's teachings shaped Gush Emunim. — [Hebrew Wikipedia: Orot](https://he.wikipedia.org/wiki/אורות_(ספר)); [Wikipedia: Zvi Yehuda Kook](https://en.wikipedia.org/wiki/Zvi_Yehuda_Kook)
- Soloveitchik's *Kol Dodi Dofek* (1956) contrasts a covenant of fate with a covenant of destiny and is "a classic of religious Zionist philosophy". — [Hebrew Wikipedia: Kol Dodi Dofek](https://he.wikipedia.org/wiki/קול_דודי_דופק); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Kol_Dodi_Dofek)
- Haredi non-Zionism:
  - The Chazon Ish opposed Zionism. — [Wikipedia: Chazon Ish](https://en.wikipedia.org/wiki/Avrohom_Yeshaya_Karelitz)
  - Wasserman's *Ikveta di-Meshicha* ¶4 holds that the *erev rav* will lead the people in the pre-messianic era. — [Hebrew Wikipedia: Ikveta di-Meshicha](https://he.wikipedia.org/wiki/עקבתא_דמשיחא)
  - The Sochatchover (Shem MiShmuel) was hostile to Zionism, including Mizrachi. — [Hebrew Wikipedia: Shmuel Bornsztain](https://he.wikipedia.org/wiki/שמואל_בורנשטיין)
  - R. Tzvi Yehuda Kook opposed calling the Chazon Ish *gadol hador*. — [Hebrew Wikipedia: Da'at Torah](https://he.wikipedia.org/wiki/דעת_תורה)
- Satmar anti-Zionism:
  - VaYoel Moshe argues that support for Zionism violates two prohibitions. Satmar and Neturei Karta treat the Three Oaths as binding law. — [Hebrew Wikipedia: VaYoel Moshe](https://he.wikipedia.org/wiki/ויואל_משה)
  - The first modern anti-Zionist use of the Oaths came from the Rashab of Lubavitch and the Munkatcher; Teitelbaum made them the cornerstone of his doctrine. — [Hebrew Wikipedia: Three Oaths](https://he.wikipedia.org/wiki/שלוש_השבועות)
- Wartime shift: R. Yissachar Shlomo Teichtal moved from anti-Zionism to Religious Zionism (*Em HaBanim Semechah*, Budapest 1943). — [Wikipedia: Holocaust theology](https://en.wikipedia.org/wiki/Holocaust_theology); [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Em_HaBanim_Semecha)
- Hutner was influenced by Rav Kook, but later editions of *Torat HaNazir* (1932) dropped its approbations, Rav Kook's among them. — [Hebrew Wikipedia: Hutner](https://he.wikipedia.org/wiki/יצחק_הוטנר)
- Territory: R. Ovadia Yosef ruled that *pikuach nefesh* permits territorial concessions, and Chief Rabbi Goren disagreed. A 2003 reversal is claimed only by a partisan source and is unconfirmed. — [JTA archive](https://www.jta.org/archive/rabbis-at-odds-over-withdrawal); [JTA archive](https://www.jta.org/archive/orthodox-split-on-land-for-peace-leads-to-anti-haredi-campaign); [W&M journal PDF](https://journal.libraries.wm.edu/jtr/article/download/173/162/196); [Jewish Press (partisan)](https://jewishpress.com/letter-reveals-rav-ovadia-reversed-land-for-peace-ruling-in-2003/)

**B4. Holocaust theology**
- *VaYoel Moshe* treats the Holocaust as punishment for Zionism. *Esh Kodesh*, the Warsaw Ghetto sermons, offers a theology of suffering from within. Teichtal turned towards rebuilding the Land. Berkovits invokes *hester panim*, God's hiding of His face. — [Wikipedia: Holocaust theology](https://en.wikipedia.org/wiki/Holocaust_theology)
- Berkovits's *With God in Hell* (1979) and *Crisis and Faith* are on Sefaria. Kol Dodi Dofek opens with a section on "The Righteous Suffer". — [Sefaria TOC](https://www.sefaria.org/api/index); [Sefaria index: Kol Dodi Dofek](https://www.sefaria.org/api/v2/raw/index/Kol_Dodi_Dofek)
- The Slonimer's Holocaust booklet from Netivot Shalom appeared in English in 2000. The Esh Kodesh manuscript is held in the Ringelblum Archive; the critical edition appeared in 2017. — [Hebrew Wikipedia: Netivot Shalom](https://he.wikipedia.org/wiki/נתיבות_שלום); [Hebrew Wikipedia: Esh Kodesh](https://he.wikipedia.org/wiki/אש_קודש)

**B5. Torah and science: the Slifkin affair (2004–05)**
- Three of Natan Slifkin's books were banned. A retraction was demanded on 21 Sep 2004, and the ban was published in *Yated Ne'eman* in January 2005. The charges concerned the age of the universe, the six days of creation, evolution, and the scientific knowledge of the Sages. R. Aryeh Carmell defended him. *The Challenge of Creation* (2006) carries a foreword by R. Tzvi Hersh Weinreb. — [Jewish Press (insider account)](https://jewishpress.com/indepth/front-page/the-slifkin-torah-science-controversy-an-admittedly-biased-insiders-perspective/2006/08/16); [Wikipedia: Natan Slifkin](https://en.wikipedia.org/wiki/Natan_Slifkin); [Slifkin's controversy page](https://www.zootorah.com/controversy/default.html)
- The 2005 signatories included R. Y. S. Elyashiv, R. David Feinstein, R. A. Y. L. Steinman, R. M. Lefkowitz, R. Ch. P. Scheinberg, R. Sh. Auerbach, R. Aharon Feldman, R. Ovadia Yosef and R. M. Sternbuch. Targum Press stopped distributing the books and Yashar Books took them over. — [Hebrew Wikipedia: Slifkin](https://he.wikipedia.org/wiki/נתן_סליפקין)
- The *Forward* attributed the ban to protests driven by lay activists. R. Aharon Feldman wrote a defence of the ban. — [Forward](https://forward.com/news/4164/orthodox-rabbis-launch-book-ban); [Feldman essay (PDF)](https://cyber700.github.io/pdf/R.A.Feldman-On-Slifkin.pdf)

**B6. Da'at Torah**
- Da'at Torah became doctrine with the rise of Agudat Yisrael. — [Hebrew Wikipedia: Da'at Torah](https://he.wikipedia.org/wiki/דעת_תורה)
- Lawrence Kaplan (in *Rabbinic Authority and Personal Autonomy*, ed. Sokol) argues that the doctrine is modern, building on Bacon and Piekarz, and analyses it as charismatic authority. — [Tradition PDF](https://traditiononline.org/wp-content/uploads/2019/06/Rabbinic-Authority-and.pdf); [Seforim Blog](https://seforimblog.com/?p=559)
- Yitzchak Blau (2015) notes that no community practises an absolute version of the doctrine. A *Harvard Theological Review* article treats da'at Torah as a case study in Jewish political theology. — [Blau, "Da'as Torah Revisited", Tradition 48:2 (PDF)](https://etzion.org.il/sites/default/files/2021-03/Daas%20Torah%20Revisited-Yitzchak%20Blau-Tradition-Summer2015-48.2.pdf); [HTR](https://www.cambridge.org/core/journals/harvard-theological-review/article/jewish-political-theology-the-doctrine-of-daat-torah-as-a-case-study/17EDA9439DD872A318B39D89B9EAFF91)

**B7. Women's Torah study: Sarah Schenirer and Bais Yaakov**
- Sarah Schenirer (1883–1935) founded her school in Kraków in 1917, and it became the model for Agudah's Bais Yaakov network. Reported enrolment by 1935: more than 30,000 students in over 200 schools. — [Wikipedia: Sarah Schenirer](https://en.wikipedia.org/wiki/Sarah_Schenirer); [Wikipedia: Bais Yaakov](https://en.wikipedia.org/wiki/Bais_Yaakov); [Bais Yaakov Project timeline (U. Toronto)](https://thebaisyaakovproject.religion.utoronto.ca/timeline-sarah-schenirer-and-interwar-bais-yaakov/)
- Accounts of rabbinic approval conflict. The Lehrhaus dates the Chafetz Chaim's supporting letter to 1933, long after the founding. Mosaic describes his endorsement as a wish for "blessing and success". The Belzer Rebbe approved on condition that Hebrew not be taught. — [Lehrhaus: myths and facts](https://thelehrhaus.com/scholarship/sarah-schenirer-and-innovative-change-the-myths-and-facts/); [Mosaic](https://mosaicmagazine.com/picks/2017/08/the-real-story-of-how-orthodox-education-for-girls-came-to-eastern-europe/)
- Berkovits's *Jewish Women in Time and Torah* is on Sefaria. — [Sefaria TOC](https://www.sefaria.org/api/index)

**B8. Attitudes to non-Jews and to secular Jews**
- Kedushat Levi is known for advocacy (*sanegoria*) of Israel's merit. — [Hebrew Wikipedia: Kedushat Levi](https://he.wikipedia.org/wiki/קדושת_לוי)
- Benamozegh's *Israel and Humanity* argues for the unity of humankind on universalist Jewish foundations. — [Wikipedia: Benamozegh](https://en.wikipedia.org/wiki/Elijah_Benamozegh)
- Uziel's *Hegyonei Uziel* has a gate on "the believer and the free-thinker in the nation's revival". Kol Dodi Dofek's "covenant of fate" binds all Jews. — [Sefaria index: Hegyonei Uziel](https://www.sefaria.org/api/v2/raw/index/Hegyonei_Uziel); [Hebrew Wikipedia: Kol Dodi Dofek](https://he.wikipedia.org/wiki/קול_דודי_דופק)
- In contrast, Wasserman identified Zionist leaders with the *erev rav*, and Satmar calls Zionism heresy. — [Hebrew Wikipedia: Ikveta di-Meshicha](https://he.wikipedia.org/wiki/עקבתא_דמשיחא); [Wikipedia: Teitelbaum](https://en.wikipedia.org/wiki/Joel_Teitelbaum)
- Contemporary flashpoints: some of R. Shmuel Eliyahu's statements about Arabs and Palestinians "have been construed as being discriminatory". R. Dov Lior is described as part of a far-right movement. R. Yitz Greenberg promotes Christian–Jewish reconciliation. R. Shalom Arush teaches R. Nachman to non-Jews as well. — [Wikipedia: Shmuel Eliyahu](https://en.wikipedia.org/wiki/Shmuel_Eliyahu); [Wikipedia: Dov Lior](https://en.wikipedia.org/wiki/Dov_Lior); [Wikipedia: Irving Greenberg](https://en.wikipedia.org/wiki/Irving_Greenberg); [Wikipedia: Shalom Arush](https://en.wikipedia.org/wiki/Shalom_Arush)
- Zvi Zohar argues that modern Middle Eastern rabbis answered modernity neither with "the New is forbidden by Torah" nor with Reform, and asks whether recent Sephardi rulings have moved "from moderation and inclusion to extremism and separatism". — [Jewish Book Council](https://www.jewishbookcouncil.org:443/book/rabbinic-creativity-in-the-modern-middle-east); [Hartman Institute](https://www.hartman.org.il/sephardic-halachic-rulings-from-moderation-and-inclusion-to-extremism-and-separatism/)

**B9. Messianism (including Chabad)**
- Chabad: messianic tension dates to the Rashab (1893) and the Rayatz's 1940 slogan. Messianist belief in the Rebbe became publicly known in the 1980s. — [Hebrew Wikipedia: Chabad messianism controversy](https://he.wikipedia.org/wiki/פולמוס_המשיחיות_בחב%22ד)
- David Berger's *The Rebbe, the Messiah, and the Scandal of Orthodox Indifference* (Littman 2001; 2008 edition; Hebrew, Urim 2005) urged Orthodox Jews not to treat messianists as normal partners, for example in a shared minyan. It followed an RCA resolution and drew a rebuttal by Chaim Rapoport and a critique by David Singer in *First Things*. — [Wikipedia (book)](https://en.wikipedia.org/wiki/The_Rebbe,_the_Messiah,_and_the_Scandal_of_Orthodox_Indifference); [First Things](https://firstthings.com/the-rebbe-the-messiah-and-the-heresy-hunter/)
- Other strands:
  - Activist-redemptive: Kookian, via Gush Emunim. — [Wikipedia: Zvi Yehuda Kook](https://en.wikipedia.org/wiki/Zvi_Yehuda_Kook)
  - *Kol HaTor* ascribes messianic activism to the Gra's circle, though its authenticity is disputed. — [Sefaria index: Kol HaTor](https://www.sefaria.org/api/v2/raw/index/Kol_HaTor)
  - The Chafetz Chaim's *Ma'amar Tzipita LeYeshuah*. — [Sefaria TOC](https://www.sefaria.org/api/index)
  - Wasserman's *Ikveta di-Meshicha*. — [Hebrew Wikipedia: Ikveta di-Meshicha](https://he.wikipedia.org/wiki/עקבתא_דמשיחא)
  - Satmar's passive messianism, based on the Three Oaths. — [Hebrew Wikipedia: Three Oaths](https://he.wikipedia.org/wiki/שלוש_השבועות)

**B10. Core curricula by community**
- **Chabad:** daily Chitas, with the Tanya on an annual cycle. — [Chabad.org](https://www.chabad.org/library/article_cdo/aid/6031317/jewish/What-Is-Chitas-The-Daily-Study-Program.htm)
- **Breslov:** a daily page of Likutei Moharan since 1997. — [Hebrew Wikipedia](https://he.wikipedia.org/wiki/ליקוטי_מוהר%22ן)
- **Galician Hasidim:** No'am Elimelekh weekly on Shabbat. — [Hebrew Wikipedia](https://he.wikipedia.org/wiki/נועם_אלימלך)
- **Novardok:** Madregat HaAdam booklets studied month by month. — [Hebrew Wikipedia](https://he.wikipedia.org/wiki/מדרגת_האדם)
- **Lithuanian yeshivot:** fixed mussar periods, Mesillat Yesharim and a mashgiach. R. Dessler became mashgiach of Ponevezh in 1947. — [Wikipedia: Musrim](https://en.wikipedia.org/wiki/Musrim); [Wikipedia: Mashgiach ruchani](https://en.wikipedia.org/wiki/Mashgiach_ruchani); [VIN News (Jan 2026)](https://vinnews.com/2026/01/13/the-mashgiach-who-transformed-mussar-remembering-rav-eliyahu-eliezer-dessler-ztl-on-his-yahrtzeit-24-teves/)
- **Hasidic and Lithuanian yeshivot generally:** Chovat HaTalmidim as a standard textbook. — [Sefaria](https://www.sefaria.org/api/v2/raw/index/Chovat_HaTalmidim)
- **Religious Zionist yeshivot:** Kuzari, Mesillat Yesharim, Maharal, Hasidut and Rav Kook. — [Har Bracha](https://en.yhb.org.il/about-the-yeshiva/)
- **State-religious schools:** Mekor Chaim for halakha. — [Hebrew Wikipedia](https://he.wikipedia.org/wiki/חיים_דוד_הלוי)

#### C. Living or deceased as of 5 Dec 2026
"Living" means that neither Wikidata (P570) nor the English or Hebrew Wikipedia text records a death as of the Dec 2026 fetch.

| Person | Community / role | Dates | Status | Sources |
|---|---|---|---|---|
| R. Dov Lando | Lithuanian; Slabodka (Bnei Brak) | b. 5 Apr 1930 | living | [Wikipedia](https://en.wikipedia.org/wiki/Dov_Lando); [Wikidata Q6637865](https://www.wikidata.org/wiki/Q6637865) |
| R. Moshe Hillel Hirsch | Lithuanian; Slabodka; Moetzes co-chair | b. 26 Oct 1936 | living | [Wikipedia](https://en.wikipedia.org/wiki/Moshe_Hillel_Hirsch); [Q6621930](https://www.wikidata.org/wiki/Q6621930) |
| R. Yitzchak Ginsburgh | Chabad-affiliated kabbalist | b. 14 Nov 1944 | living | [Wikipedia](https://en.wikipedia.org/wiki/Yitzchak_Ginsburgh); [Q506750](https://www.wikidata.org/wiki/Q506750) |
| R. Shalom Arush | Breslov | b. 15 Apr 1952 | living | [Wikipedia](https://en.wikipedia.org/wiki/Shalom_Arush); [Q2346933](https://www.wikidata.org/wiki/Q2346933) |
| R. Eliezer Berland | Breslov (convicted; flag) | b. 26 Dec 1937 | living | [Wikipedia](https://en.wikipedia.org/wiki/Eliezer_Berland); [Q2909623](https://www.wikidata.org/wiki/Q2909623) |
| R. Ya'akov Moshe Hillel | Kabbalist, Ahavat Shalom | b. 1945; 29 Aug per en.wiki, 8 Aug per Wikidata (**conflict**) | living | [Wikipedia](https://en.wikipedia.org/wiki/Yaakov_Moshe_Hillel); [Q16131798](https://www.wikidata.org/wiki/Q16131798) |
| R. David Yosef | Sephardi Chief Rabbi | b. 10 Aug 1957 | living | [Wikipedia](https://en.wikipedia.org/wiki/David_Yosef); [Q6802367](https://www.wikidata.org/wiki/Q6802367) |
| R. Yitzhak Yosef | Former Sephardi Chief Rabbi | b. 16 Jan 1952 | living | [Wikipedia](https://en.wikipedia.org/wiki/Yitzhak_Yosef); [Q8053935](https://www.wikidata.org/wiki/Q8053935) |
| R. Zvi Thau | Religious Zionist; Har HaMor | b. 1938 | living | [Wikipedia](https://en.wikipedia.org/wiki/Zvi_Thau); [Q15303121](https://www.wikidata.org/wiki/Q15303121) |
| R. Dov Lior | Religious Zionist; Kiryat Arba | b. 30 Oct 1933 | living | [Wikipedia](https://en.wikipedia.org/wiki/Dov_Lior); [Q2920394](https://www.wikidata.org/wiki/Q2920394) |
| R. Shlomo Aviner | Religious Zionist; Ateret Yerushalayim | b. 1943 | living | [Wikipedia](https://en.wikipedia.org/wiki/Shlomo_Aviner); [Q1926898](https://www.wikidata.org/wiki/Q1926898) |
| R. Yaakov Ariel | Religious Zionist; Ramat Gan | b. 16 Oct 1937 | living | [Wikipedia](https://en.wikipedia.org/wiki/Yaakov_Ariel); [Q2910004](https://www.wikidata.org/wiki/Q2910004) |
| R. Eliezer Melamed | Religious Zionist; Har Bracha | b. 28 Jun 1961 | living | [Wikipedia](https://en.wikipedia.org/wiki/Eliezer_Melamed); [Q6042202](https://www.wikidata.org/wiki/Q6042202) |
| R. Yuval Cherlow | Religious Zionist; Tzohar | b. 1957 | living | [Wikipedia](https://en.wikipedia.org/wiki/Yuval_Cherlow); [Q3883302](https://www.wikidata.org/wiki/Q3883302) |
| R. Haim Sabato | Religious Zionist; author | b. 1952 | living | [Wikipedia](https://en.wikipedia.org/wiki/Haim_Sabato); [Q2910481](https://www.wikidata.org/wiki/Q2910481) |
| R. Mosheh Lichtenstein | Religious Zionist; Har Etzion | b. 7 Jul 1961 | living | [Wikipedia](https://en.wikipedia.org/wiki/Mosheh_Lichtenstein); [Q6817563](https://www.wikidata.org/wiki/Q6817563) |
| R. Shmuel Eliyahu | Religious Zionist; Chief Rabbi of Safed | b. 29 Nov 1956 | living | [Wikipedia](https://en.wikipedia.org/wiki/Shmuel_Eliyahu); [Q2909936](https://www.wikidata.org/wiki/Q2909936) |
| R. Elyakim Levanon | Religious Zionist | b. 27 Sep 1949 | living | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/אליקים_לבנון) |
| R. Benny Lau | Religious Zionist; 929 | b. 20 Oct 1961 | living | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/בנימין_לאו) |
| R. Hershel Schachter | Modern Orthodox; RIETS | b. 28 Jul 1941 | living | [Wikipedia](https://en.wikipedia.org/wiki/Hershel_Schachter); [Q5744464](https://www.wikidata.org/wiki/Q5744464) |
| R. Meir Soloveichik | Modern Orthodox | b. 29 Jul 1977 | living | [Wikipedia](https://en.wikipedia.org/wiki/Meir_Soloveichik); [Q6810263](https://www.wikidata.org/wiki/Q6810263) |
| R. Shalom Carmy | Modern Orthodox; YU / *Tradition* | b. 1 May 1949 | living | [Wikipedia](https://en.wikipedia.org/wiki/Shalom_Carmy); [Q7487305](https://www.wikidata.org/wiki/Q7487305) |
| R. Moshe Weinberger | Neo-Hasidic; Aish Kodesh | b. 1 Jun 1957 | living | [Wikipedia](https://en.wikipedia.org/wiki/Moshe_Weinberger); [Q6916180](https://www.wikidata.org/wiki/Q6916180) |
| R. Marc D. Angel | Sephardi Modern Orthodox (NY) | b. 1 Jul 1945 | living | [Wikipedia](https://en.wikipedia.org/wiki/Marc_D._Angel); [Q2474631](https://www.wikidata.org/wiki/Q2474631) |
| R. Irving (Yitz) Greenberg | Liberal Modern Orthodox (margins) | b. 16 May 1933 | living | [Wikipedia](https://en.wikipedia.org/wiki/Irving_Greenberg); [Q3802160](https://www.wikidata.org/wiki/Q3802160) |
| R. Natan Slifkin | Rationalist Modern Orthodox | b. 25 Jun 1975 | living | [Wikipedia](https://en.wikipedia.org/wiki/Natan_Slifkin); [Q2976476](https://www.wikidata.org/wiki/Q2976476) |
| R. Meir Mazuz | Sephardi; Kisse Rachamim | 27 Mar 1945 – 19 Apr 2025 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Meir_Mazuz); [Q12408762](https://www.wikidata.org/wiki/Q12408762) |
| R. Matisyahu Salomon | Lakewood mashgiach | 28 Nov 1937 – 2 Jan 2024 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Matisyahu_Salomon); [Q6787611](https://www.wikidata.org/wiki/Q6787611) |
| R. Gershon Edelstein | Lithuanian; Ponevezh | 18 Apr 1923 – 30 May 2023 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Gershon_Edelstein); [Q12405003](https://www.wikidata.org/wiki/Q12405003) |
| Rebbetzin Bruria David | Editor of Pachad Yitzchak | d. April 2023 | deceased | [Hebrew Wikipedia: Hutner](https://he.wikipedia.org/wiki/יצחק_הוטנר) |
| R. Haim Drukman | Religious Zionist | 15 Nov 1932 – 25 Dec 2022 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Haim_Drukman); [Q2915616](https://www.wikidata.org/wiki/Q2915616) |
| R. Chaim Kanievsky | Lithuanian | 8 Jan 1928 – 18 Mar 2022 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Chaim_Kanievsky); [Q2760338](https://www.wikidata.org/wiki/Q2760338) |
| R. Yoel Kahn | Chabad | 14 Feb 1930 – 15 Jul 2021 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Yoel_Kahn); [Q2070174](https://www.wikidata.org/wiki/Q2070174) |
| Rabbi Lord Jonathan Sacks | UK Modern Orthodox | 8 Mar 1948 – 7 Nov 2020 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Jonathan_Sacks,_Baron_Sacks); [Q336766](https://www.wikidata.org/wiki/Q336766) |
| R. Adin Steinsaltz | Chabad; Talmud translator | 11 Jul 1937 – 7 Aug 2020 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Adin_Steinsaltz); [Q357304](https://www.wikidata.org/wiki/Q357304) |
| R. Norman Lamm | Modern Orthodox; YU | 19 Dec 1927 – 31 May 2020 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Norman_Lamm); [Q3878469](https://www.wikidata.org/wiki/Q3878469) |
| R. Aharon Lichtenstein | Har Etzion | 1933 (23 May or 23 Apr per Wikidata) – 20 Apr 2015 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Aharon_Lichtenstein); [Q2910768](https://www.wikidata.org/wiki/Q2910768) |
| R. Ovadia Yosef | Sephardi | 23/24 Sep 1920 – 7 Oct 2013 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Ovadia_Yosef); [Q467172](https://www.wikidata.org/wiki/Q467172) |
| R. David Hartman | Hartman Institute | 11 Sep 1931 – 10 Feb 2013 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/David_Hartman_(rabbi)); [Q4423223](https://www.wikidata.org/wiki/Q4423223) |
| R. Yehuda Amital | Har Etzion | 31 Oct 1924 – 9 Jul 2010 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Yehuda_Amital); [Q1686577](https://www.wikidata.org/wiki/Q1686577) |
| R. Shagar (S. G. Rosenberg) | Religious Zionist, postmodern | 13 Nov 1949 – 11 Jun 2007 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Shimon_Gershon_Rosenberg); [Q16130557](https://www.wikidata.org/wiki/Q16130557) |
| R. Yitzhak Kaduri | Kabbalist | c. 1898 – 28 Jan 2006 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Yitzhak_Kaduri); [Q733669](https://www.wikidata.org/wiki/Q733669) |
| R. Shlomo Wolbe | Lithuanian mussar | 1914 – 25 Apr 2005 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Shlomo_Wolbe); [Q4404848](https://www.wikidata.org/wiki/Q4404848) |
| R. Avigdor Miller | American Haredi | 28 Aug 1908 – 20 Apr 2001 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Avigdor_Miller); [Q2899276](https://www.wikidata.org/wiki/Q2899276) |
| R. Yosef Qafih | Yemenite | 27 Nov 1917 – 21 Jul 2000 | deceased | [Wikipedia](https://en.wikipedia.org/wiki/Yosef_Qafih); [Q2911194](https://www.wikidata.org/wiki/Q2911194) |
| R. Shalom Noach Berezovsky | Slonim | 1911 – 2000 | deceased | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/שלום_נח_ברזובסקי) |

**Wikidata IDs of earlier thinkers (all deceased), for disambiguation:**

*Chassidut*
- Baal Shem Tov [Q319062](https://www.wikidata.org/wiki/Q319062): b. 1698 or 1700 (Wikidata gives both).
- Dov Ber of Mezeritch [Q1253011](https://www.wikidata.org/wiki/Q1253011)
- Jacob Joseph of Polonne [Q1391447](https://www.wikidata.org/wiki/Q1391447)
- Moshe Chaim Ephraim of Sudilkov [Q2904099](https://www.wikidata.org/wiki/Q2904099)
- Elimelech of Lizhensk [Q1329488](https://www.wikidata.org/wiki/Q1329488)
- Levi Yitzchok of Berditchev [Q1821872](https://www.wikidata.org/wiki/Q1821872)
- Shneur Zalman of Liadi [Q547033](https://www.wikidata.org/wiki/Q547033)
- Nachman of Breslov [Q467182](https://www.wikidata.org/wiki/Q467182)
- Nathan of Breslov [Q2777592](https://www.wikidata.org/wiki/Q2777592)
- Tzvi Elimelech Spira of Dinov [Q7220699](https://www.wikidata.org/wiki/Q7220699): b. 1783 or 1785.
- Mordechai Yosef Leiner [Q2908610](https://www.wikidata.org/wiki/Q2908610): b. 1801 or 1802.
- Yehudah Aryeh Leib Alter [Q2891454](https://www.wikidata.org/wiki/Q2891454)
- Shmuel Bornsztain [Q7499640](https://www.wikidata.org/wiki/Q7499640): no dates in Wikidata.
- Kalonymus Kalman Shapira [Q2891467](https://www.wikidata.org/wiki/Q2891467)
- Joel Teitelbaum [Q661697](https://www.wikidata.org/wiki/Q661697)
- Menachem Mendel Schneerson [Q381397](https://www.wikidata.org/wiki/Q381397)

*Lithuanian and Mussar*
- Vilna Gaon [Q279359](https://www.wikidata.org/wiki/Q279359)
- Chaim of Volozhin [Q1059243](https://www.wikidata.org/wiki/Q1059243)
- Israel Salanter [Q1674629](https://www.wikidata.org/wiki/Q1674629): b. 3 Nov 1810 per Wikidata.
- Simcha Zissel Ziv [Q5501221](https://www.wikidata.org/wiki/Q5501221)
- Nosson Tzvi Finkel [Q2091430](https://www.wikidata.org/wiki/Q2091430)
- Yosef Yozel Horwitz [Q8055909](https://www.wikidata.org/wiki/Q8055909)
- Yeruchom Levovitz [Q8052682](https://www.wikidata.org/wiki/Q8052682): b. 1873 per Wikidata.
- Yechezkel Levenstein [Q8051042](https://www.wikidata.org/wiki/Q8051042)
- Yisrael Meir Kagan [Q733140](https://www.wikidata.org/wiki/Q733140)
- Chazon Ish [Q543442](https://www.wikidata.org/wiki/Q543442)
- Elchonon Wasserman [Q2737824](https://www.wikidata.org/wiki/Q2737824)
- Yitzchak Hutner [Q2903515](https://www.wikidata.org/wiki/Q2903515)
- Eliyahu Eliezer Dessler [Q1331113](https://www.wikidata.org/wiki/Q1331113)
- Aharon Kotler [Q2920505](https://www.wikidata.org/wiki/Q2920505): b. 1891 or 1892.
- Chaim Shmuelevitz [Q2899295](https://www.wikidata.org/wiki/Q2899295)

*German Orthodoxy*
- S. R. Hirsch [Q76985](https://www.wikidata.org/wiki/Q76985)
- Azriel Hildesheimer [Q384859](https://www.wikidata.org/wiki/Q384859): d. 12 Jun, 12 Jul or 20 Jul 1899 (Wikidata gives all three).

*Religious Zionism*
- Kalischer [Q244522](https://www.wikidata.org/wiki/Q244522)
- Alkalai [Q651247](https://www.wikidata.org/wiki/Q651247)
- Reines [Q941726](https://www.wikidata.org/wiki/Q941726)
- A. I. Kook [Q330110](https://www.wikidata.org/wiki/Q330110)
- Z. Y. Kook [Q2704231](https://www.wikidata.org/wiki/Q2704231)
- The Nazir [Q2910274](https://www.wikidata.org/wiki/Q2910274)
- Charlap [Q15303124](https://www.wikidata.org/wiki/Q15303124)

*North American Orthodoxy*
- Soloveitchik [Q374965](https://www.wikidata.org/wiki/Q374965)
- Berkovits [Q656901](https://www.wikidata.org/wiki/Q656901)
- Aryeh Kaplan [Q711917](https://www.wikidata.org/wiki/Q711917)

*Sephardi, Mizrahi and Italian*
- Yosef Hayyim [Q775996](https://www.wikidata.org/wiki/Q775996): b. 1833 per Wikidata vs 1835 per Wikipedia.
- Benamozegh [Q783344](https://www.wikidata.org/wiki/Q783344): d. 2 Feb 1900 per Wikidata vs 6 Feb per Wikipedia.
- Uziel [Q12071865](https://www.wikidata.org/wiki/Q12071865): d. 4 Sep 1953; Wikidata also has "1954".
- Messas [Q12408015](https://www.wikidata.org/wiki/Q12408015)
- Baba Sali [Q797542](https://www.wikidata.org/wiki/Q797542)
- Yaakov Abuhatzeira [Q2919022](https://www.wikidata.org/wiki/Q2919022)
- Yihya Qafih [Q8053978](https://www.wikidata.org/wiki/Q8053978)
- Shalom Sharabi [Q1977067](https://www.wikidata.org/wiki/Q1977067)

*Kabbalah*
- Ashlag [Q212589](https://www.wikidata.org/wiki/Q212589): Wikidata birth values range from 1880 to 1886; d. 6 or 7 Oct 1954.
- Shlomo Elyashiv [Q2239932](https://www.wikidata.org/wiki/Q2239932)

*Women's education*
- Sarah Schenirer [Q2317914](https://www.wikidata.org/wiki/Q2317914)

### Inferences
- **Position matrix.** This is a synthesis of the findings above; "n/r" means not researched.

| Community | Zionism and the State | Secular study | Locus of authority |
|---|---|---|---|
| Satmar | Anti-Zionist; Three Oaths binding; Holocaust as punishment for Zionism | Rejects modernity | The Rebbe; VaYoel Moshe as doctrine |
| Other Hasidic courts | Varies: the Sochatchover was hostile even to Mizrachi; Teichtal shifted to Zionism | n/r | The dynastic rebbe and the dynasty's books |
| Chabad | n/r (beyond messianism) | n/r | The Rebbe's corpus (Chitas, Likkutei Sichot); messianist dispute |
| Lithuanian Haredi | Non-Zionist (Chazon Ish; Wasserman's *erev rav*) | Torah-study priority (draft exemption); Hirsch read as *hora'at sha'ah* | Gedolim and the Moetzes; da'at Torah tied to Agudah |
| Religious Zionist | The State has religious meaning (Orot; Gush Emunim) | Integrated (hesder; Tanakh and philosophy) | Roshei yeshiva; no single gadol |
| Modern Orthodox (US/UK) | Pro-Zionist (Kol Dodi Dofek) | Torah Umadda | More individual autonomy; da'at Torah not absolute (Blau) |
| Sephardi Haredi | In politics through Shas; R. Ovadia permitted territorial concessions for *pikuach nefesh* | n/r | R. Ovadia's rulings, now his sons'; Shulchan Arukh primacy |

- **Present-day fault lines.** The Hasidic–Misnagdic split is now mostly historical: YIVO says the campaign "failed utterly after one stormy generation". Today's fault lines are Zionism, secular study and authority.
- **Authority ranking for the skill, within each community:** (1) the founder's canonical text (Tanya, Likutei Moharan, Nefesh HaChaim, Orot, Horeb); (2) the classic twentieth-century elaborations (Likkutei Sichot, Michtav MeEliyahu, Alei Shur, Kol Dodi Dofek); (3) living leaders' positions, which change and must be dated.
- **Pre-1960 texts.** A grounded answer should name the community whose view it gives. A text such as Orot can be canonical for one community and rejected by another.

### Gaps
- Living Hasidic rebbes (Ger, Belz, Satmar factions, Vizhnitz, Bobov and others) and their present positions were not researched.
- No primary source was collected on the Israeli Haredi rejection of secular core studies (*limudei liba*), or on Modern Orthodox day-school curricula.
- R. Hutner's Holocaust view was not found.
- Classical Hasidic and Kabbalistic texts on the souls of non-Jews were not verified here (e.g., Tanya, Likkutei Amarim ch. 1–2).
- Later women's-learning institutions (Nishmat, Matan, Stern; Soloveitchik's 1977 Stern Talmud shiur) were not researched.
- Unverified statuses:
  - Zvi Zohar: no Wikipedia page found; his publications are listed at [Bar-Ilan CRIS](https://cris.biu.ac.il/en/publications/sephardic-rabbinic-responses-to-modernity-some-central-characteri/).
  - R. Yehoshua Shapira: no page found.
  - Living Abuchatzeira figures: R. David Chai Abuchatzeira initiated a 2014 edition of R. David Abuchatzeira's works ([Hebrew Wikipedia](https://he.wikipedia.org/wiki/דוד_אבוחצירא)), and an undated INN item reports an attempted stabbing of "Rabbi David Abuchatzeira" ([INN tag page](https://www.israelnationalnews.com/tags/7232)). Baba Baruch was not verified.
- The current state of the Chabad messianist and anti-messianist split was not verified.

## Which commonly quoted modern thinkers fall outside or at the margins of Orthodoxy?

### Takeaway
Four widely quoted thinkers should always be flagged. Heschel taught at the Jewish Theological Seminary. Buber "broke with Jewish custom", and Rosenzweig is described simply as a "German theologian, philosopher, and translator"; both are treated here as outside Orthodoxy. Leibowitz was a practising Orthodox Jew, but his theology and politics were radical and controversial. A second group is Orthodox but contested, and here "margin" depends on who is speaking:
- Rav Kook's Orot is shunned in many Haredi yeshivot.
- Sacks was not recognised by the Haredi UOHC.
- Slifkin's books were banned by Haredi gedolim.
- Berger attacked Chabad messianism as a breach of Orthodox boundaries.
- Hartman, Yitz Greenberg and Shagar sit at the liberal or postmodern edge.
- A few classic texts carry their own flags: Mei HaShiloach for determinism, Kol HaTor for authenticity, and Tzava'at HaRivash for attribution.

### Cited Findings

#### A. Outside Orthodoxy: label as non-Orthodox whenever quoted

| Thinker | Dates; status | Position | Works; Orthodox engagement | Sources |
|---|---|---|---|---|
| Abraham Joshua Heschel | 11 Jan 1907 – 23 Dec 1972; deceased | Polish-born American rabbi, "one of the leading Jewish theologians and philosophers of the 20th century"; professor of Jewish mysticism at the Jewish Theological Seminary of America | The English Wikipedia article on Soloveitchik quotes Heschel's critique of *Halakhic Man* | [Wikipedia: Heschel](https://en.wikipedia.org/wiki/Abraham_Joshua_Heschel); [Wikipedia: Soloveitchik](https://en.wikipedia.org/wiki/Joseph_B._Soloveitchik) |
| Martin Buber | 8 Feb 1878 – 13 Jun 1965; deceased | Austrian-Israeli philosopher of dialogue (I–Thou vs. I–It); "broke with Jewish custom" | *I and Thou* (1923). Orthodox critique: Berkovits, *A Jewish Critique of the Philosophy of Martin Buber* (on Sefaria) | [Wikipedia: Buber](https://en.wikipedia.org/wiki/Martin_Buber); [Sefaria TOC](https://www.sefaria.org/api/index) |
| Franz Rosenzweig | 25 Dec 1886 – 10 Dec 1929; deceased | "German theologian, philosopher, and translator" | (Works not catalogued in this research) | [Wikipedia: Rosenzweig](https://en.wikipedia.org/wiki/Franz_Rosenzweig) |

#### B. Orthodox but at the margins or contested

| Thinker / text | Dates; status | Why flagged | Sources |
|---|---|---|---|
| Yeshayahu Leibowitz | 29 Jan 1903 – 18 Aug 1994; deceased | Described as an "Israeli Orthodox Jewish public intellectual and polymath": professor of biochemistry, organic chemistry and neurophysiology at the Hebrew University, and an editor of the Encyclopaedia Hebraica. Controversial for the "Judeo-Nazi" remark and for advocating separation of religion and state. Sefaria hosts *Talks of Yeshayahu Leibowitz on the Parasha* (Hebrew, 2000; license unknown). | [Wikipedia: Leibowitz](https://en.wikipedia.org/wiki/Yeshayahu_Leibowitz); [Sefaria versions](https://www.sefaria.org/api/texts/versions/Talks_of_Yeshayahu_Leibowitz_on_the_Parasha) |
| David Hartman | 11 Sep 1931 – 10 Feb 2013; deceased | "American-Israeli leader and philosopher of contemporary Judaism"; founder of the Shalom Hartman Institute. Zvi Zohar's critique of recent Sephardi rulings is published by the Institute. | [Wikipedia: Hartman](https://en.wikipedia.org/wiki/David_Hartman_(rabbi)); [Hartman Institute](https://www.hartman.org.il/sephardic-halachic-rulings-from-moderation-and-inclusion-to-extremism-and-separatism/) |
| Irving (Yitz) Greenberg | b. 16 May 1933; living | "Promoter of Christian–Jewish reconciliation". Sefaria credits him, with R. Justin Pines, for an English translation of *Or Yisrael* (Koren, 2020; CC-BY-NC). | [Wikipedia: Greenberg](https://en.wikipedia.org/wiki/Irving_Greenberg); [Sefaria versions: Ohr Yisrael](https://www.sefaria.org/api/texts/versions/Ohr_Yisrael) |
| Natan Slifkin | b. 25 Jun 1975; living | Three books banned by Haredi gedolim in 2004–05 (see B5 under key question 2). Yashar Books took over distribution of his books after Targum Press withdrew; directs the Biblical Museum of Natural History, Beit Shemesh. | [Wikipedia](https://en.wikipedia.org/wiki/Natan_Slifkin); [Hebrew Wikipedia](https://he.wikipedia.org/wiki/נתן_סליפקין) |
| R. Shagar (Shimon Gershon Rosenberg) | 1949–2007; deceased | Religious postmodernist and neo-Hasidic thinker | [Wikipedia](https://en.wikipedia.org/wiki/Shimon_Gershon_Rosenberg) |
| Chabad messianism | — | David Berger argues that messianism about the Rebbe breaches Orthodox boundaries, and urged that messianists not be treated as normal partners (e.g., no shared minyan). Rebutted by Chaim Rapoport; Berger in turn criticised in *First Things* by David Singer. | [Wikipedia (book)](https://en.wikipedia.org/wiki/The_Rebbe,_the_Messiah,_and_the_Scandal_of_Orthodox_Indifference); [First Things](https://firstthings.com/the-rebbe-the-messiah-and-the-heresy-hunter/) |
| R. Eliezer Berland | b. 26 Dec 1937; living | Breslov-affiliated; "convicted sex offender and fraudster" | [Wikipedia](https://en.wikipedia.org/wiki/Eliezer_Berland) |
| Rav Kook's *Orot* (in Haredi eyes) | — | "Erroneous" in the eyes of many Haredim and rare in Haredi yeshiva libraries. Later editions of Hutner's *Torat HaNazir* omitted its approbations, Rav Kook's among them. | [Hebrew Wikipedia: Orot](https://he.wikipedia.org/wiki/אורות_(ספר)); [Hebrew Wikipedia: Hutner](https://he.wikipedia.org/wiki/יצחק_הוטנר) |
| Rabbi Lord Jonathan Sacks | 1948–2020; deceased | As Chief Rabbi, not recognised by the Haredi Union of Orthodox Hebrew Congregations | [Wikipedia](https://en.wikipedia.org/wiki/Jonathan_Sacks,_Baron_Sacks) |
| *Mei HaShiloach* (Izbica) | — | Regarded as "deterministic"; criticised by Kotzk, by conservative Galician courts and by Misnagdim | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/מי_השלוח) |
| *Kol HaTor* | Printed 1968 | Its attribution of messianic-activist views to the Gra's circle is disputed | [Sefaria index](https://www.sefaria.org/api/v2/raw/index/Kol_HaTor) |
| *Tzava'at HaRivash* | Printed 1793 | Only 16 of 144 sections are attributed to the BeSHT; burned during the bans | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/צוואת_הריב%22ש) |
| Benamozegh's *Em LaMikra* | Livorno 1862–63 | Used philology, archaeology and history; "elicited controversy" | [Wikipedia: Benamozegh](https://en.wikipedia.org/wiki/Elijah_Benamozegh) |
| Chazon Ish, *Emunah u-Bitachon* §§28–29 | — | Criticism of the Mussar movement, omitted from official editions | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/אמונה_וביטחון_(ספר)) |

### Inferences
- **Margin is relative to the community.** Kook is canonical for Religious Zionists and suspect in many Haredi yeshivot. Sacks was the central figure of UK centrist Orthodoxy yet was not recognised by the UOHC. Slifkin was banned by Haredi gedolim but defended by R. Aryeh Carmell and published with a foreword by R. Weinreb. When the skill cites a contested figure, it should name the community that accepts or rejects him rather than call him simply "Orthodox" or "non-Orthodox".
- **Labels for the skill.**
  - Heschel, Buber and Rosenzweig: label as non-Orthodox.
  - Leibowitz: Orthodox in practice but theologically and politically heterodox.
  - None of these four should ever be cited as "the Orthodox view".
  - JTS is the flagship seminary of Conservative Judaism. This is background knowledge, not separately sourced in this research.
- **Edition sensitivity.** Haredi editions sometimes drop material: Hutner's approbations, and §§28–29 of Emunah u-Bitachon. A grounded skill should name the edition when quoting such passages.

### Gaps
- Not catalogued: Heschel's and Rosenzweig's main works (e.g., *God in Search of Man*, *The Star of Redemption*) and their Orthodox reception; Leibowitz's main books.
- Not verified: Yitz Greenberg's theological positions (e.g., the "voluntary covenant") and Hartman's ideological placement beyond founding the Institute.
- Not researched:
  - Levinas, Manitou's colleague in the Paris school.
  - Open Orthodoxy (Yeshivat Chovevei Torah, R. Avi Weiss, Maharat) and the controversy around it.
  - The Conservative and Reconstructionist thinkers who are often quoted, such as Mordecai Kaplan.
- Buber and Rosenzweig are placed outside Orthodoxy following the assignment's framing. No source collected here states their denominational position.

## What translations and digital editions exist, and under what licensing constraints?

### Takeaway
Sefaria is the main open corpus and records a license for each version:
- Most pre-1950 Hebrew printings are public domain, and Sefaria's community translations are CC0.
- Many modern translations are CC-BY, or CC-BY-NC for non-commercial use only. The CC-BY-NC group includes Kehot's Chabad texts, BRI's Breslov translations, Koren/Maggid, OU and Har Bracha.
- Hebrew Wikisource imports are CC-BY-SA.
- A visible minority of versions have an "unknown" license or are machine-generated (labelled "ChatGPT", "OpenAI, 2024" or "Open Torah Ai").

Post-war Haredi classics are not on Sefaria: Michtav MeEliyahu, Pachad Yitzchak, Alei Shur, Likkutei Sichot, Netivot Shalom and VaYoel Moshe. Neither are most of Soloveitchik's essays (Kol Dodi Dofek is the exception), nor Iggerot HaRe'iyah. These remain in copyright under Israel's life-plus-70 rule, or as edited compilations. They can be reached only in print, as free scans on HebrewBooks (whose license terms were not found), or in subscription databases (Otzar HaChochma, Bar-Ilan).

### Cited Findings

#### A. Platforms and their terms
- **Sefaria: license policy**
  - Permitted licenses are Public Domain, CC0, CC-BY, CC-BY-SA and CC-BY-NC. A text with no license notice has unverified copyright status. Licenses are set per version, so the same work can carry several. — [Sefaria Help Center](https://help.sefaria.org/hc/en-us/articles/18490043237148-How-to-Find-and-Understand-Licensing-or-Copyright-Information); [Sefaria Terms](https://www.sefaria.org/terms); [Sefaria developers FAQ](https://developers.sefaria.org/docs/general-faq)
  - Sefaria's guidance to LLMs asks that citations give the reference, the version, and "via Sefaria.org". — [Sefaria llms.txt](https://www.sefaria.org/llms.txt)
  - Sefaria's own digitisation project releases books whose copyright has expired, free and without restrictions. — [Digitized by Sefaria](https://www.sefaria.org/digitized-by-sefaria)
- **Sefaria: what is not hosted.** A check of all 6,677 titles in Sefaria's table of contents (5 Dec 2026) found none of the following:
  - Chassidut: Likkutei Sichot, Netivot Shalom, VaYoel Moshe.
  - Lithuanian and Mussar: Michtav MeEliyahu, Pachad Yitzchak, Alei Shur, Sichot Mussar, Siftei Chaim, Chokhmah u-Mussar, Madregat HaAdam, Da'at Chochmah u-Mussar, Or Yechezkel, Wasserman's Kovetz Ma'amarim / Ikveta di-Meshicha, Emunah u-Bitachon.
  - Kabbalah: Leshem; R. Y. M. Hillel's works.
  - Rav Kook: Iggerot HaRe'iyah.
  - Soloveitchik: *Halakhic Man*, *The Lonely Man of Faith*, *U-Vikkashtem mi-Sham*, *On Repentance*.
  - Others: Lamm's *Torah Umadda*; Benamozegh's *Israel and Humanity*.
  
  Source: [Sefaria TOC API](https://www.sefaria.org/api/index)
- **HebrewBooks.org** was founded to preserve out-of-print (largely American) Hebrew books as free scans. No license or terms-of-reuse policy was found. Leshem Shevo ve-Achlamah is available there. — [RelBib record](https://relbib.de/Record/1003424708/Details); [Ynet](https://www.ynet.co.il/articles/mobile/0,7340,L-4004702,00.html); [Hebrew Wikipedia: Shlomo Elyashiv](https://he.wikipedia.org/wiki/שלמה_אלישיב)
- **Otzar HaChochma** is a subscription scan library, and its size figures conflict. The institutional page gave about 156,000 books (2018); Wikipedia gives 128,200; the individual tier offers about 40,000 books for $499 a year. — [Otzar institutional page](https://otzar.org/institotzarsite.asp); [Otzar individual page](https://www.otzar.org/indivgen.asp); [Wikipedia: Torah database](https://en.wikipedia.org/wiki/Torah_database)
- **Bar-Ilan Responsa Project** covers more than 92,000 responsa plus core halakhic texts, the Zohar, Midrash and the Talmudic Encyclopedia. The competing DBS collection is said to be stronger in Hasidut and Kabbalah. — [Wikipedia: Bar-Ilan Responsa Project](https://en.wikipedia.org/wiki/Bar_Ilan_Responsa_Project); [Forward](https://forward.com/schmooze/128604/a-wikipedia-for-jews/?amp=1)
- **Chabad.org** allows redistribution of its content if unaltered and accompanied by the copyright notice, author credit and a link. The Hebrew site requires prior permission to republish. — [Chabad.org Copyright Policy](https://www.chabad.org/library/article_cdo/aid/77062/jewish/Copyright-Policy.htm)
- **Likkutei Sichot in English**
  - English renderings have appeared since 1979 (Sichos in English; R. Eliyahu Touger). — [Wikipedia: Likutei Sichos](https://en.wikipedia.org/wiki/Likutei_Sichos)
  - Kehot's English vols 1–4 are out of print. — [Kehot store](https://store.kehotonline.com/products.asp?dept=1042)
  - A bilingual "Selections from Likkutei Sichos" series began in 2019. — [Chabad.org: Selections](https://www.chabad.org/therebbe/article_cdo/aid/6444732/jewish/Selections-From-Likkutei-Sichos.htm)
- **Breslov Research Institute (BRI)**
  - Founded in 1979 (Kramer).
  - Published Aryeh Kaplan's translations *Rabbi Nachman's Wisdom* (1973) and *Rabbi Nachman's Stories* (1983).
  - Translated Likutey Moharan in 15 volumes, 1984–2012 (Mykoff and Bergman).
  
  Sources: [Wikipedia: BRI](https://en.wikipedia.org/wiki/Breslov_Research_Institute); [BRI: Likutey Moharan vol. 1](https://books.breslov.org/product/likutey-moharan-volume-1/)
- **ravkooktorah.org** publishes Chanan Morrison's free English adaptations of Rav Kook, also issued as books (*Gold / Silver / Sapphire from the Land of Israel*). — [ravkooktorah.org: About](https://ravkooktorah.org/about/); [ravkooktorah.org: books](https://ravkooktorah.org/mybooks/)

#### B. Sefaria versions and licenses per work (pulled 5 Dec 2026 from the versions API)
"Community" means "Sefaria Community Translation". Each work links to its versions-API record.

| Work | Hebrew (or original) versions | Translations | 
|---|---|---|
| [Keter Shem Tov](https://www.sefaria.org/api/texts/versions/Keter_Shem_Tov) | Zolkiew 1794–95, PD | en Community, CC0 |
| [Tzava'at HaRivash](https://www.sefaria.org/api/texts/versions/Tzava'at_HaRivash) | Warsaw 1913, PD | en "The Way of the Baal Shem Tov" (adapted; neirot.com), CC-BY |
| [Maggid Devarav leYaakov](https://www.sefaria.org/api/texts/versions/Maggid_Devarav_leYaakov) | Koretz 1781, PD | en Community, CC0 |
| [Toldot Yaakov Yosef](https://www.sefaria.org/api/texts/versions/Toldot_Yaakov_Yosef) | Korets 1780, PD; Eichen ed. 2011, CC-BY-NC | en Community, CC0 |
| [Degel Machaneh Ephraim](https://www.sefaria.org/api/texts/versions/Degel_Machaneh_Ephraim) | Korets 1810, PD | en Community, CC0 |
| [Noam Elimelekh](https://www.sefaria.org/api/texts/versions/Noam_Elimelekh) | Lvov 1788 (via he.wikisource), PD | en Community, CC0 |
| [Kedushat Levi](https://www.sefaria.org/api/texts/versions/Kedushat_Levi) | Munkatch 1939, PD | en Eliyahu Munk (Urim), CC-BY; en Community, CC0 |
| [Me'or Einayim](https://www.sefaria.org/api/texts/versions/Me'or_Einayim) | PD | en Community, CC0; en "ChatGPT" (machine), license unknown |
| [Tanya](https://www.sefaria.org/api/texts/versions/Tanya) | Kehot Publication Society, CC-BY-NC | en Kehot, CC-BY-NC; en Community, CC0; Steinsaltz Center version, license unknown |
| [Likkutei Torah](https://www.sefaria.org/api/texts/versions/Likkutei_Torah) | Kehot, CC-BY-NC | en "Open Torah Ai" (machine), license unknown |
| [Torah Ohr](https://www.sefaria.org/api/texts/versions/Torah_Ohr) / [Derekh Mitzvotekha](https://www.sefaria.org/api/texts/versions/Derekh_Mitzvotekha) | Kehot, CC-BY-NC | — |
| [Likutei Moharan](https://www.sefaria.org/api/texts/versions/Likutei_Moharan) | Wikisource / rabenubook / Or HaGanuz, PD; manuscripts MS1–6, CC-BY | en BRI (Moshe Mykoff, vols 1–15), CC-BY-NC; en Wikisource, CC-BY-SA; en Community, CC0 |
| [Sippurei Maasiyot](https://www.sefaria.org/api/texts/versions/Sippurei_Maasiyot) | PD | en Wikisource "Tales of Rabbi Nachman", CC-BY-SA; en Community, CC0 |
| [Sichot HaRan](https://www.sefaria.org/api/texts/versions/Sichot_HaRan) | — | en Kaplan, "Rabbi Nachman's Wisdom" (BRI), CC-BY-NC |
| [Likutei Halakhot](https://www.sefaria.org/api/texts/versions/Likutei_Halakhot) | BRI 2019, CC-BY-NC | en BRI 2019, CC-BY-NC |
| [Bnei Yissaschar](https://www.sefaria.org/api/texts/versions/Bnei_Yissaschar) | Piotrkow 1883, PD | — |
| [Mei HaShiloach](https://www.sefaria.org/api/texts/versions/Mei_HaShiloach) | Sefaria vocalised, CC0 | en "Living Waters" (Betsalel Philip Edwards), CC-BY-NC |
| [Tzidkat HaTzadik](https://www.sefaria.org/api/texts/versions/Tzidkat_HaTzadik) / [Peri Tzadik](https://www.sefaria.org/api/texts/versions/Peri_Tzadik) | Lublin 1913 / Lublin 1901, PD | — |
| [Sefat Emet](https://www.sefaria.org/api/texts/versions/Sefat_Emet) | Piotrków 1905–08, PD | en Community, CC0; en "OpenAI, 2024" (machine), license unknown; others unknown |
| [Shem MiShmuel](https://www.sefaria.org/api/texts/versions/Shem_MiShmuel) | Piotrkow 1927–34, PD | — |
| [Esh Kodesh](https://www.sefaria.org/api/texts/versions/Esh_Kodesh) | Jerusalem 1960, license unknown | en Community, CC0 |
| [Chovat HaTalmidim](https://www.sefaria.org/api/texts/versions/Chovat_HaTalmidim) | Warsaw 1932, PD | en Francis Nataf 2021, CC-BY |
| [Nefesh HaChayim](https://www.sefaria.org/api/texts/versions/Nefesh_HaChayim) | Vilna 1874, PD | en Leonard Moskowitz, "The Soul of Life" (2012), CC-BY-NC |
| [Kol HaTor](https://www.sefaria.org/api/texts/versions/Kol_HaTor) | Wikisource, CC-BY-SA | — |
| [Ohr Yisrael](https://www.sefaria.org/api/texts/versions/Ohr_Yisrael) | Vilna 1900, PD | en trans. R. Irving Greenberg with R. Justin Pines (Koren 2020), CC-BY-NC |
| [Ohr HaTzafun](https://www.sefaria.org/api/texts/versions/Ohr_HaTzafun) | Wikisource, CC-BY-SA | — |
| [Shemirat HaLashon](https://www.sefaria.org/api/texts/versions/Shemirat_HaLashon) | Torat Emet, license unknown | en Shraga Silverstein, CC-BY |
| [Ahavat Chesed](https://www.sefaria.org/api/texts/versions/Ahavat_Chesed) | Torat Emet, PD | — |
| [Ma'amar Mezakeh HaRabim](https://www.sefaria.org/api/texts/versions/Ma'amar_Mezakeh_HaRabim) | Piotrków 1924, PD | — |
| [Sichot Avodat Levi](https://www.sefaria.org/api/texts/versions/Sichot_Avodat_Levi) | Baltimore 2018, CC-BY | — |
| [Horeb](https://www.sefaria.org/api/texts/versions/Horeb) | Vilna 1895 (Hebrew trans.), license unknown | en Community, CC0 |
| [Nineteen Letters](https://www.sefaria.org/api/texts/versions/Nineteen_Letters) | Vilna 1890 (Hebrew trans.), PD | en Drachman 1899, PD |
| [Rav Hirsch on Torah](https://www.sefaria.org/api/texts/versions/Rav_Hirsch_on_Torah) | German original, PD | en Isaac Levy, CC-BY-NC |
| [Melammed Lehoil Part I](https://www.sefaria.org/api/texts/versions/Melammed_Lehoil_Part_I) | Frankfurt 1926–32, PD | — |
| [Orot](https://www.sefaria.org/api/texts/versions/Orot) / [Orot HaTorah](https://www.sefaria.org/api/texts/versions/Orot_HaTorah) / [Ma'amar Hador](https://www.sefaria.org/api/texts/versions/Ma'amar_Hador) | Wikisource, CC-BY-SA | — |
| [Orot HaKodesh](https://www.sefaria.org/api/texts/versions/Orot_HaKodesh) | Wikitext, CC-BY-SA | — |
| [Orot HaTeshuvah](https://www.sefaria.org/api/texts/versions/Orot_HaTeshuvah) | Wikisource, license unknown | — |
| [Shemonah Kevatzim](https://www.sefaria.org/api/texts/versions/Shemonah_Kevatzim) | "Rav Kook public files" / Wikisource, license unknown | en Mike Feuer 2019, CC-BY; other English (Shulman; Dov Frank), license unknown |
| [Olat Reiyah](https://www.sefaria.org/api/texts/versions/Olat_Reiyah) | — | en Mike Feuer 2019, CC-BY |
| [Ein Ayah](https://www.sefaria.org/api/texts/versions/Ein_Ayah) | "Rav Kook Digitized Texts (Anonymously Distributed Collection)", license unknown; part from Wikisource, CC-BY-SA | — |
| [Musar Avikha](https://www.sefaria.org/api/texts/versions/Musar_Avikha) | Jerusalem 1946, PD | en, CC-BY-NC |
| [Middot HaRa'ayah](https://www.sefaria.org/api/texts/versions/Middot_HaRa'ayah) | PD | — |
| [Em HaBanim Semecha](https://www.sefaria.org/api/texts/versions/Em_HaBanim_Semecha) | Budapest 1943, PD | — |
| [Panekha Avakesh](https://www.sefaria.org/api/texts/versions/Panekha_Avakesh) / [Zikaron leYom Rishon](https://www.sefaria.org/api/texts/versions/Zikaron_leYom_Rishon) | 2008, CC-BY-NC / 2007, CC-BY | — |
| [Peninei Halakhah, Emunah Umitzvoteha](https://www.sefaria.org/api/texts/versions/Peninei_Halakhah,_Emunah_Umitzvoteha) | Har Bracha, CC-BY-NC | — |
| [Kol Dodi Dofek](https://www.sefaria.org/api/texts/versions/Kol_Dodi_Dofek) | Hebrew **reconstructed from the English**, CC-BY-NC | en David Z. Gordon, CC-BY |
| [With God in Hell](https://www.sefaria.org/api/texts/versions/With_God_in_Hell) | — | en 1979, CC-BY-NC |
| [Covenant and Conversation; Genesis](https://www.sefaria.org/api/texts/versions/Covenant_and_Conversation;_Genesis;_The_Book_of_the_Beginnings) | — | en Maggid/OU, CC-BY-NC |
| [The Great Partnership](https://www.sefaria.org/api/texts/versions/The_Great_Partnership;_God,_Science,_and_the_Search_for_Meaning) | Hebrew translation, CC-BY-NC | — |
| [Talks of Yeshayahu Leibowitz on the Parasha](https://www.sefaria.org/api/texts/versions/Talks_of_Yeshayahu_Leibowitz_on_the_Parasha) | 2000, license unknown | — |
| [Hegyonei Uziel](https://www.sefaria.org/api/texts/versions/Hegyonei_Uziel) / [Mishpetei Uziel](https://www.sefaria.org/api/texts/versions/Mishpetei_Uziel) | 2009, license unknown / 1995–2005, CC-BY-NC | — |
| [Ben Yehoyada on Berakhot](https://www.sefaria.org/api/texts/versions/Ben_Yehoyada_on_Berakhot) | Senlake 2019 (from Jerusalem 1897), CC0 | — |
| [Em LaMikra](https://www.sefaria.org/api/texts/versions/Em_LaMikra) | Livorno 1862–63, PD | — |
| [Talmud Eser HaSefirot](https://www.sefaria.org/api/texts/versions/Talmud_Eser_HaSefirot) | Jerusalem 1956–66, PD | — |
| [Sulam on Zohar](https://www.sefaria.org/api/texts/versions/Sulam_on_Zohar) | 1945, license unknown | — |
| [Baal HaSulam's Introduction to Zohar](https://www.sefaria.org/api/texts/versions/Baal_HaSulam's_Introduction_to_Zohar) | — | en Finkelman 2024, CC-BY-NC; en Baruch Cohen, CC0 |
| [Kuntres Mattan Torah](https://www.sefaria.org/api/texts/versions/Kuntres_Mattan_Torah) | — | en, CC-BY |
| Pre-1750 texts used in modern curricula: [Kuzari](https://www.sefaria.org/api/texts/versions/Kuzari), [Mesillat Yesharim](https://www.sefaria.org/api/texts/versions/Mesillat_Yesharim), [Derekh Hashem](https://www.sefaria.org/api/texts/versions/Derekh_Hashem) | Kuzari he Ben-Yehuda, CC-BY-SA; Mesillat Yesharim he Sefaria vocalised, CC0 | Kuzari en Hirschfeld 1905, PD; Mesillat Yesharim en Sebag, CC-BY; Derekh Hashem en Nataf, CC-BY |

#### C. Principal English translations, including those outside Sefaria

| Work | English translation(s) | Sources |
|---|---|---|
| Tanya | Kehot bilingual (on Sefaria, CC-BY-NC) | [Sefaria versions](https://www.sefaria.org/api/texts/versions/Tanya) |
| Likkutei Sichot | Sichos in English (Touger) from 1979; Kehot English volumes (1–4 out of print); bilingual *Selections* from 2019 | [Wikipedia](https://en.wikipedia.org/wiki/Likutei_Sichos); [Kehot](https://store.kehotonline.com/products.asp?dept=1042); [Chabad.org](https://www.chabad.org/therebbe/article_cdo/aid/6444732/jewish/Selections-From-Likkutei-Sichos.htm) |
| Likutei Moharan / Sippurei Ma'asiyot / Sichot HaRan | BRI *Likutey Moharan*, 15 vols (1984–2012); Kaplan, *Rabbi Nachman's Stories* (1983) and *Rabbi Nachman's Wisdom* (1973) | [Wikipedia: BRI](https://en.wikipedia.org/wiki/Breslov_Research_Institute) |
| Michtav MeEliyahu | Translated into English, and parts into French. The common English title *Strive for Truth!* is **not verified**. | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/מכתב_מאליהו) |
| Horeb | Dayan I. Grunfeld, vol. 1 (Soncino, 1962) | [Stevens PDF](https://web.stevens.edu/golem/llevine/rsrh/horebaphilosophy027897mbp.pdf); [NLI record](https://www.nli.org.il/en/books/NNL_ALEPH990013492720205171/NLI) |
| Nineteen Letters | Drachman (1899); Breuer ed. (Feldheim 1960); new translation by Elias (Feldheim 1995) | [Shema Yisrael review](https://shemayisrael.com/publicat/hazon/ninteen.htm); [Sefaria versions](https://www.sefaria.org/api/texts/versions/Nineteen_Letters) |
| Rav Kook | Bokser (Paulist Press 1978, incl. *Lights of Penitence*); Bokser, *The Essential Writings of Abraham Isaac Kook* (Ben Yehuda Press 2006); Bezalel Naor, *Orot* (early 1990s; Maggid bilingual 2022, based on the 1920 ed.); Mike Feuer (on Sefaria, 2019); Chanan Morrison adaptations | [Ben Yehuda Press](https://www.benyehudapress.com/books/the-essential-writings-of-abraham-isaac-kook/); [Koren: Orot bilingual](https://korenpub.com/products/orot-bilingual); [Jewish Link review](https://jewishlink.news/savoring-a-new-translation-of-orot-by-rav-kook/); [ravkooktorah.org](https://ravkooktorah.org/mybooks/) |
| Soloveitchik | *Halakhic Man* (L. Kaplan, JPS 1983); *The Lonely Man of Faith* (Tradition 1965; Doubleday 1992; Koren 2011); *Kol Dodi Dofek* (D. Z. Gordon, YU/Ktav 2006); *And From There You Shall Seek* (N. Goldblum, Ktav 2008); *On Repentance* (Peli; Aronson; Maggid 2017); MeOtzar HaRav volumes (Ktav 2004–05) | [Wikipedia](https://en.wikipedia.org/wiki/Joseph_B._Soloveitchik); [On Repentance extract (PDF)](https://cdn.shopify.com/s/files/1/0229/0080/1614/files/on_repentance_extracts.pdf?13564) |
| Lichtenstein | *By His Light*; *Leaves of Faith* 1–2; *Varieties of Jewish Experience*; *Return and Renewal* (Maggid) | [Wikipedia](https://en.wikipedia.org/wiki/Aharon_Lichtenstein) |
| Benamozegh | *Israel and Humanity* (English, 1995) | [Wikipedia](https://en.wikipedia.org/wiki/Elijah_Benamozegh) |
| R. Y. M. Hillel | *Faith and Folly* (Feldheim 1990; from *Tamim Tihyeh*); *Ascending Jacob's Ladder* (ArtScroll 2007) | [Wikipedia](https://en.wikipedia.org/wiki/Yaakov_Moshe_Hillel); [Ktav](https://ktav.com/products/faith-folly) |
| Netivot Shalom | Holocaust booklet in English (2000) | [Hebrew Wikipedia](https://he.wikipedia.org/wiki/נתיבות_שלום) |
| Berger, *The Rebbe, the Messiah…* | Original English (Littman 2001; 2008 ed.); Hebrew (Urim 2005) | [Wikipedia](https://en.wikipedia.org/wiki/The_Rebbe,_the_Messiah,_and_the_Scandal_of_Orthodox_Indifference) |

#### D. Israeli copyright term
- The Copyright Act 2007 came into force on 25 May 2008. Copyright lasts for the author's life plus 70 years (s. 38). For joint works the term runs 70 years from the death of the last surviving co-author (s. 39). Anonymous works are protected for 70 years from publication. Terms run to the end of the calendar year, so a work enters the public domain on 1 January. — [Meta-Wiki: Israeli new copyright law](https://meta.wikimedia.org/wiki/Israeli_new_copyright_law); [Wikimedia Commons: Copyright rules, Israel](https://c.enwp.org/wiki/Commons:CRT/Israel); [WIPO Lex](https://www.wipo.int/wipolex/en/legislation/details/5016)

### Inferences
- **Israeli public-domain dates.** These are computed from the death dates above under life + 70, with the work entering the public domain on 1 January of the 71st year after death. Treat them as guidance, not legal advice.

| Author | Died | Public domain in Israel from | Caveat |
|---|---|---|---|
| Rav Kook | 1935 | 1 Jan 2006 | Most of his books are posthumous compilations. Editorial work by R. Tzvi Yehuda Kook (d. 1982, PD 2053), the Nazir (d. 1972, PD 2043), Filber, Tzuriel and Neuman may be separately protected. Shemonah Kevatzim was first printed in 1999. |
| R. Elchanan Wasserman | 1941 | 1 Jan 2012 | — |
| R. K. K. Shapira (Esh Kodesh) | 1943 | 1 Jan 2014 | The editorial apparatus of the 2017 critical edition is likely protected |
| R. Teichtal | 1945 | 1 Jan 2016 | — |
| R. Charlap | 1951 | 1 Jan 2022 | — |
| Chazon Ish; R. Dessler; R. Uziel | 1953 | 1 Jan 2024 | Michtav MeEliyahu was edited by Carmell and Friedlander (Friedlander d. 1986). Editorial rights may persist. |
| R. Ashlag | 1954 | 1 Jan 2025 | Sefaria already marks the Talmud Eser HaSefirot printing (1956–66) as PD but the Sulam as "unknown"; Sefaria may be applying non-Israeli rules |
| R. Shmuelevitz; Satmar Rebbe | 1979 | 1 Jan 2050 | — |
| R. Hutner | 1980 | 1 Jan 2051 | Pachad Yitzchak was written up by Bruria David (d. 2023), which may extend protection of the text as published |
| R. Friedlander | 1986 | 1 Jan 2057 | — |
| R. Soloveitchik | 1993 | 1 Jan 2064 | — |
| Lubavitcher Rebbe; Leibowitz | 1994 | 1 Jan 2065 | — |
| R. Berezovsky (Netivot Shalom) | 2000 | 1 Jan 2071 | — |
| R. Wolbe | 2005 | 1 Jan 2076 | — |
| R. Lamm; R. Sacks; R. Steinsaltz | 2020 | 1 Jan 2091 | — |
| Heschel | 1972 | 1 Jan 2043 | — |
| Buber | 1965 | 1 Jan 2036 | — |
| Rosenzweig | 1929 | 1 Jan 2000 | — |

- **Rules for an AI skill.** Follow each version's own license:
  - PD and CC0: may be quoted freely, though attribution is still good practice.
  - CC-BY: attribution is required.
  - CC-BY-SA: derivatives must use the same license.
  - CC-BY-NC: non-commercial use only. A commercial deployment should quote briefly and link rather than reproduce.
  - "Unknown": cite and link only.
  - Machine translations ("ChatGPT", "OpenAI, 2024", "Open Torah Ai"): do not present as authoritative; prefer a human translation or the Hebrew.
  - Kol Dodi Dofek: the Hebrew on Sefaria is a back-translation from the English, not Soloveitchik's 1961 Hebrew. Cite the printed Hebrew for exact wording.
- **Reference by print edition.** Major works not on Sefaria should be cited by printed edition, volume and page:
  - Lithuanian and Mussar: Michtav MeEliyahu, Pachad Yitzchak, Alei Shur.
  - Chassidut: Likkutei Sichot, Netivot Shalom, VaYoel Moshe.
  - Soloveitchik's Hebrew essays.
  - Rav Kook: Iggerot HaRe'iyah.

  Retrieval will rely on the user's own copy, on HebrewBooks scans, or on Otzar HaChochma.
- **Conflicting license claims.** Sefaria's versions API labels "Sefaria Community Translation" versions CC0. A web-search summary claimed that Sefaria translations are CC-BY-SA, but it could not be traced to any Sefaria page. Treat the per-version API license as authoritative.

### Gaps
- No license or terms-of-reuse statement was found for HebrewBooks.org.
- Otzar HaChochma's current title count is unresolved (156,000, 128,200 or 40,000 depending on source and tier).
- Bar-Ilan's coverage of Hasidut, Mussar and Kook is unverified.
- It is unverified whether Chabad.org's copyright policy covers its Tanya texts and *Lessons in Tanya*, and whether Likkutei Sichot full texts are hosted there.
- US public-domain status was not analysed (pre-1929 publication; works published without notice or renewal), nor how Sefaria decides "PD".
- No English translation was verified for Ein Ayah, Alei Shur, Pachad Yitzchak, Sichot Mussar, Siftei Chaim, Madregat HaAdam, VaYoel Moshe or Emunah u-Bitachon. Also unverified: the full Netivot Shalom English series, a book-form English Esh Kodesh, and the English title of Michtav MeEliyahu.
- The editorial-copyright status of posthumous compilations is unverified: Kook (R. Tzvi Yehuda, the Nazir, Machon HaRatzyah), Michtav MeEliyahu, Pachad Yitzchak and the 2017 Esh Kodesh.
- The Wikisource-sourced Hebrew texts on Sefaria (Orot, Orot HaKodesh, Kol HaTor, Or HaTzafun) were not collated against the printed first editions.
