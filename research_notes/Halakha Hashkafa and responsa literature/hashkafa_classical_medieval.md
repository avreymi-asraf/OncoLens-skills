# Classical and Medieval Sources of Jewish Thought (Hashkafa / Machshava / Emunah / Mussar / Kabbalah), from Tanakh and Aggadah to c. 1750

## What are the canonical works of classical and medieval Jewish thought, ethics and Kabbalah, and how is each structured and cited?

### Takeaway
The canon runs in layers. First the wisdom books of Tanakh and the thought-heavy Torah commentaries. Then Chazal's aggadah (the Talmud aggadah via Ein Yaakov, Avot and Avot de-Rabbi Natan, and the midrash collections). Then the Geonic and Rishonic philosophers (Saadia, Bachya, Halevi, Rambam, Ramban, Ralbag, Crescas, Albo, Abarbanel), the ethical-pietist works (from Rabbeinu Yonah and Sefer Chasidim to the Shelah, Maharal and Ramchal) and the Kabbalah corpus (Sefer Yetzirah, Bahir, Zohar, Gikatilla, Cordovero, Luria/Vital).
Each work has its own internal division, and citations follow it: ma'amar:section, part:chapter, gate:chapter, or volume:folio for the Zohar. Sefaria encodes these divisions with exact, machine-resolvable reference patterns, and an AI skill should map to those patterns explicitly.

### Cited Findings

#### Method note and how Sefaria addresses these works (queried 5 Dec 2026)
- Structures, Hebrew titles and composition metadata below come from Sefaria's index API (`/api/v2/raw/index/<Title>`). Licenses come from its versions API (`/api/texts/versions/<Title>`). The full list of titles comes from the Sefaria table-of-contents API — [Sefaria TOC API](https://www.sefaria.org/api/index); example index: [Guide index](https://www.sefaria.org/api/v2/raw/index/Guide_for_the_Perplexed); example versions: [Guide versions](https://www.sefaria.org/api/texts/versions/Guide_for_the_Perplexed).
- These reference strings resolved through Sefaria's APIs on 5 Dec 2026:
  - "Kuzari 1:1" (ma'amar:statement).
  - "Guide for the Perplexed, Part 3 17:1" (named Part node, then chapter:paragraph). The bare form "Guide for the Perplexed 3:17" was **not** recognized by the name API.
  - "Duties of the Heart, Second Treatise on Examination 5" (named-treatise nodes).
  - "Sefer HaIkkarim, Maamar 1 3".
  - "Mesillat Yesharim 1".
  - "Derekh Hashem, Part One, On the Creator 1".
  - "Ein Yaakov, Berakhot 1:1" (tractate, chapter, paragraph; not daf).
  - "Shenei Luchot HaBerit, Toldot Adam, Beit Yisrael 1".
  - "Tikkunei Zohar 70a" (by daf).
  - Sources: [Kuzari index](https://www.sefaria.org/api/v2/raw/index/Kuzari); [Guide index](https://www.sefaria.org/api/v2/raw/index/Guide_for_the_Perplexed); [Duties index](https://www.sefaria.org/api/v2/raw/index/Duties_of_the_Heart); [Tikkunei Zohar index](https://www.sefaria.org/api/v2/raw/index/Tikkunei_Zohar).
- **Zohar on Sefaria.** The primary structure is by parasha ("Zohar, Bereshit 1:1"). An alternate "Daf" structure maps the Mantua pagination as Volumes I–III:
  - Vol. I: the Introduction starts at 1a and Bereshit at 15a.
  - Vol. II: Shemot starts at 2a.
  - Vol. III: Vayikra starts at 2a.
  - Separate Tosefta and Ra'aya Meheimna sub-maps exist.
  - "Zohar 1:15a:1" resolved to "Zohar, Bereshit 1:1-2". In my test, the v3 texts endpoint returned HTTP 400 for "Zohar 1:15a" and "Zohar 2:42b" without a segment number.
  - Source: [Zohar index (alt_structs)](https://www.sefaria.org/api/v2/raw/index/Zohar).
- **The default Hebrew of the Guide on Sefaria is not Ibn Tibbon.** A default request for Guide Part 3 17:1 returned the "Makbili Edition, Mif'al Mishneh Torah, 2024" (a modern translation, credited to Dr. Hillel Gershuni, license "unknown"). Ibn Tibbon's text has to be requested by version ("Moreh Nevuchim, translated by Ibn Tibon", Public Domain) — [Guide versions](https://www.sefaria.org/api/texts/versions/Guide_for_the_Perplexed); [Guide III:17 on Sefaria](https://www.sefaria.org/Guide_for_the_Perplexed%2C_Part_3.17).
- **Disambiguation traps on Sefaria:**
  - "Sefer HaYashar" (Musar/Rishonim, ethical, c. 1300 Spain) is a different work from "Sefer HaYashar (midrash)" (the narrative midrash).
  - Sefaria's "Menorat HaMaor" is Yisrael al-Nakawa's (Sefaria dates it 1391, Toledo; Enelow edition), not the better-known Menorat HaMaor of Yitzchak Aboab.
  - Sources: [Sefaria TOC API](https://www.sefaria.org/api/index); [Menorat HaMaor index](https://www.sefaria.org/api/v2/raw/index/Menorat_HaMaor); [Aboab, Wikipedia](https://en.wikipedia.org/wiki/Menorat_ha-Maor).
  - On Sefaria, titles named "Rashash on [tractate]" are R. Shmuel Strashun's Talmud glosses (Vilna, 1830–1870), **not** the kabbalist R. Shalom Sharabi (the "Rashash" of section F) — [Rashash on Berakhot index](https://www.sefaria.org/api/v2/raw/index/Rashash_on_Berakhot).
  - "Torah Temimah" on Sefaria is Barukh Epstein's later Torah commentary. It is not Ramban's *Torat Hashem Temimah*, which I did not find on Sefaria — [Sefaria TOC API](https://www.sefaria.org/api/index).

#### A. Tanakh as a source of thought (wisdom literature)
- **Structure on Sefaria.** Mishlei (משלי), Iyov (איוב), Kohelet (קהלת) and Tehillim (תהילים) are cited by chapter:verse ("Perek/Pasuk") — [Proverbs index](https://www.sefaria.org/api/v2/raw/index/Proverbs); [Job index](https://www.sefaria.org/api/v2/raw/index/Job).
- **Kohelet.** The Talmud records that the sages sought to suppress (לגנוז) Kohelet "because its words contradict one another". They did not, "because its beginning is words of Torah and its end is words of Torah" (Shabbat 30b) — [Shabbat 30b, Sefaria](https://www.sefaria.org/Shabbat.30b).
- **Iyov as the locus classicus of providence:**
  - Rambam treats the Job story as a parable meant to clarify human opinions about providence. He cites the Talmudic view that "Job never existed and was not created; he was a parable" (Guide III:22, citing Bava Batra 15a) — [Guide III:22, Sefaria](https://www.sefaria.org/Guide_for_the_Perplexed%2C_Part_3.22).
  - Ralbag's commentary on Job (1325) addresses divine providence. It was one of the earliest Hebrew books printed (Ferrara, 1477) — [SEP, Gersonides](https://plato.stanford.edu/entries/gersonides/).
  - Ramban's Job commentary is on Sefaria (Mossad HaRav Kook, Jerusalem 1963, CC-BY-NC) — [Ramban on Job versions](https://www.sefaria.org/api/texts/versions/Ramban_on_Job).
- **Proverbs inside other works:**
  - Rabbeinu Bachya ben Asher opens each parasha of his Torah commentary with a motto verse from Mishlei — [Wikipedia, Bahya ben Asher](https://en.wikipedia.org/wiki/Bahya_ben_Asher).
  - Rabbeinu Yonah wrote a highly praised commentary on Proverbs, which (per Wikipedia) survives in manuscript — [Wikipedia, Jonah Gerondi](https://en.wikipedia.org/wiki/Jonah_Gerondi).
- **The Alshich on the wisdom books.** Sefaria carries his homiletic commentaries: Romemot El (Psalms), Rav Peninim (Proverbs), Chelkat Mechokek (Job) and Devarim Tovim (Ecclesiastes) — [Sefaria TOC API](https://www.sefaria.org/api/index).

#### B. Torah commentaries rich in thought

| Work (Hebrew) | Author, dates, place | Notes on thought content | Sefaria structure / ref pattern | Sources |
|---|---|---|---|---|
| Rashi on Torah (רש"י) | Rashi; Sefaria dates the commentary 1075–1105, France | Peshat and midrash base layer | Chapter>Verse>Comment ("Rashi on Genesis 1:1:1") | [idx](https://www.sefaria.org/api/v2/raw/index/Rashi_on_Genesis), [ver](https://www.sefaria.org/api/texts/versions/Rashi_on_Genesis) |
| Ibn Ezra on Torah (אבן עזרא) | Avraham ibn Ezra; 1155–1165, France/Italy/England (Sefaria). He also wrote *Yesod Mora ve-Sod HaTorah* (1158) | Philosophical and grammatical | Introduction + Chapter>Verse>Comment | [idx](https://www.sefaria.org/api/v2/raw/index/Ibn_Ezra_on_Genesis), [Yesod Mora idx](https://www.sefaria.org/api/v2/raw/index/Yesod_Mora_VeSod_HaTorah) |
| Ramban on Torah (רמב"ן) | Nachmanides; 1246–1270, Spain (Sefaria) | Wikipedia calls Ramban "the first major commentator to make extensive use of the Kabbalah as a means of interpreting the Torah"; Bachya took him as his model. Key theology loci are listed under Q2 | Chapter>Verse>Comment | [idx](https://www.sefaria.org/api/v2/raw/index/Ramban_on_Genesis); [Wikipedia, Bahya](https://en.wikipedia.org/wiki/Bahya_ben_Asher) |
| Rabbeinu Bachya (רבנו בחיי) | Bachya ben Asher ibn Halawa, 1255–1340, Saragossa; pupil of the Rashba | Four methods: peshat, midrash, philosophy, Kabbalah ("the path of light"). First printed Naples 1492 | Book node > Chapter>Verse>Comment ("Rabbeinu Bahya, Bereshit 1:1:1") | [Wikipedia](https://en.wikipedia.org/wiki/Bahya_ben_Asher), [idx](https://www.sefaria.org/api/v2/raw/index/Rabbeinu_Bahya) |
| Abarbanel on Torah (אברבנאל) | Isaac Abarbanel, 1437 Lisbon – 1508 Venice | Opens each section with a list of questions (the Alshich copied the method) | Book nodes with subnodes | [Wikipedia](https://en.wikipedia.org/wiki/Isaac_Abarbanel), [Wikipedia, Alshich](https://en.wikipedia.org/wiki/Moshe_Alshich), [idx](https://www.sefaria.org/api/v2/raw/index/Abarbanel_on_Torah) |
| Sforno (ספורנו) | Ovadiah Sforno, c. 1470/75 Cesena – c. 1550 Bologna | Literal and philosophical, avoids mysticism. Torah commentary printed 1567; anti-Aristotelian *Or Ammim* 1537 | Introduction + Chapter>Verse>Comment | [Wikipedia](https://en.wikipedia.org/wiki/Obadiah_ben_Jacob_Sforno), [idx](https://www.sefaria.org/api/v2/raw/index/Sforno_on_Genesis) |
| Akeidat Yitzchak (עקידת יצחק) | Yitzchak Arama, c. 1420 – 1494 (d. Naples) | Philosophical-homiletic sermons on the Torah; also uses Kabbalah, accepting the Zohar as Rashbi's | Gate>Chapter>Paragraph (שער:פרק) | [Wikipedia](https://en.wikipedia.org/wiki/Isaac_Arama), [idx](https://www.sefaria.org/api/v2/raw/index/Akeidat_Yitzchak) |
| Alshich, Torat Moshe (אלשיך) | Moshe Alshich, 1508 Adrianople – 1593 Safed; Karo's student, Vital's teacher | Homiletic moral exhortation; cites Talmud, Midrash and Zohar | Sefaria title "Alshekh on Torah" (תורת משה - אלשיך): Introduction + one node per book of the Torah. His Prophets and Writings commentaries are separate titles | [Wikipedia](https://en.wikipedia.org/wiki/Moshe_Alshich), [idx](https://www.sefaria.org/api/v2/raw/index/Alshekh_on_Torah), [ver](https://www.sefaria.org/api/texts/versions/Alshekh_on_Torah) |
| Kli Yakar (כלי יקר) | Shlomo Ephraim Luntschitz, 1550 – 1619, rabbi of Prague from 1604 | Homiletic; first printed Lublin 1602 | Introduction + Chapter>Verse>Comment | [Wikipedia](https://en.wikipedia.org/wiki/Shlomo_Ephraim_Luntschitz), [idx](https://www.sefaria.org/api/v2/raw/index/Kli_Yakar_on_Genesis) |
| Or HaChaim (אור החיים) | Chaim ibn Attar, 1696 Salé – 1743 Jerusalem | Venice 1742, written on the four levels of Pardes; "popular also with the Hasidim" | Introduction + Chapter>Verse>Comment | [Wikipedia](https://en.wikipedia.org/wiki/Chaim_ibn_Attar), [idx](https://www.sefaria.org/api/v2/raw/index/Or_HaChaim_on_Genesis) |

#### C. Rabbinic Aggadah

| Work (Hebrew) | Date / provenance | Structure and how it is cited | Sefaria ref pattern | Sources |
|---|---|---|---|---|
| Aggadah of the Talmud via Ein Yaakov (עין יעקב) | 16th c.; compiled by Yaakov ibn Habib, completed by his son Levi. Sefaria dates it 1490–1550, Salonica | Collects all the Talmud's aggadah, by tractate. Dozens of commentaries: HaKotev; Maharsha's Chiddushei Aggadot (aimed at "all the tales in the Ein Yaakov"); Modena's HaBoneh; Iyyun Yaakov (1729). Some synagogues hold daily classes | Tractate node > Chapter>Paragraph (not daf) | [Wikipedia](https://en.wikipedia.org/wiki/Ein_Yaakov), [idx](https://www.sefaria.org/api/v2/raw/index/Ein_Yaakov) |
| Pirkei Avot (משנה אבות) | Mishnah, Seder Nezikin; Sefaria dates it 190–230 | Chapter:mishnah ("Avot 1:1") | "Pirkei Avot 1:1" | [idx](https://www.sefaria.org/api/v2/raw/index/Pirkei_Avot) |
| Avot de-Rabbi Natan (אבות דרבי נתן) | Probably Geonic era, c. 700–900 | Two recensions: A (41 chapters, printed with the Bavli) and B (48 chapters), published in parallel by Schechter (1887). Cite as "ARN A/B chapter" | Chapter>Halakhah; "Avot DeRabbi Natan, Recension B" is a separate title | [Wikipedia](https://en.wikipedia.org/wiki/Avot_of_Rabbi_Natan), [idx](https://www.sefaria.org/api/v2/raw/index/Avot_DeRabbi_Natan) |
| Midrash Rabbah (מדרש רבה) | Ten separate midrashim. Torah midrashim and Megillot first printed together Venice 1545 (Torah: Constantinople 1512; Megillot: Pesaro 1519). Sefaria dates Bereshit R. c. 400, Vayikra R. c. 500, Shemot and Bamidbar R. c. 1200 | Parashah:siman ("Bereshit Rabbah 8:5") | Chapter>Paragraph. Shir HaShirim R. and Kohelet R.: three levels (Parasha>Chapter>Midrash). Ruth, Esther, Eichah: Petichta + chapters | [Wikipedia](https://en.wikipedia.org/wiki/Midrash_Rabbah), [idx](https://www.sefaria.org/api/v2/raw/index/Bereshit_Rabbah) |
| Midrash Tanchuma (תנחומא), aka Yelammedenu | Multiple recensions. Printed edition: Constantinople 1520/22. Buber recension: 1885, from MS Oxford. Dating debated (6th–7th c. Palestine for the shared core) | Parashah + siman; the recension must be stated | "Midrash Tanchuma, Bereshit 1:1" vs "Midrash Tanchuma Buber, …" | [Wikipedia](https://en.wikipedia.org/wiki/Tanhuma), [idx](https://www.sefaria.org/api/v2/raw/index/Midrash_Tanchuma) |
| Pesikta de-Rav Kahana (פסיקתא דרב כהנא) | Probably composed in the Land of Israel; editions by Buber (Lyck 1868) and Mandelbaum (1962) | 33 (or 34) homilies (piskaot) for special Sabbaths and festivals; piska:ot | Paragraph>Ot (Mandelbaum text) | [Wikipedia](https://en.wikipedia.org/wiki/Pesikta_de-Rav_Kahana), [idx](https://www.sefaria.org/api/v2/raw/index/Pesikta_DeRav_Kahana) |
| Pesikta Rabbati (פסיקתא רבתי) | The text indicates 845 CE as its date of composition (per Wikipedia); Friedmann edition 1880 | Friedmann's edition has "in 47 numbers, about 51 homilies" | Chapter>Section, plus Supplement A and B nodes | [Wikipedia](https://en.wikipedia.org/wiki/Pesikta_Rabbati), [idx](https://www.sefaria.org/api/v2/raw/index/Pesikta_Rabbati) |
| Pirkei de-Rabbi Eliezer (פרקי דרבי אליעזר) | Pseudepigraphic, Geonic (8th c.), Land of Israel or nearby; Sabbioneta 1567 edition | Chapter ("PRE 3") | Chapter>Paragraph | [Wikipedia](https://en.wikipedia.org/wiki/Pirkei_de-Rabbi_Eliezer), [idx](https://www.sefaria.org/api/v2/raw/index/Pirkei_DeRabbi_Eliezer) |
| Tanna de-Vei Eliyahu (תנא דבי אליהו) | Final redaction end of the 10th c. | Seder Eliyahu Rabbah (31 chapters) and Zuta (15 chapters) | Chapter>Paragraph; Sefaria segments Rabbah per Warsaw 1880 | [Wikipedia](https://en.wikipedia.org/wiki/Tanna_Devei_Eliyahu), [ver](https://www.sefaria.org/api/texts/versions/Tanna_DeBei_Eliyahu_Rabbah) |
| Midrash Tehillim / Shocher Tov (מדרש תהילים) | Psalms 1–118: 7th–9th c., Palestine. Psalms 119–150: 13th-c. supplement. Buber's edition covers all of Psalms | Psalm:siman | Psalm>Comment | [Wikipedia](https://en.wikipedia.org/wiki/Midrash_Tehillim), [idx](https://www.sefaria.org/api/v2/raw/index/Midrash_Tehillim) |
| Yalkut Shimoni (ילקוט שמעוני) | Aggadic anthology on all of Tanakh | Cited by remez (section) number: Torah §§1–963; Nach §§1–1,085 | Remez>Paragraph, separate titles for Torah and Nach | [Wikipedia](https://en.wikipedia.org/wiki/Yalkut_Shimoni), [idx](https://www.sefaria.org/api/v2/raw/index/Yalkut_Shimoni_on_Torah) |
| Midrash HaGadol (מדרש הגדול) | David ben Amram Adani, Yemen, 14th c.; the largest midrashic collection. Brought to Europe in 1878 (Saphir) | Organized by Torah verse; preserves lost tannaitic material (e.g., Mekhilta de-Rashbi) | **Not in Sefaria's TOC** | [Wikipedia](https://en.wikipedia.org/wiki/Midrash_HaGadol), [Sefaria TOC API](https://www.sefaria.org/api/index) |
| Derekh Eretz Rabbah / Zuta, Perek HaShalom (מסכת דרך ארץ) | Minor tractates; diverse origins | DER has 11 chapters; Zuta and Perek HaShalom are independent works. Chapter:halakhah | Chapter>Halakhah; Zuta adds a "Section on Peace" node | [Wikipedia](https://en.wikipedia.org/wiki/Derekh_Eretz_Rabbah), [idx](https://www.sefaria.org/api/v2/raw/index/Tractate_Derekh_Eretz_Zuta) |

#### D. Medieval philosophy and theology

| Work (Hebrew; original language) | Author, dates, place | Content and structure | Standard citation / Sefaria pattern | Sources |
|---|---|---|---|---|
| Emunot ve-De'ot (האמונות והדעות; Judeo-Arabic *Kitāb al-Amānāt wa-l-Iʿtiqādāt*) | Saadia Gaon, b. Egypt probably 882; settled in Baghdad 922; Gaon of Sura from 928; d. 942 | Completed 933. An epistemological introduction plus 10 treatises: creation; unity; commandments; free will and justice; merit; soul; resurrection; redemption; the World to Come; conduct | Treatise:chapter (מאמר:פרק). Sefaria: Introduction + "[Treatise I] …" nodes with chapters | [SEP, Saadya](https://plato.stanford.edu/entries/saadya/), [Wikipedia](https://en.wikipedia.org/wiki/The_Book_of_Beliefs_and_Opinions), [idx](https://www.sefaria.org/api/v2/raw/index/HaEmunot_veHaDeot) |
| Chovot HaLevavot (חובות הלבבות; J-A *al-Hidāya ilā Farāʾiḍ al-Qulūb*) | Bachya ibn Paquda, 11th c., probably Zaragoza | Written c. 1080; ten "gates" (Unity, Examination, Service, Trust, …) | Gate:chapter ("Sha'ar HaBitachon 3"). Sefaria: "Duties of the Heart, Fourth Treatise on Trust 3" | [Wikipedia](https://en.wikipedia.org/wiki/Chovot_HaLevavot), [idx](https://www.sefaria.org/api/v2/raw/index/Duties_of_the_Heart) |
| Ibn Gabirol: Mekor Chayim (Fons Vitae), Tikkun Middot HaNefesh, Keter Malkhut | Shlomo ibn Gabirol, b. Málaga c. 1021/2; d. probably Valencia 1057/8 | Fons Vitae: Arabic original lost. Latin translation (12th c.) by Gundissalinus and John of Spain; Hebrew abridgment by Falaquera (13th c.); Munk identified "Avicebron" as Ibn Gabirol in the mid-19th c. Universal hylomorphism; the divine Will. Tikkun Middot: Arabic, translated into Hebrew by Judah ibn Tibbon. Keter Malkhut is recited on Yom Kippur. Mivchar HaPeninim's attribution is debated | Sefaria: "The Improvement of the Moral Qualities" (Part>Chapter>Paragraph; dated 1045, Saragossa); "Keter Malkhut" (Chapter>Paragraph). Mekor Chayim **not on Sefaria** | [SEP, Ibn Gabirol](https://plato.stanford.edu/entries/ibn-gabirol/), [idx](https://www.sefaria.org/api/v2/raw/index/The_Improvement_of_the_Moral_Qualities) |
| Kuzari (הכוזרי; Arabic) | Yehuda HaLevi | Composition 1139 per Hebrew Wikipedia (Sefaria: 1120–1140). Prompted by contact with a Karaite. Five ma'amarim, framed as a dialogue between a rabbi and the Khazar king | Ma'amar:section ("Kuzari 1:1"). Sefaria: Essay>Statement | [Wikipedia](https://en.wikipedia.org/wiki/Kuzari), [he.wiki](https://he.wikipedia.org/wiki/ספר_הכוזרי), [idx](https://www.sefaria.org/api/v2/raw/index/Kuzari) |
| Ibn Daud: al-ʿAqida al-Rafiʿa / Emunah Ramah (אמונה רמה); Sefer HaKabbalah | Avraham ibn Daud (Rabad I), c. 1110 – c. 1180, Córdoba/Toledo | Exalted Faith (Wikipedia: "published in 1168"; this conflicts with the c. 1160 often cited) survives in two Hebrew translations: Shlomo ben Labi (*Emunah Ramah*) and Samuel Motot. Sefer HaKabbalah (Hebrew, 1161): a chain-of-tradition chronicle against the Karaites | **Not in Sefaria's TOC** | [Wikipedia](https://en.wikipedia.org/wiki/Abraham_ibn_Daud), [Sefaria TOC API](https://www.sefaria.org/api/index) |
| Moreh Nevukhim (מורה הנבוכים; J-A *Dalālat al-Ḥāʾirīn*) | Rambam; written c. 1185–1190 (Sefaria: 1190, Fustat), sent part by part to R. Yosef ben Yehuda | Three parts: I (76 ch.) on divine attributes and anthropomorphism; II (48 ch.) on the 26 premises, creation and prophecy; III (54 ch.) on the Chariot, evil, providence, and the reasons for the commandments | Part:chapter ("Guide III:17" / "Moreh 3:17"). Sefaria: "Guide for the Perplexed, Part 3 17:1" | [Wikipedia](https://en.wikipedia.org/wiki/The_Guide_for_the_Perplexed), [he.wiki](https://he.wikipedia.org/wiki/מורה_הנבוכים), [idx](https://www.sefaria.org/api/v2/raw/index/Guide_for_the_Perplexed) |
| Shemonah Perakim (שמונה פרקים) | Rambam; introduction to his Avot commentary (Sefaria: 1157–1165) | Ethics and psychology in 8 chapters | "Eight Chapters 4:1" (Introduction + Chapter>Paragraph) | [idx](https://www.sefaria.org/api/v2/raw/index/Eight_Chapters) |
| Introduction to Perek Chelek and the Thirteen Principles (הקדמה לפרק חלק) | Rambam, Commentary on the Mishnah (Sefaria: 1160–1168) | Lists 13 *yesodot*. Whoever undermines one "has left the community … and is called a *min* and *apikoros*" | Sefaria: "Rambam on Mishnah Sanhedrin 10:1" (Chapter>Mishnah>Comment) | [Sanhedrin 10:1, Sefaria](https://www.sefaria.org/Rambam_on_Mishnah_Sanhedrin.10.1) |
| Mishneh Torah, Sefer HaMadda: Hilkhot Yesodei HaTorah, De'ot, Teshuvah; also Melakhim 11–12 (Messiah) | Rambam; Sefaria dates the work 1176–1178 | Halakhic codification of belief and ethics | Chapter:halakhah ("Hilkhot Teshuvah 5:5"). Sefaria: "Mishneh Torah, Repentance 5:5" | [idx](https://www.sefaria.org/api/v2/raw/index/Mishneh_Torah%2C_Repentance) |
| Iggeret Teiman (אגרת תימן) | Rambam, c. 1172 (some scholars: 1173/4); Judeo-Arabic | Addresses forced conversion, a messiah claimant and astrology in Yemen. Three contemporary Hebrew translations: Samuel ibn Tibbon, Nahum Ma'aravi, Avraham ben Hasdai | Sefaria: a node inside "Iggerot HaRambam" | [Wikipedia](https://en.wikipedia.org/wiki/Epistle_to_Yemen), [idx](https://www.sefaria.org/api/v2/raw/index/Iggerot_HaRambam) |
| Ma'amar Techiyat HaMetim (Treatise on Resurrection) | Rambam; Arabic | SEP: probably translated into Hebrew by Samuel ibn Tibbon during the resurrection controversy (1202–1204), when Rambam was accused of denying resurrection | Sefaria: "Maamar Tekhiyat HaMetim" node in "Iggerot HaRambam" | [SEP, Ibn Tibbon](https://plato.stanford.edu/entries/tibbon/), [idx](https://www.sefaria.org/api/v2/raw/index/Iggerot_HaRambam) |
| Ramban: Sha'ar HaGemul (שער הגמול); Torat Hashem Temimah; Iggeret HaRamban | Nachmanides | Sha'ar HaGemul on reward, punishment and the World to Come (Sefaria: 1250–1270). Iggeret HaRamban (Sefaria: 1267, Acre). Torat Hashem Temimah **not found in Sefaria's TOC** | "Sha'ar HaGemul of the Ramban 1" (single-level numbering) | [idx](https://www.sefaria.org/api/v2/raw/index/Sha'ar_HaGemul_of_the_Ramban), [Sefaria TOC API](https://www.sefaria.org/api/index) |
| Milchamot Hashem (מלחמות השם) | Ralbag (Levi ben Gershom), 1288 Provence – 20 Apr 1344, Orange | Written 1317–1329. Six books: immortality; prophecy; God's knowledge of particulars; providence; the heavenly bodies; creation vs. eternity. An opponent dubbed it "Wars against the Lord" | Treatise:chapter. Sefaria: "The Wars of the Lord" | [SEP, Gersonides](https://plato.stanford.edu/entries/gersonides/), [idx](https://www.sefaria.org/api/v2/raw/index/The_Wars_of_the_Lord) |
| Or Hashem (אור ה') | Chasdai Crescas, b. Barcelona c. 1340; Saragossa from 1389; d. 1410/11 | Four ma'amarim: (1) existence of God; (2) six "foundations" of the Torah (knowledge, providence, power, prophecy, choice, purpose); (3) obligatory beliefs (8 general + 3 tied to commandments); (4) 14 open questions. Arranged against Rambam's 13 principles | Ma'amar:kelal:chapter. Sefaria: nodes m1–m4 | [SEP, Crescas](https://plato.stanford.edu/entries/crescas/), [idx](https://www.sefaria.org/api/v2/raw/index/Ohr_Hashem) |
| Sefer HaIkkarim (ספר העקרים) | Yosef Albo, c. 1380 – c. 1444; disputant at Tortosa 1413–14 | Completed at Soria in 1425. Three fundamentals: existence of God, revelation, reward and punishment; plus 8 derivative principles and 6 dogmas | Ma'amar:chapter. Sefaria: "Sefer HaIkkarim, Maamar 1 3" | [Wikipedia](https://en.wikipedia.org/wiki/Joseph_Albo), [idx](https://www.sefaria.org/api/v2/raw/index/Sefer_HaIkkarim) |
| Abarbanel: Rosh Amanah (ראש אמנה); messianic trilogy; Guide commentary | Isaac Abarbanel, 1437–1508 | Rosh Amanah defends Rambam's 13 principles against Crescas and Albo, then argues at the end that Judaism has no dogmas. Trilogy: Ma'yenei HaYeshu'ah (completed 6 Dec 1496), Yeshu'ot Meshicho (20 Dec 1497), Mashmia Yeshu'ah (26 Feb 1498) | Sefaria has his Guide commentary (Warsaw 1872) and Mashmia Yeshuah. Rosh Amanah **not in Sefaria's TOC** | [Kellner, Haifa record](https://cris.haifa.ac.il/en/publications/principles-of-faith-rosh-amanah/), [Jewish Encyclopedia](https://www.jewishencyclopedia.com/articles/631-abravanel-abarbanel), [Sefaria, Mashmia Yeshuah](https://www.sefaria.org/Mashmia_Yeshuah) |
| Other Rishonic thought works on Sefaria | Derashot HaRan (Barcelona, 1320–1370); Bechinat Olam (Yedaiah HaPenini); Millot HaHiggayon (Rambam's logic) | — | — | [Derashot HaRan idx](https://www.sefaria.org/api/v2/raw/index/Derashot_HaRan), [Treatise on Logic idx](https://www.sefaria.org/api/v2/raw/index/Treatise_on_Logic) |

**The Maimonidean controversy:**
- In 1232 rabbis led by Yonah Gerondi and Shlomo of Montpellier banned the study of philosophy, including the Guide and Sefer HaMadda. Rambam's books were later burned (1232/33) by Dominicans; whether anti-Maimonideans instigated this is historically "more than unclear". In 1305 the Rashba (Shlomo ibn Aderet) issued a local ban on studying Greek physics and metaphysics before age 25. The Meiri responded with a counter-ban, and Yedaiah Bedersi with a "Letter of Apology" — [Wikipedia, Maimonidean controversy](https://en.wikipedia.org/wiki/Maimonidean_controversy).
- Rabbeinu Yonah (1180–1263) signed the 1233 ban. According to his pupil Hillel of Verona he instigated the Paris burning. After the 1242 burning of the Talmud he publicly recanted at Montpellier — [Wikipedia, Jonah Gerondi](https://en.wikipedia.org/wiki/Jonah_Gerondi).
- Abba Mari's *Minchat Kenaot* (Montpellier, 1304) preserves the correspondence. It is on Sefaria (Pressburg 1838 edition, Public Domain) — [Minchat Kenaot idx](https://www.sefaria.org/api/v2/raw/index/Minchat_Kenaot), [he.wiki on Moreh](https://he.wikipedia.org/wiki/מורה_הנבוכים).

#### E. Ethics and piety (Mussar literature before the Mussar movement)

| Work (Hebrew) | Author, dates, place | Content and structure | Citation / Sefaria pattern | Sources |
|---|---|---|---|---|
| Sha'arei Teshuvah (שערי תשובה), Sefer HaYirah, Iggeret HaTeshuvah | Rabbeinu Yonah of Gerona (1180–1263, d. Toledo) | Sha'arei Teshuvah first printed at Fano in 1505 together with Sefer HaYirah. Sefer HaYirah was already printed in 1490; Iggeret HaTeshuvah in Kraków, 1586. All "still popular among Orthodox Jewish scholars" | Gate:section ("Sha'arei Teshuvah 1:10"). Sefaria: Chapter>Paragraph | [Wikipedia](https://en.wikipedia.org/wiki/Jonah_Gerondi), [idx](https://www.sefaria.org/api/v2/raw/index/Sha'arei_Teshuvah) |
| Sefer Chasidim (ספר חסידים) | Attributed to Yehuda HeChasid of Regensburg (d. 1217); layers from Shmuel of Speyer and Elazar of Worms; Rhineland, late 12th–early 13th c. | Ethics, asceticism, custom. Printed since 1538 (Bologna). Parma manuscript edited by Wistinetzki (1891). Numbering differs: Basel edition 1,172 paragraphs, last edition 1,903 | Siman; **state the edition** (Bologna vs. Parma). Sefaria: Siman>Paragraph (filed under Halakhah) | [Wikipedia](https://en.wikipedia.org/wiki/Sefer_Hasidim), [idx](https://www.sefaria.org/api/v2/raw/index/Sefer_Chasidim) |
| Orchot Tzaddikim (אורחות צדיקים) | Anonymous, 15th c. Germany; originally titled Sefer HaMiddot | Yiddish translation printed Isny 1542; Hebrew Prague 1581. Structured on Ibn Gabirol's *Tikkun Middot*; draws on Rambam, Sha'arei Teshuvah and Chovot | Gate (sha'ar) by trait. Sefaria: Gate>Paragraph | [Wikipedia](https://en.wikipedia.org/wiki/Orchot_Tzaddikim), [idx](https://www.sefaria.org/api/v2/raw/index/Orchot_Tzadikim) |
| Sefer HaYashar (ספר הישר, ethical) | Sefaria: c. 1300, Spain | Ethics | Sefaria: Chapter>Paragraph | [idx](https://www.sefaria.org/api/v2/raw/index/Sefer_HaYashar) |
| Menorat HaMaor (מנורת המאור): Aboab's | Yitzchak Aboab I (fl. c. 1300, Toledo) | Aggadic anthology in seven *nerot* ("lamps"), subdivided into parts and chapters | Ner:kelal:… — **not the Sefaria text** | [Wikipedia](https://en.wikipedia.org/wiki/Menorat_ha-Maor) |
| Menorat HaMaor: Al-Nakawa's | Yisrael al-Nakawa (Toledo, 1391; Enelow ed. 1929–34) | Topical chapters (Charity, Prayer, Repentance, Humility, …) | Sefaria "Menorat HaMaor" | [idx](https://www.sefaria.org/api/v2/raw/index/Menorat_HaMaor) |
| Kad HaKemach (כד הקמח) | Rabbeinu Bachya ben Asher | Constantinople 1515; 60 chapters in alphabetical order | Topic nodes (Faith, Love, …) | [Wikipedia](https://en.wikipedia.org/wiki/Bahya_ben_Asher), [idx](https://www.sefaria.org/api/v2/raw/index/Kad_HaKemach) |
| Sefer HaChinukh (ספר החינוך) | Anonymous "Levite of Barcelona", 13th c. The attribution to R. Aharon HaLevi is rejected by scholars; alternatives proposed include Pinchas HaLevi (Ta-Shma) | The 613 mitzvot in the order of the parashot. Each mitzvah has a philosophical "shoresh" (root) plus halakha. Editio princeps Venice 1523. Before Frankfurt 1783, editions printed the mitzvot in Rambam's order, so numbering can differ by edition | Mitzvah number. Sefaria: Mitzvah>Paragraph | [Wikipedia](https://en.wikipedia.org/wiki/Sefer_ha-Chinuch), [idx](https://www.sefaria.org/api/v2/raw/index/Sefer_HaChinukh) |
| Iggeret HaRamban (אגרת הרמב"ן) | Attributed to Ramban; Sefaria dates it 1267, Acre | Ethical letter to his son | Paragraph | [idx](https://www.sefaria.org/api/v2/raw/index/Iggeret_HaRamban) |
| Reishit Chokhmah (ראשית חכמה) | Eliyahu de Vidas, 16th c.; one of Cordovero's main disciples in Safed | Kabbalistic mussar "based largely on the Zohar"; "has continued to be popular ever since its publication". Sefaria's nodes: Gate of Fear, Love, Repentance, Holiness, Humility, then shorter chapters (Mitzvot, Raising Children, Honest Commerce …) | Gate:chapter. Sefaria files it under Kabbalah / Other Kabbalah Works | [Wikipedia](https://en.wikipedia.org/wiki/Reshit_Chochmah), [Wikipedia, Vital (Cordovero's disciples)](https://en.wikipedia.org/wiki/Chaim_Vital), [idx](https://www.sefaria.org/api/v2/raw/index/Reshit_Chokhmah) |
| Shnei Luchot HaBrit, "Shelah" (שני לוחות הברית) | Yeshayahu HaLevi Horowitz, c. 1555 Prague – 1630 Tiberias | Encyclopedic: ritual, ethics, mysticism. First published 1648 by his son Shabtai; abridged 1683 | By named section (Toldot Adam; Asara Ma'amarot; Sha'ar HaOtiyot; Torah SheBikhtav …) | [Wikipedia](https://en.wikipedia.org/wiki/Isaiah_Horowitz), [idx](https://www.sefaria.org/api/v2/raw/index/Shenei_Luchot_HaBerit) |
| Kav HaYashar (קב הישר) | Tzvi Hirsch Kaidanover | Frankfurt, 1705 | Chapter | [ver](https://www.sefaria.org/api/texts/versions/Kav_HaYashar) |
| Shevet Mussar (שבט מוסר) | Eliyahu HaKohen HaItamari (Izmir) | Sefaria dates it 1712 (Wilhermsdorf 1738 edition) | Chapter | [idx](https://www.sefaria.org/api/v2/raw/index/Shevet_Musar) |
| Maharal of Prague: Gur Aryeh (1578); Gevurot Hashem (Kraków 1582); Derekh Chaim (on Avot, Kraków 1589); Derashot (1589/1593); Netivot Olam (1595–96); Be'er HaGolah (1598); Netzach Yisrael (1599); Tiferet Yisrael (Venice 1599); Or Chadash and Ner Mitzvah (1600) | Yehuda Loew ben Bezalel, c. 1524 (birth year disputed) – 1609; Mikulov, Prague, Poznań | Ethics and philosophy of aggadah. Opposed pilpul; Be'er HaGolah responds to Azariah de Rossi | Work:chapter; Netivot Olam by netiv:chapter; Be'er HaGolah by be'er ("Well 1–7"). Derekh Chaim is filed on Sefaria as "Derekh Chayyim" under Mishnah / Acharonim on Mishnah (intro + opening-mishnah node + chapters) | [Wikipedia](https://en.wikipedia.org/wiki/Judah_Loew_ben_Bezalel), [Netivot Olam idx](https://www.sefaria.org/api/v2/raw/index/Netivot_Olam), [Derekh Chayyim idx](https://www.sefaria.org/api/v2/raw/index/Derekh_Chayyim) |
| Ramchal: Mesillat Yesharim (1740; a 1738 manuscript is in dialogue form); Derekh Hashem (c. 1736; 4 parts); Da'at Tevunot; Ma'amar HaIkkarim; Kalach Pitchei Chokhmah | Moshe Chaim Luzzatto, 1707 Padua – 1746 Acre | Mesillat Yesharim follows R. Pinchas ben Yair's ladder (Torah, watchfulness, alacrity … holiness). Derekh Hashem is systematic theology: Creator; providence; soul and prophecy; divine service | MY chapter ("Mesillat Yesharim 1"). DH part:chapter:paragraph ("Derekh Hashem, Part One, On the Creator 1"). Da'at Tevunot: Chapter>Paragraph (Sefaria files it under Kabbalah) | [Wikipedia, MY](https://en.wikipedia.org/wiki/Mesillat_Yesharim), [Wikipedia, DH](https://en.wikipedia.org/wiki/Derech_Hashem), [Wikipedia, Ramchal](https://en.wikipedia.org/wiki/Moshe_Chaim_Luzzatto), [idx](https://www.sefaria.org/api/v2/raw/index/Derekh_Hashem) |

#### F. Kabbalah

| Work (Hebrew) | Author / date | Structure, citation, notes | Sefaria | Sources |
|---|---|---|---|---|
| Sefer Yetzirah (ספר יצירה) | Traditionally ascribed to Avraham (or R. Akiva); origin debated, most contemporary scholars date it to the Talmudic period | 32 paths: 10 sefirot + 22 letters. Editio princeps Mantua 1562 printed two recensions. Four version families: short, long, Saadia, Gra. Cite chapter:mishnah and **state the version** | "Sefer Yetzirah" and "Sefer Yetzirah Gra Version" (Chapter>Mishnah); Saadia's commentary (written 931) also on Sefaria | [Wikipedia](https://en.wikipedia.org/wiki/Sefer_Yetzirah), [SEP, Saadya](https://plato.stanford.edu/entries/saadya/), [idx](https://www.sefaria.org/api/v2/raw/index/Sefer_Yetzirah) |
| Sefer HaBahir (ספר הבהיר) | Attributed to R. Nechunya ben HaKanah; scholars consider it pseudepigraphic, composed in Provence in the 12th c.; Ronit Meroz argues some elements go back to 10th-century Babylonia | First printed Amsterdam 1651; critical edition Abrams 1994. Cite by section (siman/§) | Siman | [Wikipedia](https://en.wikipedia.org/wiki/Bahir), [idx](https://www.sefaria.org/api/v2/raw/index/Sefer_HaBahir) |
| Zohar (ספר הזוהר) with Zohar Chadash and Tikkunei Zohar | Traditional attribution: R. Shimon bar Yochai. Publicized by Moshe de León (c. 1240–1305). Modern scholarship: de León c. 1280–1286 (Scholem), or a circle (Liebes), or gradual composition from the 11th–14th c. (Meroz, Elior). Ra'aya Meheimna and Tikkunim are later (14th c.) | Aramaic. Tikkunei Zohar was first printed in Mantua in 1557. The main body appeared in Cremona 1558/59 (one volume), Mantua 1558–1560 (three volumes) and Salonika 1597 (two volumes), each with somewhat different texts. Parts include Idra Rabba, Idra Zuta, Sifra di-Tzni'uta, Midrash HaNe'elam and Ra'aya Meheimna (distributed by parasha). Tikkunei Zohar, printed as a separate book, has 70 tikkunim, each beginning with an explanation of the word *Bereshit*, plus 11 more. **Citation:** the Zohar is conventionally cited by Mantua volume and folio ("Zohar III:127a") or by parasha and folio ("Zohar, Naso 127a"); Tikkunei Zohar by the folios of the Ortakoy (Constantinople) 1719 edition. Wikipedia marks this citation paragraph "citation needed" | Zohar by parasha + Mantua "Daf" alt-struct; Tikkunei Zohar by daf; Zohar Chadash by parasha | [Wikipedia](https://en.wikipedia.org/wiki/Zohar), [he.wiki](https://he.wikipedia.org/wiki/ספר_הזוהר), [Zohar idx](https://www.sefaria.org/api/v2/raw/index/Zohar) |
| Sha'arei Orah (שערי אורה) | Yosef Gikatilla, b. Medinaceli 1248 – d. after 1305; student of Abulafia | Written before 1293: a systematic exposition of the sefirot and divine names, one gate per sefirah. Luria called it "a key"; the Gra recommended it; Latin translation *Portae Lucis* 1516 | Gates by sefirah | [Wikipedia](https://en.wikipedia.org/wiki/Joseph_Gikatilla), [idx](https://www.sefaria.org/api/v2/raw/index/Sha'arei_Orah) |
| Ramak: Pardes Rimonim (פרדס רמונים), Tomer Devorah (תומר דבורה), Or Ne'erav | Moshe Cordovero, Safed; d. 27 June 1570 | Pardes Rimonim (Sefaria: 1548, Safed) is a systematic summa, cited sha'ar:perek. Tomer Devorah is ethics as imitation of the sefirot | Pardes: Gate>Chapter>Paragraph. Tomer Devorah: Chapter>Paragraph | [Wikipedia, Vital](https://en.wikipedia.org/wiki/Chaim_Vital), [Pardes idx](https://www.sefaria.org/api/v2/raw/index/Pardes_Rimmonim), [Tomer Devorah idx](https://www.sefaria.org/api/v2/raw/index/Tomer_Devorah) |
| Lurianic corpus: Etz Chaim (עץ חיים), Shemonah She'arim, Pri Etz Chaim, Sha'ar HaGilgulim, Sha'ar HaKavanot, Sha'arei Kedusha | Arizal, Yitzchak Luria (1534–1572), via Chaim Vital (Safed 1542 – Damascus 1620) | Luria left almost nothing in writing; Vital recorded his teachings. The first printed edition was the eight-volume *Shemonah She'arim*, which "some Kabbalists still use … in the Sephardi world". *Etz Chaim* is the better-known, systematically arranged recension, with ritual material separated into *Pri Etz Chaim* | "Sefer Etz Chaim" (Shaar HaKlalim + Gate>Chapter>Paragraph) and individual gates (Sha'ar HaHakdamot, HaKavanot, HaGilgulim, HaPesukim, Ma'amarei Rashbi/Razal, Ruach HaKodesh, HaMitzvot) | [Wikipedia, Vital](https://en.wikipedia.org/wiki/Chaim_Vital), [Wikipedia, Gikatilla (Luria dates)](https://en.wikipedia.org/wiki/Joseph_Gikatilla), [Etz Chaim idx](https://www.sefaria.org/api/v2/raw/index/Sefer_Etz_Chaim) |
| Rashash (boundary figure): Siddur HaKavvanot; Rehovot HaNahar; Nahar Shalom; Emet VeShalom | Shalom Sharabi, b. 1720 in Sharab, Yemen; d. 1777 (10 Shevat 5537), Jerusalem. Head of the Beit El kabbalist yeshiva (founded 1737 by Gedaliah Hayon) | His siddur ("Siddur HaKavvanot") is "the main siddur used today by Kabbalists for prayer, meditation and Yeshiva study". Chabad calls it "the standard for all [Sephardic] Kabbalists today". Nahar Shalom answers questions from the sages of Tunis. Academic study: Giller, OUP 2008 | Sharabi's works are **not in Sefaria's TOC** (Sefaria's "Rashash" titles are Strashun's Talmud glosses; see the method note) | [Wikipedia, Sharabi](https://en.wikipedia.org/wiki/Shalom_Sharabi), [Wikipedia, Beit El](https://en.wikipedia.org/wiki/Beit_El_Kabbalist_yeshiva), [Giller, OUP](https://academic.oup.com/book/36118), [Chabad](https://www.chabad.org/kabbalah/article_cdo/aid/2444216/jewish/Rabbi-Shalom-Sharabi-The-Rashash.htm) |
| Other pre-1750 Kabbalah on Sefaria | Recanati on the Torah; Ma'arekhet HaElokut; Avodat HaKodesh (Ibn Gabbai); Maggid Meisharim (Karo); Chesed LeAvraham (Azulai, Gaza 1618–22); Shomer Emunim (Ergas, a defense of Kabbalah); Mitpachat Sefarim (Emden, 1733–1767) | — | On Sefaria | [Sefaria TOC API](https://www.sefaria.org/api/index), [Mitpachat Sefarim idx](https://www.sefaria.org/api/v2/raw/index/Mitpachat_Sefarim) |

**Zohar authorship critics and defenders:**
- Critics: Yaakov Emden (*Mitpachat Sefarim*), Elazar Fleckeles, and the Yemenite Dor De'ah movement of R. Yihye Qafih (1849–1931), which firmly rejected Kabbalah. Defenders of antiquity include R. Menachem Mendel Kasher and R. Reuven Margaliot — [he.wiki, Zohar](https://he.wikipedia.org/wiki/ספר_הזוהר).
- Elijah del Medigo's arguments "were echoed by Leon of Modena (d. 1648) in his *Ari Nohem*, by Jean Morin (d. 1659), and by Jacob Emden (d. 1776)". Emden wrote *Mitpachat Sefarim* "in an effort against the remaining adherents of the Sabbatean movement" — [Wikipedia, Zohar](https://en.wikipedia.org/wiki/Zohar).
- Qafih's anti-Zohar book "The Wars of God" (מלחמות השם) is on Sefaria (he.wikisource text, CC-BY-SA) — [Wars of God versions](https://www.sefaria.org/api/texts/versions/The_Wars_of_God).

**The Sabbatean crisis and its effect on Kabbalah:**
- The 1756 Brody assembly, during the Frankist affair, forbade studying Lurianic writings before age 40. Only the Zohar, Shomer Emunim and Cordovero's Pardes Rimonim might be studied from age 30, and only in print, not manuscript. Sabbatean books and mingling with the sect were also banned — [Etzion (translation of the ban)](https://etzion.org.il/en/node/38114). The age-30 exception rests on this single source.
- The Ramchal affair: from about age 20 he claimed a *maggid*. Italian rabbis, alarmed by parallels with Sabbatai Zevi (1626–1676), threatened him with excommunication. He agreed to stop writing the maggid's teachings and teaching mysticism. In 1735 he left for Amsterdam; German rabbis made him sign a disavowal. Moshe Hagiz urged that his writings be burned, and R. Yaakov Poppers (Frankfurt) buried or burned some of them — [Wikipedia, Ramchal](https://en.wikipedia.org/wiki/Moshe_Chaim_Luzzatto).

**Kabbalah in halakha:**
- *Mishnah Berurah* 25:42 quotes the *Knesset HaGedolah* ("Klalei HaPoskim"), which follows Magen Avraham 25:20:
  - Where kabbalists and the Zohar dispute the Gemara and poskim, follow the Gemara and poskim.
  - Where kabbalists are stricter, one should be strict.
  - Where a practice appears only in Kabbalah, "we cannot compel" it.
  - Where Shas and poskim do not state the opposite, follow Kabbalah.
  - Where poskim dispute, "the words of Kabbalah decide".
  - Sources: [Mishnah Berurah 25:42, Sefaria](https://www.sefaria.org/Mishnah_Berurah.25.42); [R. Asher Weiss, "Mishkal HaZohar veHaKabbalah BaHalakha" (PDF)](https://rabbinicalalliance.org/wp-content/uploads/2023/05/Rav-Asher-Weiss-Behar-Bechukosai-5783.pdf).
- Earlier statements of the same principle cited by R. Asher Weiss: Radbaz (Responsa I §§8, 37, 49, 80; IV §36): "wherever you find Kabbalah disputing the Gemara, follow the Gemara and poskim; if not mentioned in Gemara and poskim, follow Kabbalah". Arukh HaShulchan OC 25:29 stresses that kabbalistic practice is never compelled — [R. Asher Weiss PDF](https://rabbinicalalliance.org/wp-content/uploads/2023/05/Rav-Asher-Weiss-Behar-Bechukosai-5783.pdf).
- **Applied cases:**
  - Beit Yosef OC 31 reports that Sephardim stopped donning tefillin on Chol HaMoed after finding Rashbi's (the Zohar's) prohibition: "since our Talmud does not explain this law explicitly, who will vouch for us to transgress … the words of Rashbi". Shulchan Arukh OC 31:2 rules accordingly.
  - In Beit Yosef OC 141 Karo follows the Zohar (the person called to the Torah does not read aloud with the reader). The Rema (Darkhei Moshe) disagrees, holding that the poskim prevail even against the Zohar.
  - Source: [R. Asher Weiss PDF](https://rabbinicalalliance.org/wp-content/uploads/2023/05/Rav-Asher-Weiss-Behar-Bechukosai-5783.pdf).

### Inferences
- **Citation normalization for the skill.** It needs a per-work citation grammar: Kuzari ma'amar:siman; Guide part:chapter; Chovot gate:chapter; Ikkarim ma'amar:chapter; Or Hashem ma'amar:kelal:chapter; Milchamot treatise:chapter; Akeidah gate (sha'ar); Sha'arei Teshuvah gate:siman; Mesillat Yesharim chapter; Zohar volume:folio (Mantua) or parasha:folio; Tikkunei Zohar daf (Ortakoy 1719 pagination); Etz Chaim and Pardes sha'ar:perek; Yalkut remez; Midrash Rabbah parashah:siman. It also needs a translator from these grammars to Sefaria's node names, e.g. "Guide III:17" → "Guide for the Perplexed, Part 3 17" (resolution tests above).
- **Edition-dependent numbering is a recurring retrieval hazard.** It affects Sefer Chasidim (Bologna vs. Parma), Sefer HaChinukh (Rambam order vs. parasha order), Tanchuma (printed vs. Buber), ARN (A vs. B), Sefer Yetzirah (short/long/Saadia/Gra) and Menorat HaMaor (Aboab vs. Al-Nakawa). The skill should carry an edition field with every citation.
- **Authority ranking.** Tanakh and Chazal (Talmud aggadah, midrash) rank above Rishonim, and Rishonim above Acharonim. But for questions of *belief*, the most-cited "canonical" formulations are Rambam (Principles, Hilkhot Yesodei HaTorah/Teshuvah), Kuzari, Chovot HaLevavot, Ramban, Maharal and Ramchal, and Kabbalistic sources carry community-dependent weight.
- **Kabbalistic sources in halakha.** Their weight should be modeled with the Knesset HaGedolah / Mishnah Berurah 25:42 rule set rather than treated as binding or as irrelevant.
- **Name collisions need an alias table.** A query for "Rashash" should resolve to Sharabi in a Kabbalah context but to Strashun on Sefaria's Talmud shelf. "Torat Hashem Temimah" is not "Torah Temimah", "Menorat HaMaor" has two authors, and "Sefer HaYashar" names two different works. Sefaria also files some thought works under other shelves: Derekh Chayyim under Mishnah, Sefer HaChinukh under Halakhah, Sefer Chasidim under Halakhah, and Reishit Chokhmah and Da'at Tevunot under Kabbalah.

### Gaps
- **Not verified in this session:**
  - Tomer Devorah's first printing (commonly Venice 1588).
  - Ramak's birth year (commonly 1522).
  - The editors of Etz Chaim (commonly R. Meir Poppers) and of Shemonah She'arim (commonly R. Shmuel Vital).
  - Reishit Chokhmah's dates (commonly written 1575, printed Venice 1579).
  - The authorship and attribution of the ethical Sefer HaYashar (sometimes linked to Rabbeinu Tam).
  - Doubts about whether Ramban wrote Iggeret HaRamban.
  - The date of the Arabic original of Ma'amar Techiyat HaMetim (commonly 1191).
  - The first printing of Sharabi's *Nahar Shalom*. A Salonika 1806 date appeared in my earlier notes, but none of the pages re-checked (Wikipedia, Chabad, Beit El) confirms it, so it is dropped.
- **Not researched:** R. Moshe Taku's *Ketav Tamim* (an Ashkenazi defense of anthropomorphic readings against Saadia and Rambam). Treat any claims about it as unverified.
- **Ibn Daud date conflict:** Wikipedia's "published in 1168" for the Exalted Faith conflicts with the c. 1160 often cited; I found no second source. The same article's infobox gives his birthplace as Toledo, while its text says Córdoba.
- **Zohar citation convention:** the Wikipedia paragraph describing it (Mantua for the Zohar, Ortakoy 1719 for Tikkunei Zohar) is tagged "citation needed". It matches Sefaria's Mantua-based "Daf" structure for the Zohar, but I found no independent bibliographic source for the Ortakoy claim.
- **Sefaria metadata cautions:** Sefaria's composition-date fields are sometimes coarse or questionable (e.g., Yalkut Shimoni is given as "1100"), so they should not be used as authoritative dates. Sefaria's "Daf" alt-structure for the Zohar resolved only with a segment number ("Zohar 1:15a:1"). Whether "Zohar 1:15a" works on other endpoints (e.g., the linker) was not tested.

## Which hold authority or central curricular status in today's traditional communities (Lithuanian yeshivot, Chassidic, Sephardi, Religious Zionist), and where do they disagree doctrinally?

### Takeaway
Some works are shared across communities: Mesillat Yesharim, Chovot HaLevavot, Sha'arei Teshuvah, Rambam's Hilkhot Teshuvah and Yesodei HaTorah, Derekh Hashem and Ein Yaakov. Emphases then divide. Lithuanian yeshivot centre on Mussar texts and rarely study the Guide. Chassidim lean on the Shelah, Or HaChaim, Zohar and Lurianic Kabbalah. Sephardi practice gives the Zohar halakhic weight where the Talmud is silent and keeps Lurianic and Rashash prayer intentions. Religious Zionist yeshivot make the Kuzari a foundational text and are more open to the Guide.
The main doctrinal fault lines are:
- whether there are binding dogmas (Rambam's 13 vs. Crescas, Albo and Abarbanel);
- providence (Rambam: proportional to intellect; Ramban: hidden miracles and special care for the pious);
- divine foreknowledge vs. free will;
- the nature of the World to Come vs. resurrection;
- the reasons for the commandments;
- philosophy vs. Kabbalah, including the Zohar's antiquity and halakhic weight.

### Cited Findings

#### Standing by community
- **Lithuanian / Haredi yeshiva world:**
  - Mesillat Yesharim is "widely learned in virtually every yeshiva since formal study of musar texts was introduced to the yeshiva curriculum by the Musar movement" — [Wikipedia, Mesillat Yesharim](https://en.wikipedia.org/wiki/Mesillat_Yesharim). Salanter placed it at the centre of the Musar curriculum in major Eastern European yeshivot, and the Vilna Gaon reportedly praised it highly — [Wikipedia, Ramchal](https://en.wikipedia.org/wiki/Moshe_Chaim_Luzzatto).
  - The 19th-century Musar movement "established musar learning as a regular part of the curriculum in the Lithuanian Yeshiva world". The same article calls Mesillat Yesharim "perhaps the most important work of Musar literature of the post-medieval period" — [Wikipedia, Musar literature](https://en.wikipedia.org/wiki/Musar_literature).
  - Derekh Hashem later "became an authoritative guide to Jewish theology" — [Wikipedia, Ramchal](https://en.wikipedia.org/wiki/Moshe_Chaim_Luzzatto).
  - Rabbeinu Yonah's works remain "still popular among Orthodox Jewish scholars" — [Wikipedia, Jonah Gerondi](https://en.wikipedia.org/wiki/Jonah_Gerondi).
  - Haredi yeshivot rarely study the Guide; some Zionist yeshiva rabbis recommend it only after a certain age or level — [he.wiki, Moreh](https://he.wikipedia.org/wiki/מורה_הנבוכים).
- **Chassidic:**
  - The Shelah "has had a profound influence … notably, on the early Hasidic movement, including the Baal Shem Tov". Shneur Zalman of Liadi was called a "Shelah Yid" — [Wikipedia, Isaiah Horowitz](https://en.wikipedia.org/wiki/Isaiah_Horowitz).
  - The Or HaChaim's commentary "became popular also with the Hasidim", and ibn Attar is "highly regarded in Hassidic Judaism" — [Wikipedia, Ibn Attar](https://en.wikipedia.org/wiki/Chaim_ibn_Attar).
  - R. Nachman of Breslov opposed study of the Guide — [he.wiki, Moreh](https://he.wikipedia.org/wiki/מורה_הנבוכים).
- **Sephardi / Mizrahi:**
  - Beit Yosef and Shulchan Arukh OC 31:2 follow the Zohar where the Talmud is silent (no tefillin on Chol HaMoed), and Sephardi custom changed accordingly — [R. Asher Weiss PDF](https://rabbinicalalliance.org/wp-content/uploads/2023/05/Rav-Asher-Weiss-Behar-Bechukosai-5783.pdf).
  - Sephardi kabbalists still use the *Shemonah She'arim* recension of Vital — [Wikipedia, Vital](https://en.wikipedia.org/wiki/Chaim_Vital).
  - The Rashash's siddur is "the main siddur used today by Kabbalists for prayer, meditation and Yeshiva study" — [Wikipedia, Sharabi](https://en.wikipedia.org/wiki/Shalom_Sharabi). Chabad calls him "the father of all contemporary Sephardic kabbalists" — [Chabad](https://www.chabad.org/kabbalah/article_cdo/aid/2444216/jewish/Rabbi-Shalom-Sharabi-The-Rashash.htm). The Beit El yeshiva's infobox lists R. Yisrael Avi'hai as rosh yeshiva — [Wikipedia, Beit El](https://en.wikipedia.org/wiki/Beit_El_Kabbalist_yeshiva).
  - Ein Yaakov is studied in daily synagogue classes, "especially treasured by laborers" — [Wikipedia, Ein Yaakov](https://en.wikipedia.org/wiki/Ein_Yaakov).
  - Aboab's Menorat HaMaor "contributed probably more than any other medieval book to the popularization of rabbinical lore" — [Wikipedia, Aboab](https://en.wikipedia.org/wiki/Menorat_ha-Maor).
  - Ibn Attar was born in Salé, and his family fled to Meknes when he was nine. Wikipedia calls him "arguably … one of the most prominent Rabbis of Morocco" — [Wikipedia, Ibn Attar](https://en.wikipedia.org/wiki/Chaim_ibn_Attar).
- **Yemenite:**
  - Midrash HaGadol is a Yemenite compilation, "probably well known to the Yemenite Jews" before Europe discovered it — [Wikipedia, Midrash HaGadol](https://en.wikipedia.org/wiki/Midrash_HaGadol).
  - Kafih's Hebrew translation of the Guide relied mainly on Yemenite manuscripts — [he.wiki, Moreh](https://he.wikipedia.org/wiki/מורה_הנבוכים).
  - The Dor De'ah movement of R. Yihye Qafih (1849–1931) "firmly rejected Kabbalah" (דחתה בתוקף את הקבלה) — [he.wiki, Zohar](https://he.wikipedia.org/wiki/ספר_הזוהר).
- **The Zohar's authorship as a live question in Orthodox circles** (Wikipedia's "Modern religious views" section; each claim carries its own footnote there):
  - Treated it as authentic: Yechiel Michel Epstein, Yisrael Meir Kagan, Menachem Mendel Kasher, Aryeh Kaplan and Chaim Kanievsky. Moshe Feinstein wrote in 1953 that "the Zohar and Tikkunim are the words of the Tannaim".
  - Did not, or allowed otherwise: Eliyahu Dessler accepted the possibility of 13th-century composition. Gedaliah Nadel held it acceptable to believe it is not genuine. Joseph B. Soloveitchik "apparently dismissed" its antiquity. Meir Mazuz accepts Emden's arguments.
  - Ovadia Yosef held that Orthodox Jews should accept its antiquity in practice, on medieval precedent, "but agreed that rejecting it is rational and religiously valid".
  - Source: [Wikipedia, Zohar](https://en.wikipedia.org/wiki/Zohar).
- **Religious Zionist:**
  - Rav Kook taught the Kuzari at Merkaz HaRav, and his son R. Tzvi Yehuda valued it highly. Their students established regular, systematic Kuzari study in Religious Zionist yeshivot — [he.wiki, Kuzari](https://he.wikipedia.org/wiki/ספר_הכוזרי).
  - A yeshiva.org.il essay reports that the first texts studied systematically in such yeshivot are the Kuzari and Mesillat Yesharim. A proposed curriculum lists the Kuzari, Emunot ve-De'ot, Chovot HaLevavot, Ikkarim and the Guide (per search-result summary; not fetched directly) — [yeshiva.org.il 47462](https://www.yeshiva.org.il/midrash/47462), [yeshiva.org.il 31564](https://www.yeshiva.org.il/midrash/31564).
  - Rav Kook defended the Guide against R. Ze'ev Ya'avetz's criticism — [he.wiki, Moreh](https://he.wikipedia.org/wiki/מורה_הנבוכים).
- **Modern Orthodox / academic:**
  - Marc Shapiro's *The Limits of Orthodox Theology* (Littman, 2004) argues that the 13 Principles were "widely discussed, disputed and even dismissed by mainstream Orthodox authorities". Responses include a sharp review by R. Herschel Grossman and an objection by R. J. David Bleich that rejected past views are not relevant today — [AJS Review (Rothstein)](https://www.cambridge.org/core/journals/ajs-review/article/marc-b-shapiro-the-limits-of-orthodox-theology-maimonides-thirteen-principles-reappraised-the-littman-library-of-jewish-civilization-oxford-oxford-university-press-2004-221-pp/9C4EAB7E70036B57A425206932142CDC), [Forward](https://forward.com/news/6488/author-challenges-rambam-s-principles/), [Grossman](https://irrationalistmodoxism.substack.com/p/the-limits-of-academic-criticism).

#### Doctrinal debates (with primary loci)
1. **Principles of faith:**
   - Rambam: 13 *yesodot*; anyone who undermines one is a *min* and *apikoros* — [Perek Chelek, Sefaria](https://www.sefaria.org/Rambam_on_Mishnah_Sanhedrin.10.1).
   - Crescas: arranges Or Hashem against the 13 (God's existence; six foundations; obligatory and open beliefs). He argues philosophy can prove God's existence but not God's uniqueness — [SEP, Crescas](https://plato.stanford.edu/entries/crescas/).
   - Albo: three fundamentals (existence of God, revelation, reward and punishment) + 8 derivative principles + 6 dogmas, "in contrast to the Maimonidean scheme of thirteen principles and Crescas's six" — [Wikipedia, Albo](https://en.wikipedia.org/wiki/Joseph_Albo).
   - Abarbanel: defends the 13 for twenty-two chapters, then argues "Judaism has no dogmas whatsoever". Kellner argues that Rambam, Crescas and Albo used "principle" in dogmatic, analytic and geometric senses respectively — [Haifa record of Kellner's translation](https://cris.haifa.ac.il/en/publications/principles-of-faith-rosh-amanah/), [Kellner, *Dogma*, Cambridge](https://www.cambridge.org/core/books/dogma-in-medieval-jewish-thought/isaac-abravanel/B37183E6649BD8009002A216C9AB9CB0).
2. **Divine providence:**
   - Rambam: "providence follows the intellect and is attached to it" (ההשגחה נמשכת אחר השכל). Individual providence over humans is proportional to each person's human perfection; other species receive only general providence — [Guide III:17](https://www.sefaria.org/Guide_for_the_Perplexed%2C_Part_3.17), [Guide III:18](https://www.sefaria.org/Guide_for_the_Perplexed%2C_Part_3.18).
   - Ramban: God's providence in the lower world preserves the species, "but with His pious ones He sets His heart to know each individually" — [Ramban on Genesis 18:19](https://www.sefaria.org/Ramban_on_Genesis.18.19). Elsewhere he grounds the Torah's promises of reward and punishment in "hidden miracles" (הנסים הנסתרים) — [Ramban on Exodus 13:16](https://www.sefaria.org/Ramban_on_Exodus.13.16).
   - Ralbag: providence is primarily general, over species, reaching individuals only incidentally — [SEP, Gersonides](https://plato.stanford.edu/entries/gersonides/).
3. **Foreknowledge and free will:**
   - Saadia: freedom is compatible with foreknowledge because divine knowledge is beyond time — [SEP, Saadya](https://plato.stanford.edu/entries/saadya/).
   - Rambam: God's knowledge is identical with His essence, and "just as man cannot grasp the Creator's true nature, so he cannot grasp His knowledge" — [Hilkhot Teshuvah 5:5](https://www.sefaria.org/Mishneh_Torah%2C_Repentance.5.5).
   - Ralbag: God knows particulars only as ordered, and future contingents "not at all" — [SEP, Gersonides](https://plato.stanford.edu/entries/gersonides/).
   - Crescas: deterministic; there is no uncaused choice — [SEP, Crescas](https://plato.stanford.edu/entries/crescas/).
   - Louis Jacobs frames three medieval views: Rambam, Ralbag, Crescas — [Wikipedia, Jewish principles of faith](https://en.wikipedia.org/wiki/Jewish_principles_of_faith).
4. **Reward, the World to Come, resurrection, Messiah:**
   - Saadia devotes separate treatises to resurrection (a "second creation"; he rejects reincarnation), redemption and the World to Come — [SEP, Saadya](https://plato.stanford.edu/entries/saadya/).
   - Rambam was accused of denying resurrection (the controversy of 1202–1204). His Treatise on Resurrection was translated amid that dispute — [SEP, Ibn Tibbon](https://plato.stanford.edu/entries/tibbon/).
   - Ramban's Sha'ar HaGemul argues at length that the World to Come is the perfected, post-resurrection world, not the soul-only Gan Eden of Rambam's scheme. These are secondary popular sources; check the text — [Jewish Standard](https://jewishstandard.timesofisrael.com/questions-column-3/), [moshiach.com](https://moshiach.com/learn/what-will-happen/nachmanides-radical-new-world/), [Sha'ar HaGemul, Sefaria](https://www.sefaria.org/Sha'ar_HaGemul_of_the_Ramban.1).
   - On the Messiah, Rambam rules that the messianic king need not perform signs or wonders or revive the dead (citing R. Akiva and Bar Koziba) — [Hilkhot Melakhim 11:3](https://www.sefaria.org/Mishneh_Torah%2C_Kings_and_Wars.11.3).
   - Abarbanel's messianic trilogy (1496–1498) was addressed to the Spanish exiles — [Jewish Encyclopedia](https://www.jewishencyclopedia.com/articles/631-abravanel-abarbanel), [Sefaria, Mashmia Yeshuah](https://www.sefaria.org/Mashmia_Yeshuah).
5. **Reasons for the commandments:**
   - Saadia divides the commandments into rational and revealed — [SEP, Saadya](https://plato.stanford.edu/entries/saadya/).
   - Guide III explains the 613 commandments in 14 classes — [Wikipedia, Guide](https://en.wikipedia.org/wiki/The_Guide_for_the_Perplexed).
   - Ramban rejects Rambam's explanation of sacrifices as a remedy for idolatrous beliefs: "they are words of nonsense (דברי הבאי) … they make the table of God polluted" — [Ramban on Leviticus 1:9](https://www.sefaria.org/Ramban_on_Leviticus.1.9).
   - Sefer HaChinukh gives a "shoresh" (root reason) for every mitzvah — [Wikipedia](https://en.wikipedia.org/wiki/Sefer_ha-Chinuch).
6. **Philosophy vs. Kabbalah:**
   - Bans and counter-bans: 1232, 1305 — [Wikipedia, Maimonidean controversy](https://en.wikipedia.org/wiki/Maimonidean_controversy).
   - Gikatilla tried to reconcile philosophy with Kabbalah ("declaring that the latter is the foundation of the former") — [Wikipedia, Gikatilla](https://en.wikipedia.org/wiki/Joseph_Gikatilla).
   - The Zohar-antiquity dispute (Emden, Qafih and others vs. Kasher, Margaliot) — [he.wiki, Zohar](https://he.wikipedia.org/wiki/ספר_הזוהר).
   - The halakhic weight of Kabbalah: Karo vs. Rema — [R. Asher Weiss PDF](https://rabbinicalalliance.org/wp-content/uploads/2023/05/Rav-Asher-Weiss-Behar-Bechukosai-5783.pdf).
7. **Anthropomorphism:**
   - Rambam devotes the opening of Guide I to biblical terms for God as homonyms — [Wikipedia, Guide](https://en.wikipedia.org/wiki/The_Guide_for_the_Perplexed).
   - He codifies as a *min* "one who says there is one Master but He is a body and has form" — [Hilkhot Teshuvah 3:7](https://www.sefaria.org/Mishneh_Torah%2C_Repentance.3.7).
   - The Raavad objected to making incorporeality a dogma that turns corporealists into heretics — [Wikipedia, Guide](https://en.wikipedia.org/wiki/The_Guide_for_the_Perplexed), [Wikipedia, Maimonidean controversy](https://en.wikipedia.org/wiki/Maimonidean_controversy).
   - HaLevi opposed corporeality but thought it wrong to reject all sensuous anthropomorphic concepts — [Wikipedia, Kuzari](https://en.wikipedia.org/wiki/Kuzari).

### Inferences
- **Hedging on dogma.** When the skill answers "what must a Jew believe", it should present Rambam's 13 as the most widely recognized formulation and note the Crescas/Albo/Abarbanel alternatives. Given Shapiro's documentation and the Bleich/Grossman responses, it should avoid presenting any formulation as uncontested.
- **Community-aware ranking.** The same question about providence, reincarnation, or kabbalistic practice may properly be answered from different primary sources depending on the user's community: Ramban, Zohar and Ari for Sephardi and Chassidic users; Rambam and the Kuzari for some Religious Zionist and Yemenite users. The skill should name the school rather than average across schools.
- **Halakhic weight of the Zohar.** For practice questions, the Knesset HaGedolah / Mishnah Berurah rules give a defensible default. The skill should flag the Karo/Rema divergence (Sephardi vs. Ashkenazi defaults).

### Gaps
- I found no source that documents Maharal's curricular role in Chassidic or Religious Zionist yeshivot. The English Wikipedia article does not discuss his influence on Hasidism, Rav Kook or R. Hutner.
- I did not verify R. Ovadia Yosef's stated position that halakha does not follow the Zohar (Halichot Olam introduction). The only source surfaced was a forum post via search.
- The Religious Zionist curricular claims rest on search summaries of yeshiva.org.il pages; I did not fetch the pages themselves.
- I did not research the content of the Raavad's gloss on Hilkhot Teshuvah 5:5 (foreknowledge); a Sefaria lookup under "Raavad on Mishneh Torah, Repentance" returned 404.

## What English and Hebrew translations exist, and which are freely licensed or on Sefaria?

### Takeaway
Translations of the Judeo-Arabic classics run in three generations. Medieval Ibn Tibbon versions are public domain and are on Sefaria or Wikisource. Kafih's and Schwarz's 20th–21st-century translations from the Arabic are copyrighted and absent from Sefaria. Modern English translations (Pines, Kogan, Pritzker Zohar, Feldman, Weiss) are generally not openly licensed.
Sefaria nonetheless carries a substantial openly licensed layer: public-domain English (Friedländer's Guide, Hirschfeld's Kuzari, Hyamson's Chovot, Gorfinkle, Glick, the 1933 Soncino Zohar); CC-BY translations (Chavel's Ramban, Husik's Ikkarim, Sebag, Munk, Cohen, Townsend/Berman, the Sefaria Midrash Rabbah); and CC0 Sefaria translations (Nataf's Sha'arei Teshuvah, Sefer HaChinukh and Tomer Devorah). Many Hebrew base texts are licensed CC-BY-NC (Torat Emet) or are of unknown status.

### Cited Findings

#### Judeo-Arabic works: Hebrew and English translations

| Work | Medieval Hebrew | Modern Hebrew | English | Sources |
|---|---|---|---|---|
| Moreh Nevukhim | Samuel ibn Tibbon (1204); Yehuda al-Harizi (considered inferior but more readable) | Aharon Mani (1957); Yosef Kafih (Mossad HaRav Kook; 1972 per he.wiki, 1977 per en.wiki — conflict); Michael Schwarz (Tel Aviv Univ. 2002; won the Israel Prize); Hillel Gershuni (Mif'al Mishneh Torah, ed. Yochai Makbili, 2018–2021, 3 vols); Lefin (partial, c. 1831) | Friedländer (1881, 3 vols; one-volume revision 1904); Chaim Rabin (1952, abridged); Shlomo Pines (1963, 2 vols, essay by Leo Strauss); Lenn E. Goodman and Phillip I. Lieberman (2024) | [en.wiki](https://en.wikipedia.org/wiki/The_Guide_for_the_Perplexed), [he.wiki](https://he.wikipedia.org/wiki/מורה_הנבוכים) |
| Kuzari | Yehuda ibn Tibbon (1170 per he.wiki; first printed Fano 1506); Yehuda ibn Cardinal (fragments) | Yehuda Even Shmuel (Dvir 1972; interpretive and reorders some chapters); Yosef Kafih (1997); Yitzchak Shilat (2010); Michael Schwarz (Ben-Gurion Univ. and Bialik Institute, 2017; vocalized popular edition 2022) | Hirschfeld (1905); N. Daniel Korobkin (Feldheim, 2009 edition) | [en.wiki](https://en.wikipedia.org/wiki/Kuzari), [he.wiki](https://he.wikipedia.org/wiki/ספר_הכוזרי) |
| Emunot ve-De'ot | Yehuda ibn Tibbon (1186; first printed Constantinople 1562); anonymous paraphrase ("Pitron"; partly edited by Gollancz 1902), the main route by which Saadia reached non-Arabic readers | Yosef Kafih (Judeo-Arabic edition and Hebrew translation, 1970) | Samuel Rosenblatt (Yale Judaica, 1948, unabridged) | [en.wiki](https://en.wikipedia.org/wiki/The_Book_of_Beliefs_and_Opinions), [SEP](https://plato.stanford.edu/entries/saadya/) |
| Chovot HaLevavot | Yehuda ibn Tibbon (1161–1180); Yosef Kimhi (incomplete) | Yosef Kafih (1973, facing the Judeo-Arabic) | Moses Hyamson (1925); Yosef Sebag (online) | [en.wiki](https://en.wikipedia.org/wiki/Chovot_HaLevavot), [Sefaria ver](https://www.sefaria.org/api/texts/versions/Duties_of_the_Heart) |
| Ibn Gabirol, Tikkun Middot HaNefesh | Yehuda ibn Tibbon | — | Stephen S. Wise (1902) | [SEP](https://plato.stanford.edu/entries/ibn-gabirol/), [Sefaria ver](https://www.sefaria.org/api/texts/versions/The_Improvement_of_the_Moral_Qualities) |
| Iggeret Teiman | Samuel ibn Tibbon; Nahum Ma'aravi; Avraham ben Hasdai | — | English text on en.wikisource (on Sefaria, CC-BY-SA) | [Wikipedia](https://en.wikipedia.org/wiki/Epistle_to_Yemen), [Sefaria ver](https://www.sefaria.org/api/texts/versions/Iggerot_HaRambam) |
| Ibn Daud, Exalted Faith | Shlomo ben Labi (*Emunah Ramah*); Samuel Motot | — | — | [Wikipedia](https://en.wikipedia.org/wiki/Abraham_ibn_Daud) |

- **English translations of Hebrew-language classics:**
  - Ralbag, *Wars of the Lord*: Seymour Feldman, 3 vols (JPS, 1984–1999) — [SEP](https://plato.stanford.edu/entries/gersonides/).
  - Crescas, *Light of the Lord*: Roslyn Weiss (Oxford University Press, 2018); Hebrew edition by R. S. Fisher (Jerusalem, 1990) — [SEP](https://plato.stanford.edu/entries/crescas/).
  - Abarbanel, *Rosh Amanah*: Menachem Kellner (Littman, 1982; paperback 2004) — [Haifa record](https://cris.haifa.ac.il/en/publications/principles-of-faith-rosh-amanah/).
  - Pritzker Zohar: Daniel Matt et al., 12 volumes, completed 2017 (Stanford University Press) — [he.wiki, Zohar](https://he.wikipedia.org/wiki/ספר_הזוהר), [SUP](https://sup.org/zohar).
  - Bahir: Aryeh Kaplan (1979) — [Wikipedia](https://en.wikipedia.org/wiki/Bahir).
  - Tanchuma: Townsend (Buber recension, 1989) and Berman (printed edition, 1996) — [Wikipedia](https://en.wikipedia.org/wiki/Tanhuma).
- **Hebrew translations of the Zohar:**
  - Ashlag's *HaSulam* (complete, 20 vols, Jerusalem 1953).
  - Rosenberg (partial, 5 vols, New York 1927).
  - Daniel Frisch, *Matok MiDvash* (popular, with commentary).
  - Source: [he.wiki, Zohar](https://he.wikipedia.org/wiki/ספר_הזוהר).

#### Sefaria license matrix for key works (versions API, 5 Dec 2026)

| Work | English on Sefaria (license) | Hebrew / original on Sefaria (license) | Source |
|---|---|---|---|
| Tanakh (Mishlei, Iyov, Kohelet, Tehillim) | JPS 1917 (PD); JPS 1985 (CC-BY-NC); JPS gender-sensitive (CC-BY-NC); Koren Jerusalem Bible (CC-BY-NC); Silverstein "Rashi Ketuvim" (CC-BY); Metsudah Megillot (CC-BY) | Miqra according to the Masorah (CC-BY-SA, he.wikisource); Tanach.us (PD) | [ver](https://www.sefaria.org/api/texts/versions/Psalms), [ver](https://www.sefaria.org/api/texts/versions/Ecclesiastes) |
| Rashi on Torah | Rosenbaum–Silbermann 1929–34 (PD); Metsudah 2009 (CC-BY); Sefaria Edition (CC0) | Same editions (PD / CC-BY) | [ver](https://www.sefaria.org/api/texts/versions/Rashi_on_Genesis) |
| Ibn Ezra | Strickman and Silver (CC-BY-NC) | Piotrkow 1907–11 (PD); Wikisource Mikraot Gedolot (CC-BY-SA) | [ver](https://www.sefaria.org/api/texts/versions/Ibn_Ezra_on_Genesis) |
| Ramban on Torah | Chavel 1971–76 (CC-BY) | Sefaria Vocalized (CC0) | [ver](https://www.sefaria.org/api/texts/versions/Ramban_on_Genesis) |
| Rabbeinu Bachya | Munk 1998 (CC-BY) | Sefaria Vocalized (CC0); Warsaw 1878 (PD) | [ver](https://www.sefaria.org/api/texts/versions/Rabbeinu_Bahya) |
| Abarbanel on Torah | Partial (D. Cohen thesis; unknown) | Warsaw 1862 (PD) | [ver](https://www.sefaria.org/api/texts/versions/Abarbanel_on_Torah) |
| Sforno / Akeidat Yitzchak / Or HaChaim | Munk translations (CC-BY) | Sefaria Vocalized (CC0); Akeidah Pressburg 1849 (PD) | [ver](https://www.sefaria.org/api/texts/versions/Akeidat_Yitzchak), [ver](https://www.sefaria.org/api/texts/versions/Or_HaChaim_on_Genesis) |
| Kli Yakar | "Sefaria Kli Yakar, 2026 (Claude 3.7, ed. Francis Nataf) ✧" (CC-BY), i.e. an AI-assisted translation | Sefaria Vocalized (CC0) | [ver](https://www.sefaria.org/api/texts/versions/Kli_Yakar_on_Genesis) |
| Ein Yaakov | Glick 1916–21 (PD) | Daat edition (PD) | [ver](https://www.sefaria.org/api/texts/versions/Ein_Yaakov) |
| Pirkei Avot | Kulp (CC-BY); Open Mishnah (CC-BY-SA); Gorfinkle 1913 (PD) | Vilna 1913 (PD); Torat Emet (CC-BY-NC); Kehati (Copyright) | [ver](https://www.sefaria.org/api/texts/versions/Pirkei_Avot) |
| Avot de-Rabbi Natan | Soncino (Cohen) 1965 (CC-BY); Kasher 2019 (CC-BY) | Vilna 1883 (PD); Schechter A 1887 (PD) | [ver](https://www.sefaria.org/api/texts/versions/Avot_DeRabbi_Natan) |
| Midrash Rabbah | "The Sefaria Midrash Rabbah, 2022" (CC-BY) | Torat Emet (CC-BY-NC); Bereshit R. also from Wikisource (CC-BY-SA) and Daat (PD) | [ver](https://www.sefaria.org/api/texts/versions/Bereshit_Rabbah) |
| Tanchuma | Berman (CC-BY); Townsend for Buber (CC-BY) | Torat Emet (PD); Buber 1885 (PD) | [ver](https://www.sefaria.org/api/texts/versions/Midrash_Tanchuma) |
| PdRK / Pesikta Rabbati / Tanna de-Vei Eliyahu / Midrash Tehillim / Yalkut | Only Sefaria Community Translation (CC0, often partial) | PdRK: Mandelbaum (CC-BY); others: tora.ws / Daat (PD); Yalkut on Torah: Torat Emet (CC-BY-NC) | [ver](https://www.sefaria.org/api/texts/versions/Pesikta_DeRav_Kahana), [ver](https://www.sefaria.org/api/texts/versions/Yalkut_Shimoni_on_Torah) |
| PRE | Friedlander 1916 (PD) | Sefaria Vocalized (PD) | [ver](https://www.sefaria.org/api/texts/versions/Pirkei_DeRabbi_Eliezer) |
| Derekh Eretz Rabbah / Zuta | Soncino (Cohen) 1965 (CC-BY) | Vilna 1883 (PD) | [ver](https://www.sefaria.org/api/texts/versions/Tractate_Derekh_Eretz_Rabbah) |
| Emunot ve-De'ot | Community translation only | Leipzig 1864 (PD) | [ver](https://www.sefaria.org/api/texts/versions/HaEmunot_veHaDeot) |
| Chovot HaLevavot | Hyamson 1925 (PD); Sebag (CC-BY) | Sefaria Vocalized (CC0); Warsaw 1875 and Amsterdam 1768 (PD) | [ver](https://www.sefaria.org/api/texts/versions/Duties_of_the_Heart) |
| Kuzari | Hirschfeld 1905 (PD) | Ibn Tibbon via Project Ben-Yehuda (CC-BY-SA); Even Shmuel 1973 (unknown); Judeo-Arabic (PD) | [ver](https://www.sefaria.org/api/texts/versions/Kuzari) |
| Guide | Friedländer 1903 and a revised version (PD) | Ibn Tibbon (PD); Makbili/Gershuni 2024 (unknown, **default Hebrew**); Judeo-Arabic (Paris 1856) | [ver](https://www.sefaria.org/api/texts/versions/Guide_for_the_Perplexed) |
| Eight Chapters | Gorfinkle (PD) | Gorfinkle edition and Wikisource (PD) | [ver](https://www.sefaria.org/api/texts/versions/Eight_Chapters) |
| Perek Chelek introduction | Abelson, "Maimonides on the Jewish Creed" (unknown; en.wikisource) | Vilna (PD) | [ver](https://www.sefaria.org/api/texts/versions/Rambam_on_Mishnah_Sanhedrin) |
| Mishneh Torah (Madda) | Touger (CC-BY-NC); Hyamson 1937–49 (PD); Glazer 1927 (PD) | Torat Emet (CC-BY-NC); Wikisource (CC-BY-SA) | [ver](https://www.sefaria.org/api/texts/versions/Mishneh_Torah%2C_Repentance) |
| Milchamot Hashem | none | Leipzig 1866 (PD, he.wikisource) | [ver](https://www.sefaria.org/api/texts/versions/The_Wars_of_the_Lord) |
| Or Hashem | Community translation | Vienna 1859 (PD) | [ver](https://www.sefaria.org/api/texts/versions/Ohr_Hashem) |
| Sefer HaIkkarim | Husik, JPS 1929 (CC-BY) | Edition marked CC-BY (via NLI) | [ver](https://www.sefaria.org/api/texts/versions/Sefer_HaIkkarim) |
| Derashot HaRan | Silverstein (CC-BY) | Wikisource (unknown) | [ver](https://www.sefaria.org/api/texts/versions/Derashot_HaRan) |
| Sha'arei Teshuvah | Nataf 2020 (CC0) | Sefaria Vocalized (CC0); Torat Emet (CC-BY-NC) | [ver](https://www.sefaria.org/api/texts/versions/Sha'arei_Teshuvah) |
| Sefer Chasidim | Singer 1971 (partial; CC-BY) | Zhitomir 1857 (PD) | [ver](https://www.sefaria.org/api/texts/versions/Sefer_Chasidim) |
| Orchot Tzaddikim | Seymour J. Cohen 1982 (CC-BY) | Wikisource vocalized (CC-BY-SA) | [ver](https://www.sefaria.org/api/texts/versions/Orchot_Tzadikim) |
| Sefer HaYashar (ethical) | Seymour J. Cohen 1973 (CC-BY) | Torat Emet (CC-BY-NC) | [ver](https://www.sefaria.org/api/texts/versions/Sefer_HaYashar) |
| Sefer HaChinukh | Nataf 2018 (CC0) | Sefaria Vocalized (CC0) | [ver](https://www.sefaria.org/api/texts/versions/Sefer_HaChinukh) |
| Reishit Chokhmah | Community translation | Hamesorah 2005 (CC-BY-NC) | [ver](https://www.sefaria.org/api/texts/versions/Reshit_Chokhmah) |
| Shelah | Munk (CC-BY) | Amsterdam 1698 base (PD) | [ver](https://www.sefaria.org/api/texts/versions/Shenei_Luchot_HaBerit) |
| Kav HaYashar | Metsudah 2007 (CC-BY) | Frankfurt 1705 (PD) | [ver](https://www.sefaria.org/api/texts/versions/Kav_HaYashar) |
| Maharal works | Community translation only | Hartman / Machon Yerushalayim annotated editions (mostly marked PD; Tiferet Yisrael CC-BY-NC) | [ver](https://www.sefaria.org/api/texts/versions/Gevurot_Hashem), [ver](https://www.sefaria.org/api/texts/versions/Tiferet_Yisrael) |
| Mesillat Yesharim | Sebag (CC-BY) | Sefaria Vocalized (CC0) | [ver](https://www.sefaria.org/api/texts/versions/Mesillat_Yesharim) |
| Derekh Hashem | Nataf 2019 (CC-BY) | Manuscript EH 47 C 32 (PD) | [ver](https://www.sefaria.org/api/texts/versions/Derekh_Hashem) |
| Kalach Pitchei Chokhmah | Greenbaum 2005 (CC-BY-NC) | grimoar.cz (PD) | [ver](https://www.sefaria.org/api/texts/versions/Kalach_Pitchei_Chokhmah) |
| Sefer Yetzirah | Kalisch 1877 (PD); Kaplan's version is listed with license "unknown" | Warsaw 1884 (PD) | [ver](https://www.sefaria.org/api/texts/versions/Sefer_Yetzirah_Gra_Version) |
| Bahir | Community translation | Wikisource (CC-BY-SA) | [ver](https://www.sefaria.org/api/texts/versions/Sefer_HaBahir) |
| Zohar | Soncino 1933 (PD); **no Pritzker version listed** | Vocalized Zohar 2013 (unknown); Sulam 1945 (unknown) | [ver](https://www.sefaria.org/api/texts/versions/Zohar) |
| Tikkunei Zohar | David Solomon (Margalya, 2024; CC-BY-NC) | Constantinople 1740 (CC-BY-NC); vocalized (PD) | [ver](https://www.sefaria.org/api/texts/versions/Tikkunei_Zohar) |
| Sha'arei Orah | Amiram and Yehudah Markel 2023 (CC-BY) | grimoar.cz (PD) | [ver](https://www.sefaria.org/api/texts/versions/Sha'arei_Orah) |
| Pardes Rimonim / Or Ne'erav | Ira Robinson's Or Ne'erav 1994 (CC-BY) | Koretz 1780 and grimoar.cz (PD) | [ver](https://www.sefaria.org/api/texts/versions/Pardes_Rimmonim), [ver](https://www.sefaria.org/api/texts/versions/Ohr_Ne'erav) |
| Tomer Devorah | Nataf 2019 (CC0) | Torat Emet (CC-BY-NC) | [ver](https://www.sefaria.org/api/texts/versions/Tomer_Devorah) |
| Etz Chaim / Sha'arei Kedusha | Markel's Sha'arei Kedusha 2013 (CC-BY) | grimoar.cz (PD) | [ver](https://www.sefaria.org/api/texts/versions/Sefer_Etz_Chaim), [ver](https://www.sefaria.org/api/texts/versions/Sha'arei_Kedusha) |

#### Other repositories visible in Sefaria's version metadata
- Hebrew Wikisource (CC-BY-SA) supplies many texts. Examples: the Masoretic Tanakh, Mishneh Torah, Orchot Tzaddikim, Bahir, Shevet Mussar (Wilhermsdorf 1738), Mitpachat Sefarim, Qafih's Milchamot Hashem, Ralbag's Milchamot (Leipzig 1866) and Ramchal's Ma'amar HaIkkarim — [Sefaria ver, Orchot Tzadikim](https://www.sefaria.org/api/texts/versions/Orchot_Tzadikim), [Sefaria ver, Shevet Musar](https://www.sefaria.org/api/texts/versions/Shevet_Musar), [Sefaria ver, Essay on Fundamentals](https://www.sefaria.org/api/texts/versions/Essay_on_Fundamentals).
- Project Ben-Yehuda supplies the Ibn Tibbon Kuzari (CC-BY-SA) — [Sefaria ver, Kuzari](https://www.sefaria.org/api/texts/versions/Kuzari).
- Daat.ac.il supplies Bereshit Rabbah, Tanna de-Vei Eliyahu Zuta and Ein Yaakov (marked PD) — [Sefaria ver, Bereshit Rabbah](https://www.sefaria.org/api/texts/versions/Bereshit_Rabbah), [Sefaria ver, Ein Yaakov](https://www.sefaria.org/api/texts/versions/Ein_Yaakov).
- HebrewBooks.org is cited as the source of the Bologna Sefer Chasidim and the first edition of Emden's Mitpachat — [Sefaria ver, Sefer Chasidim](https://www.sefaria.org/api/texts/versions/Sefer_Chasidim), [Sefaria ver, Mitpachat](https://www.sefaria.org/api/texts/versions/Mitpachat_Sefarim).
- The Bar-Ilan Responsa Project (responsa.co.il) is cited for Midrash Mishlei (license unknown) — [Sefaria ver, Midrash Mishlei](https://www.sefaria.org/api/texts/versions/Midrash_Mishlei).
- Torat Emet texts carry CC-BY-NC on Sefaria (Midrash Rabbah, Mishneh Torah, Yalkut on Torah, Pirkei Avot) — [Sefaria ver, Midrash Rabbah](https://www.sefaria.org/api/texts/versions/Vayikra_Rabbah).

#### Works in scope NOT found in Sefaria's table of contents (5 Dec 2026)
- Alshich's Torah commentary (Torat Moshe).
- Maharal's Derekh Chaim.
- Ramban's Torat Hashem Temimah.
- Abarbanel's Rosh Amanah.
- Ibn Daud's Emunah Ramah and Sefer HaKabbalah.
- Ibn Gabirol's Mekor Chayim.
- Midrash HaGadol.
- The Rashash's Nehar Shalom.
- Modena's Ari Nohem.
- Source: [Sefaria TOC API](https://www.sefaria.org/api/index).

### Inferences
- **Safest license layer.** For an AI skill that quotes or redistributes text, the lowest-risk layer is PD + CC0 + CC-BY (attribution needed) + CC-BY-SA (share-alike). CC-BY-NC (Torat Emet, Touger, Strickman–Silver, Hamesorah, Margalya) needs a non-commercial check. "Unknown" versions should not be redistributed. Many "unknown" entries are user-contributed fragments (e.g., excerpts from source sheets), not full translations.
- **Version labels matter.** Because Sefaria's default Hebrew for the Guide is a modern 2024 translation with an unknown license, the skill should explicitly request the Ibn Tibbon version when quoting medieval Hebrew. It should label translations by translator (Ibn Tibbon / Kafih / Schwarz / Gershuni), because wording and even chapter order differ (e.g., Even Shmuel reorders the Kuzari).
- **Machine translations.** AI-assisted translations now present on Sefaria (Kli Yakar 2026, marked ✧) should be labeled as such when ranking translation reliability.

### Gaps
- I could not verify:
  - Barry Kogan's English Kuzari (often cited as Yale, 2024).
  - English Chovot translations by Mansoor (1973) and Haberman (Feldheim).
  - Weiss–Butterworth's *Ethical Writings of Maimonides* (1975).
  - English translations of Iggeret Teiman and the Treatise on Resurrection by Halkin and Hartman (JPS, 1985).
  - Seymour Feldman's possible role with Albo.
  - The publisher of Goodman–Lieberman (en.wiki says only "Vanderbilt University, 2024"; Stanford University Press is likely but unverified).
- Kafih's Guide date conflicts (1972 vs. 1977); I found no tie-breaking source.
- I did not determine whether Sefaria has added the Pritzker Zohar under another title. Search found no Sefaria–Pritzker license information.
- I did not fetch holdings lists for Otzar HaChochma, HebrewBooks or the Bar-Ilan Responsa Project for these works; digital-access depth is covered by another researcher.
