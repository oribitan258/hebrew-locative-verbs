<div dir="rtl" lang="he">

# נספח לפרק 6: פרטי שיטה ותוצאות נוספות

הנספח כולל פרטי שיטה וטבלאות שמשלימים את פרק 6. המונחים מוגדרים בסעיפים 5.2 ו-6.2. גם כאן הטבלאות והאיור מציגים את הניתוח הראשי, אלא אם צוין אחרת.

## פרטי שיטה

### יחידות הפועל וקביעת המבנה

הבניין של יחידת פועל נגזר מצורת הלמה. כמה למות של דיקטה מאוחדות ביחידה אחת לפי כלל שנקבע מראש. הקישור נעשה אוטומטית רק לצורת בינוני חד-משמעית באותו בניין, לאחר ביקורת של מדגם, וכל קישור אחר נבדק בנפרד. גם הבדיקה הזאת נעשתה בידי מודל בינה מלאכותית, כמו תיוג הכסף. ברמת הלמה, שהיא בדיקת רגישות, כל למה של דיקטה היא מפתח בפני עצמה.

המערכת והכללים זהים לאלה של פרק 5, ובכלל זה הגרסה הפשוטה של קביעת התפקידים, שמתוארת בנספח לפרק 5. שום כלל לא כוונן לפרק זה.

### הטקסטים והמופעים שנכללו

הניתוח הראשי כולל את כל הטקסטים שסופקו. באחת מבדיקות הרגישות הושמטו טקסטים כפולים, ריקים ומחוץ לתקופה. בבדיקה אחרת הושמטו מופעים של רשימה סגורה של פרדיקטים קיומיים, אוגדיים ומודליים (כמו "יש", "היה", "צריך" ו"חייב") כשהם משמשים בתפקיד זה, כלומר עם משלים פסוקי או בלי מושא שמני. שימושים לקסיקליים שלהם נשארים בכל הבדיקות, ושום מופע אינו נמחק מן הנתונים.

### ההשוואה לסיווג המאמר

מפתח נכלל בהשוואה אם המאמר מסווג אותו <span dir="ltr">A</span>, A/B או B. "כל המפתחות" כולל גם מפתחות משולבים, שבהם אי אפשר להבחין בין מופעים של ערך מן הלקסיקון למופעים של פועל אחר. "ערך יחיד" כולל רק מפתחות של ערך אחד, והוא בדיקת רגישות.

### המועמדים לשני המבנים

שלושת המקורות של המועמדים מתוארים בסעיף 6.2.3. מבחן ההחלפה אינו נזקק לתפקידים. הוא סופר את שמות העצם שמופיעים אצל אותו פועל גם כמושא ישיר וגם כמשלים של אותה משפחת מילות יחס. עשרת המופעים של כל פועל נבחרו באקראי, חמישה מכל מבנה שקבעה המערכת. מופע נחשב לוקטיבי אם המילה היא אכן הפועל הנבדק, אם השימוש בה לוקטיבי ואם המודל לא נמנע מתיוג. ההגדרה הזאת, כללי הבחירה וכלל ההכרעה (m = 1 כניתוח הראשי ו-m = 2 כבדיקת רגישות) נקבעו לפני שהתוויות נקראו.

### סינון השגיאות

כללי הסינון של סעיף 6.6 נקבעו לפני הרצתו. הסינון נשען על נתוני החילוץ ועל תוויות המבנה של תיוג הכסף, והוא נעשה בשלושה שלבים.

השלב הראשון בודק את הצורה. לכל פועל נקבעה מראש רשימה של תבניות צורה, עם תחיליות אפשריות (ו, ש, כש, ה). הרשימה מבחינה בין צורות של הפועל עצמו, צורות של פועל אחר שעלול להיספר תחת אותה למה ("הביא", "הוציא", "הכניס" ו"התכנס", "זיכה", כולל הבינוני, המקור והסביל שלהם), וצורות עמומות שמתאימות לשניהם, כמו "הבא" ("הבא בתור" או ציווי של "הביא"). אם לאחר הוצאת הצורות של הפועל האחר לא נשאר לפועל מופע של כל מבנה, הממצא מיוחס לקריסה של למה או בניין. הוצאת הצורות העמומות היא בדיקת רגישות בלבד.

השלב השני בודק את המושא. מושא נחשב שמני אם הוא שם עצם, שם פרטי או כינוי (כולל כינוי מושא חבור), ואם הלמה של ראשו אינה מילת זמן או מידה מרשימה קבועה (שנה, יום, שבוע, חודש, שעה, דקה, רגע, פעם, בוקר, ערב, לילה, עשור, אחוז, שקל, דולר, מיליון, אלף, מאה, נקודה, מטר, קילומטר). אם לאחר הוצאת המופעים בלי מושא שמני לא נשאר לפועל מופע של כל מבנה, הממצא מיוחס לשגיאה בניתוח או בקביעת התפקידים.

בשלב השלישי, פועל שעבר את שני השלבים הקודמים משויך לאחת האפשרויות בשיקול דעת, על סמך מילות היחס וראשי המושאים והצירופים, והשיוך מסומן כפרשנות. כך שויכו כל ארבעת הפעלים. מאחר שהכללים לא סיננו אף פועל, הורחב השלב הזה, כך שאפשר לייחס בו ממצא לשגיאה גם כשהמושאים שמניים אך אינם יכולים למלא את התפקידים שהמאמר מגדיר.

### בדיקת הבניין לפי צורת הלמה

הבניין נקבע לפי תבנית הלמה. כך, למשל, התבנית ה_י_ מזוהה כהפעיל, נ___ כנפעל והת___ כהתפעל. בדקנו את הזיהוי מול תיוג כסף של 200<!--e:char.template_check.lemmas--> למות עם 20 מופעים לפחות, ומיפינו את שבעת הבניינים שלהן לשלוש קבוצות הבניין. מבין 133<!--e:char.template_check.comparable--> הלמות שאפשר היה להשוות, הזיהוי הסכים עם תיוג הכסף ב-124<!--e:char.template_check.agree--> (93.2%<!--e:char.template_check.agree_share-->). כשהזיהוי נתן ערך יחיד, הוא הסכים ב-111/120<!--e:char.template_check.single.frac-->. 56<!--e:char.template_check.proxy_unknown--> למות לא קיבלו בניין לפי צורתן, 17<!--e:char.template_check.silver_unclear--> סומנו בתיוג הכסף כלא ברורות ו-11<!--e:char.template_check.silver_not_a_verb--> סומנו כמילים שאינן פועל.

### תיוג הכסף

כל התיוגים נעשו בשני מעברים נפרדים של אותו מודל, עם כלל קבוע להכרעה ביניהם ובקרת איכות, והתוויות הוקפאו לפני כל שימוש. בבדיקת המופעים הסכימו המעברים בקפה של 0.902<!--e:both.job.kappa_first_run.frame.kappa--> על המבנה (n = 989<!--e:both.job.kappa_first_run.frame.n-->), 0.856<!--e:both.job.kappa_first_run.locative.kappa--> על השאלה אם המופע לוקטיבי ו-0.945<!--e:both.job.kappa_first_run.is_target_verb.kappa--> על השאלה אם המילה היא הפועל הנבדק. בבדיקת הבניין (n = 200<!--e:char.template_job.qc.kappa_template.n-->) היה הקפה 0.975<!--e:char.template_job.qc.kappa_template.kappa-->. התוויות של המופעים הבודדים אינן מתפרסמות.

## סיווג הפעלים

<div class="keep">

**טבלה נ1.** מספר המפתחות בכל קטגוריה, בניתוח הראשי (השורה הראשונה) ובבדיקות הרגישות. העמודה האחרונה מציגה את חלקם של הפעלים שסווגו A/B בכלל המופעים.

| הניתוח | מפתחות | A | A/B | B | דו-משמעי | לא לוקטיבי | עדות לא מספקת | סווגו A/B: חלק מן המופעים |
|---|---|---|---|---|---|---|---|---|
| k = 1 | 63,163<!--e:cls.unit.full.all.k1.all.min1.TOTAL.n_verbs--> | 5,702<!--e:cls.unit.full.all.k1.all.min1.A.n_verbs--> | 5,967<!--e:cls.unit.full.all.k1.all.min1.A/B.n_verbs--> | 3,995<!--e:cls.unit.full.all.k1.all.min1.B.n_verbs--> | 326<!--e:cls.unit.full.all.k1.all.min1.AMBIGUOUS.n_verbs--> | 4,206<!--e:cls.unit.full.all.k1.all.min1.NON_LOCATIVE.n_verbs--> | 42,967<!--e:cls.unit.full.all.k1.all.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 93.8%<!--e:cls.unit.full.all.k1.all.min1.A/B.share_tokens--> |
| k = 2 | 63,163<!--e:cls.unit.full.all.k2.all.min1.TOTAL.n_verbs--> | 2,353<!--e:cls.unit.full.all.k2.all.min1.A.n_verbs--> | 3,843<!--e:cls.unit.full.all.k2.all.min1.A/B.n_verbs--> | 1,493<!--e:cls.unit.full.all.k2.all.min1.B.n_verbs--> | 326<!--e:cls.unit.full.all.k2.all.min1.AMBIGUOUS.n_verbs--> | 4,206<!--e:cls.unit.full.all.k2.all.min1.NON_LOCATIVE.n_verbs--> | 50,942<!--e:cls.unit.full.all.k2.all.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 91.8%<!--e:cls.unit.full.all.k2.all.min1.A/B.share_tokens--> |
| k = 3 | 63,163<!--e:cls.unit.full.all.k3.all.min1.TOTAL.n_verbs--> | 1,292<!--e:cls.unit.full.all.k3.all.min1.A.n_verbs--> | 3,033<!--e:cls.unit.full.all.k3.all.min1.A/B.n_verbs--> | 740<!--e:cls.unit.full.all.k3.all.min1.B.n_verbs--> | 326<!--e:cls.unit.full.all.k3.all.min1.AMBIGUOUS.n_verbs--> | 4,206<!--e:cls.unit.full.all.k3.all.min1.NON_LOCATIVE.n_verbs--> | 53,566<!--e:cls.unit.full.all.k3.all.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 90.3%<!--e:cls.unit.full.all.k3.all.min1.A/B.share_tokens--> |
| 20 מופעים לפחות | 10,021<!--e:cls.unit.full.all.k1.all.min20.TOTAL.n_verbs--> | 1,065<!--e:cls.unit.full.all.k1.all.min20.A.n_verbs--> | 4,569<!--e:cls.unit.full.all.k1.all.min20.A/B.n_verbs--> | 702<!--e:cls.unit.full.all.k1.all.min20.B.n_verbs--> | 30<!--e:cls.unit.full.all.k1.all.min20.AMBIGUOUS.n_verbs--> | 1,112<!--e:cls.unit.full.all.k1.all.min20.NON_LOCATIVE.n_verbs--> | 2,543<!--e:cls.unit.full.all.k1.all.min20.INSUFFICIENT_EVIDENCE.n_verbs--> | 94.7%<!--e:cls.unit.full.all.k1.all.min20.A/B.share_tokens--> |
| בלי טקסטים כפולים, ריקים ומחוץ לתקופה | 63,163<!--e:cls.unit.curated.all.k1.all.min1.TOTAL.n_verbs--> | 5,702<!--e:cls.unit.curated.all.k1.all.min1.A.n_verbs--> | 5,967<!--e:cls.unit.curated.all.k1.all.min1.A/B.n_verbs--> | 3,995<!--e:cls.unit.curated.all.k1.all.min1.B.n_verbs--> | 326<!--e:cls.unit.curated.all.k1.all.min1.AMBIGUOUS.n_verbs--> | 4,205<!--e:cls.unit.curated.all.k1.all.min1.NON_LOCATIVE.n_verbs--> | 42,968<!--e:cls.unit.curated.all.k1.all.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 93.8%<!--e:cls.unit.curated.all.k1.all.min1.A/B.share_tokens--> |
| בלי שימושים כפעלי עזר | 63,163<!--e:cls.unit.full.no_function_use.k1.all.min1.TOTAL.n_verbs--> | 5,702<!--e:cls.unit.full.no_function_use.k1.all.min1.A.n_verbs--> | 5,967<!--e:cls.unit.full.no_function_use.k1.all.min1.A/B.n_verbs--> | 3,995<!--e:cls.unit.full.no_function_use.k1.all.min1.B.n_verbs--> | 326<!--e:cls.unit.full.no_function_use.k1.all.min1.AMBIGUOUS.n_verbs--> | 4,204<!--e:cls.unit.full.no_function_use.k1.all.min1.NON_LOCATIVE.n_verbs--> | 42,969<!--e:cls.unit.full.no_function_use.k1.all.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 93.5%<!--e:cls.unit.full.no_function_use.k1.all.min1.A/B.share_tokens--> |
| רמת הלמה | 65,041<!--e:cls.lemma.full.all.k1.all.min1.TOTAL.n_verbs--> | 5,880<!--e:cls.lemma.full.all.k1.all.min1.A.n_verbs--> | 7,236<!--e:cls.lemma.full.all.k1.all.min1.A/B.n_verbs--> | 4,089<!--e:cls.lemma.full.all.k1.all.min1.B.n_verbs--> | 329<!--e:cls.lemma.full.all.k1.all.min1.AMBIGUOUS.n_verbs--> | 4,387<!--e:cls.lemma.full.all.k1.all.min1.NON_LOCATIVE.n_verbs--> | 43,120<!--e:cls.lemma.full.all.k1.all.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 92.5%<!--e:cls.lemma.full.all.k1.all.min1.A/B.share_tokens--> |

</div>

השמטת הטקסטים הכפולים, הריקים ומחוץ לתקופה והשמטת השימושים כפעלי עזר כמעט אינן משנות את התוצאות. ברמת הלמה יש יותר מפתחות, משום שלמות שונות של אותה יחידת פועל נספרות בנפרד.

<div class="keep">

**טבלה נ2.** סיווג המפתחות לפי סוג המפתח (k = 1).

| סוג המפתח | מפתחות | A | A/B | B | דו-משמעי | לא לוקטיבי | עדות לא מספקת | מופעים |
|---|---|---|---|---|---|---|---|---|
| פעלי הלקסיקון | 1,320<!--e:cls.unit.full.all.k1.lexicon.min1.TOTAL.n_verbs--> | 294<!--e:cls.unit.full.all.k1.lexicon.min1.A.n_verbs--> | 330<!--e:cls.unit.full.all.k1.lexicon.min1.A/B.n_verbs--> | 87<!--e:cls.unit.full.all.k1.lexicon.min1.B.n_verbs--> | 13<!--e:cls.unit.full.all.k1.lexicon.min1.AMBIGUOUS.n_verbs--> | 29<!--e:cls.unit.full.all.k1.lexicon.min1.NON_LOCATIVE.n_verbs--> | 567<!--e:cls.unit.full.all.k1.lexicon.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 2,073,863<!--e:cls.unit.full.all.k1.lexicon.min1.TOTAL.n_tokens--> |
| יחידות פועל | 15,856<!--e:cls.unit.full.all.k1.unit.min1.TOTAL.n_verbs--> | 1,422<!--e:cls.unit.full.all.k1.unit.min1.A.n_verbs--> | 2,869<!--e:cls.unit.full.all.k1.unit.min1.A/B.n_verbs--> | 1,104<!--e:cls.unit.full.all.k1.unit.min1.B.n_verbs--> | 83<!--e:cls.unit.full.all.k1.unit.min1.AMBIGUOUS.n_verbs--> | 1,046<!--e:cls.unit.full.all.k1.unit.min1.NON_LOCATIVE.n_verbs--> | 9,332<!--e:cls.unit.full.all.k1.unit.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 16,559,627<!--e:cls.unit.full.all.k1.unit.min1.TOTAL.n_tokens--> |
| צורות בלי למה | 45,987<!--e:cls.unit.full.all.k1.unlemmatized.min1.TOTAL.n_verbs--> | 3,986<!--e:cls.unit.full.all.k1.unlemmatized.min1.A.n_verbs--> | 2,768<!--e:cls.unit.full.all.k1.unlemmatized.min1.A/B.n_verbs--> | 2,804<!--e:cls.unit.full.all.k1.unlemmatized.min1.B.n_verbs--> | 230<!--e:cls.unit.full.all.k1.unlemmatized.min1.AMBIGUOUS.n_verbs--> | 3,131<!--e:cls.unit.full.all.k1.unlemmatized.min1.NON_LOCATIVE.n_verbs--> | 33,068<!--e:cls.unit.full.all.k1.unlemmatized.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 978,965<!--e:cls.unit.full.all.k1.unlemmatized.min1.TOTAL.n_tokens--> |

</div>

<div class="keep">

**טבלה נ3.** קביעת המבנה במופעים שדיקטה לא נתנה להם למה (ספירה תיאורית).

| התוצאה | מופעים | חלק |
|---|---|---|
| מבנה A | 66,353<!--e:unl.full.outcome.A.n--> | 6.8%<!--e:unl.full.outcome.A.share--> |
| מבנה B | 37,840<!--e:unl.full.outcome.B.n--> | 3.9%<!--e:unl.full.outcome.B.share--> |
| דו-משמעי | 5,240<!--e:unl.full.outcome.AMBIGUOUS.n--> | 0.5%<!--e:unl.full.outcome.AMBIGUOUS.share--> |
| לא לוקטיבי | 121,876<!--e:unl.full.outcome.NON_LOCATIVE.n--> | 12.4%<!--e:unl.full.outcome.NON_LOCATIVE.share--> |
| לא נקבע | 747,656<!--e:unl.full.outcome.UNDETERMINED.n--> | 76.4%<!--e:unl.full.outcome.UNDETERMINED.share--> |

</div>

## סוגות

<div class="keep">

**טבלה נ4.** קביעת המבנה במופעים, וחלקם של הפעלים שסווגו A/B בכלל המופעים, לפי סוגה (ספירה תיאורית).

| הסוגה | מופעים | מבנה A | מבנה B | לא לוקטיבי | לא נקבע | סווגו A/B: חלק מן המופעים |
|---|---|---|---|---|---|---|
| כל המאגר | 19,612,455<!--e:out.full.ALL.TOTAL.n_instances--> | 6.7%<!--e:out.full.ALL.A.share--> | 3.4%<!--e:out.full.ALL.B.share--> | 12.6%<!--e:out.full.ALL.NON_LOCATIVE.share--> | 76.8%<!--e:out.full.ALL.UNDETERMINED.share--> | 93.8%<!--e:gcls.full.ALL.A/B.share--> |
| חדשות | 16,245,840<!--e:out.full.news.TOTAL.n_instances--> | 7.0%<!--e:out.full.news.A.share--> | 3.6%<!--e:out.full.news.B.share--> | 12.7%<!--e:out.full.news.NON_LOCATIVE.share--> | 76.1%<!--e:out.full.news.UNDETERMINED.share--> | 93.7%<!--e:gcls.full.news.A/B.share--> |
| דיוני הכנסת | 1,754,252<!--e:out.full.kneset.TOTAL.n_instances--> | 5.8%<!--e:out.full.kneset.A.share--> | 2.8%<!--e:out.full.kneset.B.share--> | 12.7%<!--e:out.full.kneset.NON_LOCATIVE.share--> | 78.3%<!--e:out.full.kneset.UNDETERMINED.share--> | 95.3%<!--e:gcls.full.kneset.A/B.share--> |
| בלוגים | 1,015,807<!--e:out.full.blogs.TOTAL.n_instances--> | 4.0%<!--e:out.full.blogs.A.share--> | 2.6%<!--e:out.full.blogs.B.share--> | 12.8%<!--e:out.full.blogs.NON_LOCATIVE.share--> | 80.3%<!--e:out.full.blogs.UNDETERMINED.share--> | 93.1%<!--e:gcls.full.blogs.A/B.share--> |
| רפואה | 297,421<!--e:out.full.medical.TOTAL.n_instances--> | 4.3%<!--e:out.full.medical.A.share--> | 1.7%<!--e:out.full.medical.B.share--> | 8.2%<!--e:out.full.medical.NON_LOCATIVE.share--> | 85.7%<!--e:out.full.medical.UNDETERMINED.share--> | 94.7%<!--e:gcls.full.medical.A/B.share--> |
| ספרות | 184,699<!--e:out.full.literary.TOTAL.n_instances--> | 5.8%<!--e:out.full.literary.A.share--> | 3.4%<!--e:out.full.literary.B.share--> | 11.5%<!--e:out.full.literary.NON_LOCATIVE.share--> | 78.8%<!--e:out.full.literary.UNDETERMINED.share--> | 91.9%<!--e:gcls.full.literary.A/B.share--> |
| פורום תפוז | 114,436<!--e:out.full.tapuz.TOTAL.n_instances--> | 5.2%<!--e:out.full.tapuz.A.share--> | 3.8%<!--e:out.full.tapuz.B.share--> | 9.4%<!--e:out.full.tapuz.NON_LOCATIVE.share--> | 81.1%<!--e:out.full.tapuz.UNDETERMINED.share--> | 90.0%<!--e:gcls.full.tapuz.A/B.share--> |

</div>

<p><img src="figures/figure_6_a1.png" alt="איור נ1" style="width:88%"></p>

**איור נ1.** קביעת המבנה במופעים לפי סוגה (ספירה תיאורית).

## ההשוואה לסיווג המאמר

<div class="keep">

**טבלה נ5.** התאמה לסיווג המאמר לפי קבוצת המפתחות והסף. השורה הראשונה היא הניתוח הראשי, והשאר הן בדיקות רגישות.

| קבוצת המפתחות | k | מפתחות | סווגו <span dir="ltr">A</span>, A/B או B | תואמים | macro-F1 |
|---|---|---|---|---|---|
| כל המפתחות | 1 | 962<!--e:eval.paper.k1_comparable.keys--> | 538<!--e:eval.paper.k1_comparable.decided--> | 226<!--e:eval.paper.k1_comparable.agree--> | 0.251<!--e:eval.paper.k1_comparable.macro_f1--> |
| כל המפתחות | 2 | 962<!--e:eval.paper.k2_comparable.keys--> | 361<!--e:eval.paper.k2_comparable.decided--> | 137<!--e:eval.paper.k2_comparable.agree--> | 0.187<!--e:eval.paper.k2_comparable.macro_f1--> |
| כל המפתחות | 3 | 962<!--e:eval.paper.k3_comparable.keys--> | 279<!--e:eval.paper.k3_comparable.decided--> | 100<!--e:eval.paper.k3_comparable.agree--> | 0.151<!--e:eval.paper.k3_comparable.macro_f1--> |
| ערך יחיד | 1 | 147<!--e:eval.paper.k1_exact.keys--> | 139<!--e:eval.paper.k1_exact.decided--> | 41<!--e:eval.paper.k1_exact.agree--> | 0.216<!--e:eval.paper.k1_exact.macro_f1--> |
| ערך יחיד | 2 | 147<!--e:eval.paper.k2_exact.keys--> | 132<!--e:eval.paper.k2_exact.decided--> | 39<!--e:eval.paper.k2_exact.agree--> | 0.190<!--e:eval.paper.k2_exact.macro_f1--> |
| ערך יחיד | 3 | 147<!--e:eval.paper.k3_exact.keys--> | 123<!--e:eval.paper.k3_exact.decided--> | 36<!--e:eval.paper.k3_exact.agree--> | 0.181<!--e:eval.paper.k3_exact.macro_f1--> |

</div>

<div class="keep">

**טבלה נ6.** הסיווג האוטומטי (שורות) לעומת סיווג המאמר (עמודות), בכל המפתחות (k = 1).

| הסיווג האוטומטי | במאמר: A | במאמר: A/B | במאמר: B |
|---|---|---|---|
| A | 157<!--e:pconf.k1.comparable.A.A.n_keys--> | 25<!--e:pconf.k1.comparable.A/B.A.n_keys--> | 33<!--e:pconf.k1.comparable.B.A.n_keys--> |
| A/B | 165<!--e:pconf.k1.comparable.A.A/B.n_keys--> | 56<!--e:pconf.k1.comparable.A/B.A/B.n_keys--> | 49<!--e:pconf.k1.comparable.B.A/B.n_keys--> |
| B | 34<!--e:pconf.k1.comparable.A.B.n_keys--> | 6<!--e:pconf.k1.comparable.A/B.B.n_keys--> | 13<!--e:pconf.k1.comparable.B.B.n_keys--> |
| דו-משמעי | 9<!--e:pconf.k1.comparable.A.AMBIGUOUS.n_keys--> | 2<!--e:pconf.k1.comparable.A/B.AMBIGUOUS.n_keys--> | 0<!--e:pconf.k1.comparable.B.AMBIGUOUS.n_keys--> |
| לא לוקטיבי | 13<!--e:pconf.k1.comparable.A.NON_LOCATIVE.n_keys--> | 3<!--e:pconf.k1.comparable.A/B.NON_LOCATIVE.n_keys--> | 9<!--e:pconf.k1.comparable.B.NON_LOCATIVE.n_keys--> |
| עדות לא מספקת | 283<!--e:pconf.k1.comparable.A.INSUFFICIENT_EVIDENCE.n_keys--> | 46<!--e:pconf.k1.comparable.A/B.INSUFFICIENT_EVIDENCE.n_keys--> | 59<!--e:pconf.k1.comparable.B.INSUFFICIENT_EVIDENCE.n_keys--> |

</div>

## המועמדים לשני המבנים

בטבלה נ7 מופיעים שלושת המקורות של סעיף 6.2.3 בשמות מקוצרים. "שני המבנים" הם הפעלים שהמערכת מצאה להם גם מבנה A וגם מבנה B, "שתי מילות היחס" הם הפעלים שמופיעים גם עם "ב-" וגם עם "מן", ו"החלפה" הם הפעלים שעוברים את מבחן ההחלפה.

<div class="keep">

**טבלה נ7.** יחידות הפועל המועמדות לפי צירוף המקורות שבהם הן מופיעות, ומספר היחידות שנבדקו (ספירה תיאורית).

| המקורות | יחידות | מהן נבדקו |
|---|---|---|
| שני המבנים | 1,603<!--e:pool.a_and_b.n_units--> | 0<!--e:pool.a_and_b.n_reviewed--> |
| שני המבנים + שתי מילות היחס | 658<!--e:pool.a_and_b+signatures.n_units--> | 0<!--e:pool.a_and_b+signatures.n_reviewed--> |
| שני המבנים + שתי מילות היחס + החלפה | 2,496<!--e:pool.a_and_b+signatures+swap.n_units--> | 99<!--e:pool.a_and_b+signatures+swap.n_reviewed--> |
| שני המבנים + החלפה | 880<!--e:pool.a_and_b+swap.n_units--> | 1<!--e:pool.a_and_b+swap.n_reviewed--> |
| שתי מילות היחס | 716<!--e:pool.signatures.n_units--> | 0<!--e:pool.signatures.n_reviewed--> |
| שתי מילות היחס + החלפה | 230<!--e:pool.signatures+swap.n_units--> | 0<!--e:pool.signatures+swap.n_reviewed--> |
| החלפה | 990<!--e:pool.swap.n_units--> | 0<!--e:pool.swap.n_reviewed--> |

</div>

<div class="keep">

**טבלה נ8.** תיוג הכסף של המופעים שנבדקו, לפי המבנה שקבעה המערכת (ספירה תיאורית).

| תיוג הכסף | המערכת: A | המערכת: B |
|---|---|---|
| מבנה A | 88<!--e:ragr.A.A.n_items--> | 72<!--e:ragr.B.A.n_items--> |
| מבנה B | 0<!--e:ragr.A.B.n_items--> | 7<!--e:ragr.B.B.n_items--> |
| דו-משמעי | 0<!--e:ragr.A.AMBIGUOUS.n_items--> | 2<!--e:ragr.B.AMBIGUOUS.n_items--> |
| לא לוקטיבי | 338<!--e:ragr.A.NON_LOCATIVE.n_items--> | 342<!--e:ragr.B.NON_LOCATIVE.n_items--> |
| לא הפועל הנבדק | 61<!--e:ragr.A.NOT_TARGET.n_items--> | 62<!--e:ragr.B.NOT_TARGET.n_items--> |
| נמנע | 13<!--e:ragr.A.ABSTAINED.n_items--> | 15<!--e:ragr.B.ABSTAINED.n_items--> |

</div>

</div>
