<div dir="rtl" lang="he">

# חומר משלים לפרק 6

קובץ זה משלים את [פרק 6](SECTION_6.md). הוא כולל פרטי שיטה, טבלאות שאינן נחוצות לטיעון המרכזי, את טבלת העקיבות של כל המספרים בפרק ובקובץ זה, והוראות שחזור. המונחים ותוויות המעמד הם אלה של הפרק ושל [פרק 5](SECTION_5.md).

## נ1 פרטי שיטה

**המופעים ויחידות הפועל.** כל מילה שדיקטה תייגה כפועל במאגר העברית המודרנית היא מופע. מופע של ערך בלקסיקון של פרק 5 נספר במפתח של הערך, כמו בפרק 5. מופע אחר נספר ביחידת פועל, שהיא השורש יחד עם קבוצת הבניין (S – קל ונפעל, I – פיעל, פועל והתפעל, C – הפעיל והופעל); הבניין נגזר מצורת הלמה. כמה למות של דיקטה מאוחדות ביחידה אחת לפי כלל שנקבע מראש: קישור אוטומטי רק לצורת בינוני חד-משמעית באותו בניין, לאחר ביקורת של מדגם, וכל קישור אחר נבדק בנפרד. גם הבדיקה הזאת נעשתה בידי מודל בינה מלאכותית, כמו תיוג הכסף. למופע שדיקטה לא נתנה לו למה אין שורש, ולכן הוא נספר לפי הצורה הכתובה. ברמת הלמה, שהיא בדיקת רגישות, כל למה של דיקטה היא מפתח בפני עצמה.

**קביעת המבנה.** המערכת והכללים זהים לאלה של פרק 5 (סעיף 5.2 ו-נ1 בחומר המשלים שלו): אותו חילוץ של המושא הישיר וצירופי היחס, אותה גרסה של קביעת התפקידים (R0), ואותה רשימה של סוגי שמות. שום כלל לא כוונן לפרק זה.

**התצוגות.** התצוגה המלאה (כל הטקסטים שסופקו) היא הראשית. התצוגה המסוננת משמיטה טקסטים כפולים, ריקים ומחוץ לתקופה (פרק 2). בתצוגה "בלי שימושים פונקציונליים" מושמטים מופעים של רשימה סגורה של פרדיקטים קיומיים, אוגדיים ומודליים (כמו יש, היה, צריך, חייב) כשהם משמשים בתפקיד זה – עם משלים פסוקי או בלי מושא שמני. שימושים לקסיקליים שלהם נשארים בכל התצוגות, ושום מופע אינו נמחק מן הנתונים.

**ההשוואה לסיווג המאמר.** מפתח נכלל בהשוואה אם יש לו מחלקה במאמר (A, A/B או B). "כל המפתחות" כולל גם מפתחות משולבים, שבהם מופעים של ערך מן הלקסיקון שאי אפשר להבחין בינם לבין מופעים של פועל אחר; "ערך יחיד" כולל רק מפתחות של ערך אחד (בדיקת רגישות).

**המועמדים לשני המבנים.** שלושת המקורות הם: פעלים שהמערכת קבעה להם גם מבנה A וגם מבנה B; פעלים שיש להם גם מופעים עם מושא ישיר וצירוף ב- וגם מופעים עם מושא ישיר וצירוף מן; ופעלים שעוברים את מבחן ההחלפה של פרק 5. מבחן ההחלפה אינו נזקק לתפקידים: הוא סופר את שמות העצם שמופיעים אצל אותו פועל גם כמושא ישיר וגם כמשלים של אותה משפחת מילות יחס. מאה המועמדים השכיחים ביותר שאינם בלקסיקון נבדקו; מכל אחד נבחרו עשרה מופעים באקראי, חמישה מכל מבנה שקבעה המערכת. כללי הבחירה, ההגדרה של מופע לוקטיבי ("הפועל הנבדק", "לוקטיבי", "לא נמנע") וכלל ההכרעה (m = 1 ראשי, m = 2 רגישות) נקבעו לפני שהתוויות נקראו.

**סינון תוצרי השגיאה (סעיף 6.6).** הכללים נקבעו לפני ההרצה ונרשמו בסקריפט `scripts/section6_screen.py`:

1. **הצורה.** לכל פועל נקבעה מראש רשימה של תבניות צורה (עם תחיליות ו-, ש-, כש-, ה- אפשריות): צורות של הפועל עצמו; צורות של פועל אחר שעלול להיספר תחת אותה למה (`הביא`, `הוציא`, `הכניס` ו-`התכנס`, `זיכה`), כולל הבינוני, המקור והסביל שלהם; וצורות עמומות שמתאימות לשניהם, כמו `הבא` ("הבא בתור" או ציווי של `הביא`). פועל מקבל את מעמד (b) אם לאחר הוצאת הצורות של הפועל האחר לא נשאר לו מופע של כל מבנה. הוצאה של הצורות העמומות היא בדיקת רגישות בלבד.
2. **המושא.** מושא נחשב שמני אם הוא שם עצם, שם פרטי או כינוי (כולל כינוי מושא חבור), ואם הלמה של ראשו אינה מילת זמן או מידה מרשימה קבועה (שנה, יום, שבוע, חודש, שעה, דקה, רגע, פעם, בוקר, ערב, לילה, עשור, אחוז, שקל, דולר, מיליון, אלף, מאה, נקודה, מטר, קילומטר). פועל מקבל את מעמד (c) אם לאחר הוצאת המופעים בלי מושא שמני לא נשאר לו מופע של כל מבנה.
3. **שיקול דעת.** פועל שעבר את שני הכללים מקבל מעמד בשיקול דעת, על סמך מילות היחס וראשי המושאים והצירופים, והמעמד מסומן כפרשנות. כך נקבעו המעמדות של כל ארבעת הפעלים. מאחר שאף פועל לא סונן בכללים, הורחב השלב הזה גם למעמד (c), כשהמושאים שמניים אך אינם יכולים למלא את תפקידי המאמר; ההרחבה נרשמה בסקריפט.

הסינון קורא רק את טבלאות החילוץ ואת מזהי המופעים ותוויות המבנה של תיוג הכסף. הפלט כולל ספירות, צורות בודדות ולמות בודדות בלבד, ואינו כולל משפטים.

**בדיקת הבניין לפי צורת הלמה.** הבניין של יחידת פועל נגזר מצורת הלמה (למשל ה_י_ – הפעיל; נ___ – נפעל; הת___ – התפעל). הוא נבדק מול תיוג כסף של 200<!--e:char.template_check.lemmas--> למות עם 20 מופעים לפחות, ששבעת הבניינים שלהן מופו לשלוש קבוצות הבניין. מבין 133<!--e:char.template_check.comparable--> הלמות שאפשר היה להשוות, הסיווג הסכים עם תיוג הכסף ב-124<!--e:char.template_check.agree--> (93.2%<!--e:char.template_check.agree_share-->); ב-111/120<!--e:char.template_check.single.frac--> כשהסיווג נתן ערך יחיד. 56<!--e:char.template_check.proxy_unknown--> למות לא קיבלו בניין לפי צורתן; 17<!--e:char.template_check.silver_unclear--> סומנו בתיוג הכסף כלא ברורות ו-11<!--e:char.template_check.silver_not_a_verb--> כלא פועל.

**תיוג הכסף.** כל עבודת תיוג נעשתה בשני מעברים נפרדים של אותו מודל, עם הכרעה דטרמיניסטית ביניהם ובקרת איכות, והתוויות הוקפאו לפני כל שימוש. בבדיקת המופעים הסכימו המעברים בקפה של 0.902<!--e:both.job.kappa_first_run.frame.kappa--> על המבנה (n = 989<!--e:both.job.kappa_first_run.frame.n-->), 0.856<!--e:both.job.kappa_first_run.locative.kappa--> על השאלה אם המופע לוקטיבי ו-0.945<!--e:both.job.kappa_first_run.is_target_verb.kappa--> על השאלה אם המילה היא הפועל הנבדק. בבדיקת הבניין: 0.975<!--e:char.template_job.qc.kappa_template.kappa--> (n = 200<!--e:char.template_job.qc.kappa_template.n-->). התוויות ברמת המופע אינן מתפרסמות.

## נ2 טבלאות נוספות

### מחלקות הפעלים: בדיקות רגישות

**טבלה נ1.** מספר המפתחות בכל מחלקה, בניתוח הראשי ובבדיקות הרגישות. העמודה האחרונה: חלקה של המחלקה A/B במופעים. מעמד: ראשי (השורה הראשונה), רגישות (השאר).

| התצוגה | מפתחות | A | A/B | B | דו-משמעי | לא לוקטיבי | עדות לא מספקת | A/B: חלק מן המופעים |
|---|---|---|---|---|---|---|---|---|
| k = 1 (ראשי) | 63,163<!--e:cls.unit.full.all.k1.all.min1.TOTAL.n_verbs--> | 5,702<!--e:cls.unit.full.all.k1.all.min1.A.n_verbs--> | 5,967<!--e:cls.unit.full.all.k1.all.min1.A/B.n_verbs--> | 3,995<!--e:cls.unit.full.all.k1.all.min1.B.n_verbs--> | 326<!--e:cls.unit.full.all.k1.all.min1.AMBIGUOUS.n_verbs--> | 4,206<!--e:cls.unit.full.all.k1.all.min1.NON_LOCATIVE.n_verbs--> | 42,967<!--e:cls.unit.full.all.k1.all.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 93.8%<!--e:cls.unit.full.all.k1.all.min1.A/B.share_tokens--> |
| k = 2 | 63,163<!--e:cls.unit.full.all.k2.all.min1.TOTAL.n_verbs--> | 2,353<!--e:cls.unit.full.all.k2.all.min1.A.n_verbs--> | 3,843<!--e:cls.unit.full.all.k2.all.min1.A/B.n_verbs--> | 1,493<!--e:cls.unit.full.all.k2.all.min1.B.n_verbs--> | 326<!--e:cls.unit.full.all.k2.all.min1.AMBIGUOUS.n_verbs--> | 4,206<!--e:cls.unit.full.all.k2.all.min1.NON_LOCATIVE.n_verbs--> | 50,942<!--e:cls.unit.full.all.k2.all.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 91.8%<!--e:cls.unit.full.all.k2.all.min1.A/B.share_tokens--> |
| k = 3 | 63,163<!--e:cls.unit.full.all.k3.all.min1.TOTAL.n_verbs--> | 1,292<!--e:cls.unit.full.all.k3.all.min1.A.n_verbs--> | 3,033<!--e:cls.unit.full.all.k3.all.min1.A/B.n_verbs--> | 740<!--e:cls.unit.full.all.k3.all.min1.B.n_verbs--> | 326<!--e:cls.unit.full.all.k3.all.min1.AMBIGUOUS.n_verbs--> | 4,206<!--e:cls.unit.full.all.k3.all.min1.NON_LOCATIVE.n_verbs--> | 53,566<!--e:cls.unit.full.all.k3.all.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 90.3%<!--e:cls.unit.full.all.k3.all.min1.A/B.share_tokens--> |
| 20 מופעים לפחות | 10,021<!--e:cls.unit.full.all.k1.all.min20.TOTAL.n_verbs--> | 1,065<!--e:cls.unit.full.all.k1.all.min20.A.n_verbs--> | 4,569<!--e:cls.unit.full.all.k1.all.min20.A/B.n_verbs--> | 702<!--e:cls.unit.full.all.k1.all.min20.B.n_verbs--> | 30<!--e:cls.unit.full.all.k1.all.min20.AMBIGUOUS.n_verbs--> | 1,112<!--e:cls.unit.full.all.k1.all.min20.NON_LOCATIVE.n_verbs--> | 2,543<!--e:cls.unit.full.all.k1.all.min20.INSUFFICIENT_EVIDENCE.n_verbs--> | 94.7%<!--e:cls.unit.full.all.k1.all.min20.A/B.share_tokens--> |
| תצוגה מסוננת | 63,163<!--e:cls.unit.curated.all.k1.all.min1.TOTAL.n_verbs--> | 5,702<!--e:cls.unit.curated.all.k1.all.min1.A.n_verbs--> | 5,967<!--e:cls.unit.curated.all.k1.all.min1.A/B.n_verbs--> | 3,995<!--e:cls.unit.curated.all.k1.all.min1.B.n_verbs--> | 326<!--e:cls.unit.curated.all.k1.all.min1.AMBIGUOUS.n_verbs--> | 4,205<!--e:cls.unit.curated.all.k1.all.min1.NON_LOCATIVE.n_verbs--> | 42,968<!--e:cls.unit.curated.all.k1.all.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 93.8%<!--e:cls.unit.curated.all.k1.all.min1.A/B.share_tokens--> |
| בלי שימושים כפעלי עזר | 63,163<!--e:cls.unit.full.no_function_use.k1.all.min1.TOTAL.n_verbs--> | 5,702<!--e:cls.unit.full.no_function_use.k1.all.min1.A.n_verbs--> | 5,967<!--e:cls.unit.full.no_function_use.k1.all.min1.A/B.n_verbs--> | 3,995<!--e:cls.unit.full.no_function_use.k1.all.min1.B.n_verbs--> | 326<!--e:cls.unit.full.no_function_use.k1.all.min1.AMBIGUOUS.n_verbs--> | 4,204<!--e:cls.unit.full.no_function_use.k1.all.min1.NON_LOCATIVE.n_verbs--> | 42,969<!--e:cls.unit.full.no_function_use.k1.all.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 93.5%<!--e:cls.unit.full.no_function_use.k1.all.min1.A/B.share_tokens--> |
| רמת הלמה | 65,041<!--e:cls.lemma.full.all.k1.all.min1.TOTAL.n_verbs--> | 5,880<!--e:cls.lemma.full.all.k1.all.min1.A.n_verbs--> | 7,236<!--e:cls.lemma.full.all.k1.all.min1.A/B.n_verbs--> | 4,089<!--e:cls.lemma.full.all.k1.all.min1.B.n_verbs--> | 329<!--e:cls.lemma.full.all.k1.all.min1.AMBIGUOUS.n_verbs--> | 4,387<!--e:cls.lemma.full.all.k1.all.min1.NON_LOCATIVE.n_verbs--> | 43,120<!--e:cls.lemma.full.all.k1.all.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 92.5%<!--e:cls.lemma.full.all.k1.all.min1.A/B.share_tokens--> |

ההבדלים בין הניתוח הראשי לתצוגה המסוננת ולתצוגה בלי שימושים פונקציונליים זניחים. ברמת הלמה יש יותר מפתחות, משום שלמות שונות של אותה יחידת פועל נספרות בנפרד.

### סוגי המפתחות

**טבלה נ2.** מחלקות המפתחות לפי סוג המפתח (k = 1). מעמד: ראשי.

| סוג המפתח | מפתחות | A | A/B | B | דו-משמעי | לא לוקטיבי | עדות לא מספקת | מופעים |
|---|---|---|---|---|---|---|---|---|
| פעלי הלקסיקון | 1,320<!--e:cls.unit.full.all.k1.lexicon.min1.TOTAL.n_verbs--> | 294<!--e:cls.unit.full.all.k1.lexicon.min1.A.n_verbs--> | 330<!--e:cls.unit.full.all.k1.lexicon.min1.A/B.n_verbs--> | 87<!--e:cls.unit.full.all.k1.lexicon.min1.B.n_verbs--> | 13<!--e:cls.unit.full.all.k1.lexicon.min1.AMBIGUOUS.n_verbs--> | 29<!--e:cls.unit.full.all.k1.lexicon.min1.NON_LOCATIVE.n_verbs--> | 567<!--e:cls.unit.full.all.k1.lexicon.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 2,073,863<!--e:cls.unit.full.all.k1.lexicon.min1.TOTAL.n_tokens--> |
| יחידות פועל | 15,856<!--e:cls.unit.full.all.k1.unit.min1.TOTAL.n_verbs--> | 1,422<!--e:cls.unit.full.all.k1.unit.min1.A.n_verbs--> | 2,869<!--e:cls.unit.full.all.k1.unit.min1.A/B.n_verbs--> | 1,104<!--e:cls.unit.full.all.k1.unit.min1.B.n_verbs--> | 83<!--e:cls.unit.full.all.k1.unit.min1.AMBIGUOUS.n_verbs--> | 1,046<!--e:cls.unit.full.all.k1.unit.min1.NON_LOCATIVE.n_verbs--> | 9,332<!--e:cls.unit.full.all.k1.unit.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 16,559,627<!--e:cls.unit.full.all.k1.unit.min1.TOTAL.n_tokens--> |
| צורות ללא למה | 45,987<!--e:cls.unit.full.all.k1.unlemmatized.min1.TOTAL.n_verbs--> | 3,986<!--e:cls.unit.full.all.k1.unlemmatized.min1.A.n_verbs--> | 2,768<!--e:cls.unit.full.all.k1.unlemmatized.min1.A/B.n_verbs--> | 2,804<!--e:cls.unit.full.all.k1.unlemmatized.min1.B.n_verbs--> | 230<!--e:cls.unit.full.all.k1.unlemmatized.min1.AMBIGUOUS.n_verbs--> | 3,131<!--e:cls.unit.full.all.k1.unlemmatized.min1.NON_LOCATIVE.n_verbs--> | 33,068<!--e:cls.unit.full.all.k1.unlemmatized.min1.INSUFFICIENT_EVIDENCE.n_verbs--> | 978,965<!--e:cls.unit.full.all.k1.unlemmatized.min1.TOTAL.n_tokens--> |

### צורות ללא למה

**טבלה נ3.** קביעת המבנה במופעים שדיקטה לא נתנה להם למה. מעמד: תיאורי.

| התוצאה | מופעים | חלק |
|---|---|---|
| מבנה A | 66,353<!--e:unl.full.outcome.A.n--> | 6.8%<!--e:unl.full.outcome.A.share--> |
| מבנה B | 37,840<!--e:unl.full.outcome.B.n--> | 3.9%<!--e:unl.full.outcome.B.share--> |
| דו-משמעי | 5,240<!--e:unl.full.outcome.AMBIGUOUS.n--> | 0.5%<!--e:unl.full.outcome.AMBIGUOUS.share--> |
| לא לוקטיבי | 121,876<!--e:unl.full.outcome.NON_LOCATIVE.n--> | 12.4%<!--e:unl.full.outcome.NON_LOCATIVE.share--> |
| לא נקבע | 747,656<!--e:unl.full.outcome.UNDETERMINED.n--> | 76.4%<!--e:unl.full.outcome.UNDETERMINED.share--> |

### סוגות

**טבלה נ4.** קביעת המבנה במופעים, וחלקה של המחלקה A/B במופעים, לפי סוגה. מעמד: תיאורי.

| הסוגה | מופעים | מבנה A | מבנה B | לא לוקטיבי | לא נקבע | A/B: חלק מן המופעים |
|---|---|---|---|---|---|---|
| כל המאגר | 19,612,455<!--e:out.full.ALL.TOTAL.n_instances--> | 6.7%<!--e:out.full.ALL.A.share--> | 3.4%<!--e:out.full.ALL.B.share--> | 12.6%<!--e:out.full.ALL.NON_LOCATIVE.share--> | 76.8%<!--e:out.full.ALL.UNDETERMINED.share--> | 93.8%<!--e:gcls.full.ALL.A/B.share--> |
| חדשות | 16,245,840<!--e:out.full.news.TOTAL.n_instances--> | 7.0%<!--e:out.full.news.A.share--> | 3.6%<!--e:out.full.news.B.share--> | 12.7%<!--e:out.full.news.NON_LOCATIVE.share--> | 76.1%<!--e:out.full.news.UNDETERMINED.share--> | 93.7%<!--e:gcls.full.news.A/B.share--> |
| דיוני הכנסת | 1,754,252<!--e:out.full.kneset.TOTAL.n_instances--> | 5.8%<!--e:out.full.kneset.A.share--> | 2.8%<!--e:out.full.kneset.B.share--> | 12.7%<!--e:out.full.kneset.NON_LOCATIVE.share--> | 78.3%<!--e:out.full.kneset.UNDETERMINED.share--> | 95.3%<!--e:gcls.full.kneset.A/B.share--> |
| בלוגים | 1,015,807<!--e:out.full.blogs.TOTAL.n_instances--> | 4.0%<!--e:out.full.blogs.A.share--> | 2.6%<!--e:out.full.blogs.B.share--> | 12.8%<!--e:out.full.blogs.NON_LOCATIVE.share--> | 80.3%<!--e:out.full.blogs.UNDETERMINED.share--> | 93.1%<!--e:gcls.full.blogs.A/B.share--> |
| רפואה | 297,421<!--e:out.full.medical.TOTAL.n_instances--> | 4.3%<!--e:out.full.medical.A.share--> | 1.7%<!--e:out.full.medical.B.share--> | 8.2%<!--e:out.full.medical.NON_LOCATIVE.share--> | 85.7%<!--e:out.full.medical.UNDETERMINED.share--> | 94.7%<!--e:gcls.full.medical.A/B.share--> |
| ספרות | 184,699<!--e:out.full.literary.TOTAL.n_instances--> | 5.8%<!--e:out.full.literary.A.share--> | 3.4%<!--e:out.full.literary.B.share--> | 11.5%<!--e:out.full.literary.NON_LOCATIVE.share--> | 78.8%<!--e:out.full.literary.UNDETERMINED.share--> | 91.9%<!--e:gcls.full.literary.A/B.share--> |
| פורום תפוז | 114,436<!--e:out.full.tapuz.TOTAL.n_instances--> | 5.2%<!--e:out.full.tapuz.A.share--> | 3.8%<!--e:out.full.tapuz.B.share--> | 9.4%<!--e:out.full.tapuz.NON_LOCATIVE.share--> | 81.1%<!--e:out.full.tapuz.UNDETERMINED.share--> | 90.0%<!--e:gcls.full.tapuz.A/B.share--> |

![קביעת המבנה ומחלקות הפעלים לפי סוגה](../results/s6/figures/f2_genre.png)

**איור נ1.** קביעת המבנה במופעים לפי סוגה. מעמד: תיאורי.

### ההשוואה לסיווג המאמר

**טבלה נ5.** התאמה למאמר לפי קבוצת המפתחות והסף. מעמד: ראשי (השורה הראשונה), רגישות (השאר).

| מפתחות | k | מפתחות | מסווגים A, A/B או B | תואמים | macro-F1 |
|---|---|---|---|---|---|
| כל המפתחות | 1 | 962<!--e:eval.paper.k1_comparable.keys--> | 538<!--e:eval.paper.k1_comparable.decided--> | 226<!--e:eval.paper.k1_comparable.agree--> | 0.251<!--e:eval.paper.k1_comparable.macro_f1--> |
| כל המפתחות | 2 | 962<!--e:eval.paper.k2_comparable.keys--> | 361<!--e:eval.paper.k2_comparable.decided--> | 137<!--e:eval.paper.k2_comparable.agree--> | 0.187<!--e:eval.paper.k2_comparable.macro_f1--> |
| כל המפתחות | 3 | 962<!--e:eval.paper.k3_comparable.keys--> | 279<!--e:eval.paper.k3_comparable.decided--> | 100<!--e:eval.paper.k3_comparable.agree--> | 0.151<!--e:eval.paper.k3_comparable.macro_f1--> |
| ערך יחיד | 1 | 147<!--e:eval.paper.k1_exact.keys--> | 139<!--e:eval.paper.k1_exact.decided--> | 41<!--e:eval.paper.k1_exact.agree--> | 0.216<!--e:eval.paper.k1_exact.macro_f1--> |
| ערך יחיד | 2 | 147<!--e:eval.paper.k2_exact.keys--> | 132<!--e:eval.paper.k2_exact.decided--> | 39<!--e:eval.paper.k2_exact.agree--> | 0.190<!--e:eval.paper.k2_exact.macro_f1--> |
| ערך יחיד | 3 | 147<!--e:eval.paper.k3_exact.keys--> | 123<!--e:eval.paper.k3_exact.decided--> | 36<!--e:eval.paper.k3_exact.agree--> | 0.181<!--e:eval.paper.k3_exact.macro_f1--> |

**טבלה נ6.** מחלקות המערכת (שורות) לעומת סיווג המאמר (עמודות), בכל המפתחות וב-k = 1. מעמד: ראשי.

| מחלקה במאגר \ במאמר | A | A/B | B |
|---|---|---|---|
| A | 157<!--e:pconf.k1.comparable.A.A.n_keys--> | 25<!--e:pconf.k1.comparable.A/B.A.n_keys--> | 33<!--e:pconf.k1.comparable.B.A.n_keys--> |
| A/B | 165<!--e:pconf.k1.comparable.A.A/B.n_keys--> | 56<!--e:pconf.k1.comparable.A/B.A/B.n_keys--> | 49<!--e:pconf.k1.comparable.B.A/B.n_keys--> |
| B | 34<!--e:pconf.k1.comparable.A.B.n_keys--> | 6<!--e:pconf.k1.comparable.A/B.B.n_keys--> | 13<!--e:pconf.k1.comparable.B.B.n_keys--> |
| דו-משמעי | 9<!--e:pconf.k1.comparable.A.AMBIGUOUS.n_keys--> | 2<!--e:pconf.k1.comparable.A/B.AMBIGUOUS.n_keys--> | 0<!--e:pconf.k1.comparable.B.AMBIGUOUS.n_keys--> |
| לא לוקטיבי | 13<!--e:pconf.k1.comparable.A.NON_LOCATIVE.n_keys--> | 3<!--e:pconf.k1.comparable.A/B.NON_LOCATIVE.n_keys--> | 9<!--e:pconf.k1.comparable.B.NON_LOCATIVE.n_keys--> |
| עדות לא מספקת | 283<!--e:pconf.k1.comparable.A.INSUFFICIENT_EVIDENCE.n_keys--> | 46<!--e:pconf.k1.comparable.A/B.INSUFFICIENT_EVIDENCE.n_keys--> | 59<!--e:pconf.k1.comparable.B.INSUFFICIENT_EVIDENCE.n_keys--> |

### המועמדים לשני המבנים

**טבלה נ7.** יחידות הפועל המועמדות לפי צירוף המקורות שבהם הן מופיעות, ומספר היחידות שנבדקו. מעמד: תיאורי.

| המקורות | יחידות | מהן נבדקו |
|---|---|---|
| A ו-B | 1,603<!--e:pool.a_and_b.n_units--> | 0<!--e:pool.a_and_b.n_reviewed--> |
| A ו-B + דפוסי משלימים | 658<!--e:pool.a_and_b+signatures.n_units--> | 0<!--e:pool.a_and_b+signatures.n_reviewed--> |
| A ו-B + דפוסי משלימים + מבחן ההחלפה | 2,496<!--e:pool.a_and_b+signatures+swap.n_units--> | 99<!--e:pool.a_and_b+signatures+swap.n_reviewed--> |
| A ו-B + מבחן ההחלפה | 880<!--e:pool.a_and_b+swap.n_units--> | 1<!--e:pool.a_and_b+swap.n_reviewed--> |
| דפוסי משלימים | 716<!--e:pool.signatures.n_units--> | 0<!--e:pool.signatures.n_reviewed--> |
| דפוסי משלימים + מבחן ההחלפה | 230<!--e:pool.signatures+swap.n_units--> | 0<!--e:pool.signatures+swap.n_reviewed--> |
| מבחן ההחלפה | 990<!--e:pool.swap.n_units--> | 0<!--e:pool.swap.n_reviewed--> |

**טבלה נ8.** הכרעת תיוג הכסף במופעים שנבדקו, לפי המבנה שקבעה המערכת. מעמד: תיאורי.

| הכרעת תיוג הכסף | המערכת: A | המערכת: B |
|---|---|---|
| מבנה A | 88<!--e:ragr.A.A.n_items--> | 72<!--e:ragr.B.A.n_items--> |
| מבנה B | 0<!--e:ragr.A.B.n_items--> | 7<!--e:ragr.B.B.n_items--> |
| דו-משמעי | 0<!--e:ragr.A.AMBIGUOUS.n_items--> | 2<!--e:ragr.B.AMBIGUOUS.n_items--> |
| לא לוקטיבי | 338<!--e:ragr.A.NON_LOCATIVE.n_items--> | 342<!--e:ragr.B.NON_LOCATIVE.n_items--> |
| לא הפועל הנבדק | 61<!--e:ragr.A.NOT_TARGET.n_items--> | 62<!--e:ragr.B.NOT_TARGET.n_items--> |
| נמנע | 13<!--e:ragr.A.ABSTAINED.n_items--> | 15<!--e:ragr.B.ABSTAINED.n_items--> |

## נ3 עקיבות המספרים

<!-- APPENDIX-A START -->
כל מספר בפרק ובקובץ זה שנלקח מן התוצאות מסומן בתג נסתר, והסקריפט `scripts/section6_qc.py` בודק שהוא זהה לערך שבמפת הראיות (`results/s6/evidence/evidence_map.csv`). הטבלה נבנית מחדש מן התגים בכל הרצה.

| # | הערך | מופיע ב- | מזהה הראיה | מקור | בורר | שדה | מעמד |
|---|---|---|---|---|---|---|---|
| 1 | 19,612,455 | פרק | `cls.unit.full.all.k1.all.min1.TOTAL.n_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1 | sum(n_tokens) | primary |
| 2 | 63,163 | פרק + משלים | `cls.unit.full.all.k1.all.min1.TOTAL.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1 | sum(n_verbs) | primary |
| 3 | 1,320 | פרק + משלים | `cls.unit.full.all.k1.lexicon.min1.TOTAL.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=lexicon, min_tokens=1 | sum(n_verbs) | descriptive |
| 4 | 15,856 | פרק + משלים | `cls.unit.full.all.k1.unit.min1.TOTAL.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unit, min_tokens=1 | sum(n_verbs) | descriptive |
| 5 | 45,987 | פרק + משלים | `cls.unit.full.all.k1.unlemmatized.min1.TOTAL.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unlemmatized, min_tokens=1 | sum(n_verbs) | descriptive |
| 6 | 5,702 | פרק + משלים | `cls.unit.full.all.k1.all.min1.A.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=A | n_verbs | primary |
| 7 | 9.0% | פרק | `cls.unit.full.all.k1.all.min1.A.share_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=A | share_verbs | primary |
| 8 | 403,563 | פרק | `cls.unit.full.all.k1.all.min1.A.n_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=A | n_tokens | primary |
| 9 | 2.1% | פרק | `cls.unit.full.all.k1.all.min1.A.share_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=A | share_tokens | primary |
| 10 | 5,967 | פרק + משלים | `cls.unit.full.all.k1.all.min1.A/B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=A/B | n_verbs | primary |
| 11 | 9.5% | פרק | `cls.unit.full.all.k1.all.min1.A/B.share_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=A/B | share_verbs | primary |
| 12 | 18,401,408 | פרק | `cls.unit.full.all.k1.all.min1.A/B.n_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=A/B | n_tokens | primary |
| 13 | 93.8% | פרק + משלים | `cls.unit.full.all.k1.all.min1.A/B.share_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=A/B | share_tokens | primary |
| 14 | 3,995 | פרק + משלים | `cls.unit.full.all.k1.all.min1.B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=B | n_verbs | primary |
| 15 | 6.3% | פרק | `cls.unit.full.all.k1.all.min1.B.share_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=B | share_verbs | primary |
| 16 | 205,281 | פרק | `cls.unit.full.all.k1.all.min1.B.n_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=B | n_tokens | primary |
| 17 | 1.0% | פרק | `cls.unit.full.all.k1.all.min1.B.share_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=B | share_tokens | primary |
| 18 | 326 | פרק + משלים | `cls.unit.full.all.k1.all.min1.AMBIGUOUS.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=AMBIGUOUS | n_verbs | primary |
| 19 | 0.5% | פרק | `cls.unit.full.all.k1.all.min1.AMBIGUOUS.share_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=AMBIGUOUS | share_verbs | primary |
| 20 | 4,326 | פרק | `cls.unit.full.all.k1.all.min1.AMBIGUOUS.n_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=AMBIGUOUS | n_tokens | primary |
| 21 | 0.02% | פרק | `cls.unit.full.all.k1.all.min1.AMBIGUOUS.share_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=AMBIGUOUS | share_tokens | primary |
| 22 | 4,206 | פרק + משלים | `cls.unit.full.all.k1.all.min1.NON_LOCATIVE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=NON_LOCATIVE | n_verbs | primary |
| 23 | 6.7% | פרק | `cls.unit.full.all.k1.all.min1.NON_LOCATIVE.share_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=NON_LOCATIVE | share_verbs | primary |
| 24 | 284,039 | פרק | `cls.unit.full.all.k1.all.min1.NON_LOCATIVE.n_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=NON_LOCATIVE | n_tokens | primary |
| 25 | 1.4% | פרק | `cls.unit.full.all.k1.all.min1.NON_LOCATIVE.share_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=NON_LOCATIVE | share_tokens | primary |
| 26 | 42,967 | פרק + משלים | `cls.unit.full.all.k1.all.min1.INSUFFICIENT_EVIDENCE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=INSUFFICIENT_EVIDENCE | n_verbs | primary |
| 27 | 68.0% | פרק | `cls.unit.full.all.k1.all.min1.INSUFFICIENT_EVIDENCE.share_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=INSUFFICIENT_EVIDENCE | share_verbs | primary |
| 28 | 313,838 | פרק | `cls.unit.full.all.k1.all.min1.INSUFFICIENT_EVIDENCE.n_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=INSUFFICIENT_EVIDENCE | n_tokens | primary |
| 29 | 1.6% | פרק | `cls.unit.full.all.k1.all.min1.INSUFFICIENT_EVIDENCE.share_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=INSUFFICIENT_EVIDENCE | share_tokens | primary |
| 30 | 10,021 | פרק + משלים | `cls.unit.full.all.k1.all.min20.TOTAL.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=20 | sum(n_verbs) | sensitivity |
| 31 | 25.4% | פרק | `cls.unit.full.all.k1.all.min20.INSUFFICIENT_EVIDENCE.share_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=20, class=INSUFFICIENT_EVIDENCE | share_verbs | sensitivity |
| 32 | 76.8% | פרק + משלים | `out.full.ALL.UNDETERMINED.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=ALL, outcome=UNDETERMINED | share | descriptive |
| 33 | 76.1% | פרק + משלים | `out.full.news.UNDETERMINED.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=news, outcome=UNDETERMINED | share | descriptive |
| 34 | 85.7% | פרק + משלים | `out.full.medical.UNDETERMINED.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=medical, outcome=UNDETERMINED | share | descriptive |
| 35 | 3,033 | פרק + משלים | `cls.unit.full.all.k3.all.min1.A/B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=3, key_kind=all, min_tokens=1, class=A/B | n_verbs | sensitivity |
| 36 | 90.3% | פרק + משלים | `cls.unit.full.all.k3.all.min1.A/B.share_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=3, key_kind=all, min_tokens=1, class=A/B | share_tokens | sensitivity |
| 37 | 45.6% | פרק | `cls.unit.full.all.k1.all.min20.A/B.share_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=20, class=A/B | share_verbs | sensitivity |
| 38 | 978,965 | פרק | `unl.full.tokens.-.n` | `results/s6/tables/unlemmatized.csv` | view=full, measure=tokens, value= | n | descriptive |
| 39 | 5.0% | פרק | `unl.full.tokens.-.share` | `results/s6/tables/unlemmatized.csv` | view=full, measure=tokens, value= | share | descriptive |
| 40 | 45,987 | פרק | `unl.full.types.-.n` | `results/s6/tables/unlemmatized.csv` | view=full, measure=types, value= | n | descriptive |
| 41 | 76.4% | פרק + משלים | `unl.full.outcome.UNDETERMINED.share` | `results/s6/tables/unlemmatized.csv` | view=full, measure=outcome, value=UNDETERMINED | share | descriptive |
| 42 | 90.1% | פרק | `gcls.full.tapuz.A/B.share` | `results/s6/tables/class_tokens_by_genre.csv` | view=full, genre=tapuz, class_primary=A/B | share | descriptive |
| 43 | 95.3% | פרק + משלים | `gcls.full.kneset.A/B.share` | `results/s6/tables/class_tokens_by_genre.csv` | view=full, genre=kneset, class_primary=A/B | share | descriptive |
| 44 | 962 | פרק + משלים | `eval.paper.k1_comparable.keys` | `results/s6/eval/summary.json` | paper.k1_comparable.keys | value | primary |
| 45 | 147 | פרק + משלים | `eval.paper.k1_exact.keys` | `results/s6/eval/summary.json` | paper.k1_exact.keys | value | primary |
| 46 | 661 | פרק | `prf.k1.comparable.A.n_paper` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=A | n_paper | primary |
| 47 | 0.730 | פרק | `prf.k1.comparable.A.precision` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=A | precision | primary |
| 48 | 0.238 | פרק | `prf.k1.comparable.A.recall` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=A | recall | primary |
| 49 | 0.358 | פרק | `prf.k1.comparable.A.f1` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=A | f1 | primary |
| 50 | 138 | פרק | `prf.k1.comparable.A/B.n_paper` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=A/B | n_paper | primary |
| 51 | 0.207 | פרק | `prf.k1.comparable.A/B.precision` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=A/B | precision | primary |
| 52 | 0.406 | פרק | `prf.k1.comparable.A/B.recall` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=A/B | recall | primary |
| 53 | 0.275 | פרק | `prf.k1.comparable.A/B.f1` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=A/B | f1 | primary |
| 54 | 163 | פרק | `prf.k1.comparable.B.n_paper` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=B | n_paper | primary |
| 55 | 0.245 | פרק | `prf.k1.comparable.B.precision` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=B | precision | primary |
| 56 | 0.080 | פרק | `prf.k1.comparable.B.recall` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=B | recall | primary |
| 57 | 0.120 | פרק | `prf.k1.comparable.B.f1` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=B | f1 | primary |
| 58 | 0.251 | פרק | `prf.k1.comparable.MACRO.f1` | `results/s6/eval/paper_prf.csv` | k=1, key_set=comparable, class=MACRO | f1 | primary |
| 59 | 226/538 | פרק | `eval.paper.k1_comparable.agree_of_decided` | `results/s6/eval/summary.json` | paper.k1_comparable | agree/decided | primary |
| 60 | 0.187 | פרק + משלים | `eval.paper.k2_comparable.macro_f1` | `results/s6/eval/summary.json` | paper.k2_comparable.macro_f1 | value | primary |
| 61 | 0.151 | פרק + משלים | `eval.paper.k3_comparable.macro_f1` | `results/s6/eval/summary.json` | paper.k3_comparable.macro_f1 | value | primary |
| 62 | 165 | פרק + משלים | `pconf.k1.comparable.A.A/B.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=A, modern_class=A/B | n_keys | primary |
| 63 | 283 | פרק + משלים | `pconf.k1.comparable.A.INSUFFICIENT_EVIDENCE.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=A, modern_class=INSUFFICIENT_EVIDENCE | n_keys | primary |
| 64 | 13 | פרק + משלים | `pconf.k1.comparable.B.B.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=B, modern_class=B | n_keys | primary |
| 65 | 49 | פרק + משלים | `pconf.k1.comparable.B.A/B.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=B, modern_class=A/B | n_keys | primary |
| 66 | 44 | פרק | `eval.mh_vs_section5.entries` | `results/s6/eval/summary.json` | mh_vs_section5.entries | value | primary |
| 67 | 16/16 | פרק | `eval.mh.preserved_alternation.consistent.frac` | `results/s6/eval/summary.json` | mh.predictions.preserved_alternation | consistent/sum | primary |
| 68 | 1/9 | פרק | `eval.mh.lost_frame_A_survives.consistent.frac` | `results/s6/eval/summary.json` | mh.predictions.lost_frame_A_survives | consistent/sum | primary |
| 69 | 8/9 | פרק | `eval.mh.lost_frame_A_survives.inconsistent.frac` | `results/s6/eval/summary.json` | mh.predictions.lost_frame_A_survives | inconsistent/sum | primary |
| 70 | 3/5 | פרק | `eval.mh.mh_alternates.consistent.frac` | `results/s6/eval/summary.json` | mh.predictions.mh_alternates | consistent/sum | primary |
| 71 | 1/5 | פרק | `eval.mh.mh_alternates.inconsistent.frac` | `results/s6/eval/summary.json` | mh.predictions.mh_alternates | inconsistent/sum | primary |
| 72 | 1/5 | פרק | `eval.mh.mh_alternates.insufficient_evidence.frac` | `results/s6/eval/summary.json` | mh.predictions.mh_alternates | insufficient_evidence/sum | primary |
| 73 | 3/9 | פרק | `eval.mh.mh_new_alternator.consistent.frac` | `results/s6/eval/summary.json` | mh.predictions.mh_new_alternator | consistent/sum | primary |
| 74 | 6/9 | פרק | `eval.mh.mh_new_alternator.insufficient_evidence.frac` | `results/s6/eval/summary.json` | mh.predictions.mh_new_alternator | insufficient_evidence/sum | primary |
| 75 | 5/5 | פרק | `eval.mh.mh_manner_locative.consistent.frac` | `results/s6/eval/summary.json` | mh.predictions.mh_manner_locative | consistent/sum | primary |
| 76 | 2/148 | פרק | `eval.never_b.frac` | `results/s6/eval/summary.json` | mh.never_B | modern_B_vs_paper/entries | primary |
| 77 | 7,573 | פרק | `both.candidates` | `results/s6/both/summary.json` | candidates | value | exploratory |
| 78 | 2,496 | פרק + משלים | `pool.a_and_b+signatures+swap.n_units` | `results/s6/both/candidate_pools.csv` | sources=a_and_b¦signatures¦swap | n_units | descriptive |
| 79 | 1,000 | פרק | `both.reviewed_items` | `results/s6/both/summary.json` | reviewed_items | value | exploratory |
| 80 | 100 | פרק | `both.reviewed_units` | `results/s6/both/summary.json` | reviewed_units | value | exploratory |
| 81 | 0.90 | פרק | `both.job.kappa_first_run.frame.kappa` | `results/s6/both/summary.json` | job.kappa_first_run.frame.kappa | value | exploratory |
| 82 | 0.87–0.93 | פרק | `both.job.kappa_first_run.frame.ci95` | `results/s6/both/summary.json` | job.kappa_first_run.frame.ci95 | [lo, hi] | exploratory |
| 83 | 3.0% | פרק | `both.job.abstention_share` | `results/s6/both/summary.json` | job.abstention_share | value | exploratory |
| 84 | 680 | פרק | `both.silver_decisions.NON_LOCATIVE` | `results/s6/both/summary.json` | silver_decisions.NON_LOCATIVE | value | exploratory |
| 85 | 123 | פרק | `both.silver_decisions.NOT_TARGET` | `results/s6/both/summary.json` | silver_decisions.NOT_TARGET | value | exploratory |
| 86 | 160 | פרק | `both.silver_decisions.A` | `results/s6/both/summary.json` | silver_decisions.A | value | exploratory |
| 87 | 7 | פרק | `both.silver_decisions.B` | `results/s6/both/summary.json` | silver_decisions.B | value | exploratory |
| 88 | 4 | פרק | `both.verdict_m1.CONFIRMED` | `results/s6/both/summary.json` | verdict_m1.CONFIRMED | value | exploratory |
| 89 | 1 | פרק | `both.verdict_m2.CONFIRMED` | `results/s6/both/summary.json` | verdict_m2.CONFIRMED | value | exploratory |
| 90 | 28 | פרק | `both.verdict_m1.NOT_CONFIRMED` | `results/s6/both/summary.json` | verdict_m1.NOT_CONFIRMED | value | exploratory |
| 91 | 31 | פרק | `both.verdict_m2.NOT_CONFIRMED` | `results/s6/both/summary.json` | verdict_m2.NOT_CONFIRMED | value | exploratory |
| 92 | 68 | פרק | `both.verdict_m1.UNDECIDED` | `results/s6/both/summary.json` | verdict_m1.UNDECIDED | value | exploratory |
| 93 | 68 | פרק | `both.verdict_m2.UNDECIDED` | `results/s6/both/summary.json` | verdict_m2.UNDECIDED | value | exploratory |
| 94 | 27 | פרק | `rev.not_confirmed_m1.with_A` | `results/s6/both/confirmation.csv` | verdict_m1=NOT_CONFIRMED | count(n_frame_a > 0) | exploratory |
| 95 | 0 | פרק | `rev.not_confirmed_m1.with_B` | `results/s6/both/confirmation.csv` | verdict_m1=NOT_CONFIRMED | count(n_frame_b > 0) | exploratory |
| 96 | 88/426 | פרק | `both.r0_vs_silver.A.frac` | `results/s6/both/summary.json` | agreement_r0_decided.by_outcome.A | agree/n | exploratory |
| 97 | 7/423 | פרק | `both.r0_vs_silver.B.frac` | `results/s6/both/summary.json` | agreement_r0_decided.by_outcome.B | agree/n | exploratory |
| 98 | 342 | פרק + משלים | `ragr.B.NON_LOCATIVE.n_items` | `results/s6/both/review_agreement.csv` | r0_outcome=B, silver_decision=NON_LOCATIVE | n_items | descriptive |
| 99 | 72 | פרק + משלים | `ragr.B.A.n_items` | `results/s6/both/review_agreement.csv` | r0_outcome=B, silver_decision=A | n_items | descriptive |
| 100 | 22 | פרק | `scrsum.supporting_instances` | `results/s6/characterize/screen/summary.json` | supporting_instances | value | exploratory |
| 101 | 1 | פרק | `scr.unit:יצא.n_not_genuine` | `results/s6/characterize/screen/status.csv` | unit=unit:יצא | n_not_genuine | exploratory |
| 102 | 0 | פרק | `scr.unit:זכה.b_base_strict` | `results/s6/characterize/screen/status.csv` | unit=unit:זכה | b_base_strict | exploratory |
| 103 | 101,734 | פרק | `rev.unit:בא.n_tokens` | `results/s6/both/confirmation.csv` | unit=unit:בא | n_tokens | exploratory |
| 104 | 2 | פרק | `scr.unit:בא.a_all` | `results/s6/characterize/screen/status.csv` | unit=unit:בא | a_all | exploratory |
| 105 | 1 | פרק | `scr.unit:בא.b_all` | `results/s6/characterize/screen/status.csv` | unit=unit:בא | b_all | exploratory |
| 106 | 0 | פרק | `scr.unit:בא.n_nonbase` | `results/s6/characterize/screen/status.csv` | unit=unit:בא | n_nonbase | exploratory |
| 107 | 0 | פרק | `scr.unit:בא.n_not_genuine` | `results/s6/characterize/screen/status.csv` | unit=unit:בא | n_not_genuine | exploratory |
| 108 | 1 | פרק | `scrpp.unit:בא.A.EL` | `results/s6/characterize/screen/preps.csv` | unit=unit:בא, frame=A, p_family=EL | sum(n) | exploratory |
| 109 | 1 | פרק | `scrpp.unit:בא.A.none` | `results/s6/characterize/screen/preps.csv` | unit=unit:בא, frame=A, p_family=none | sum(n) | exploratory |
| 110 | 1 | פרק | `scrpp.unit:בא.B.none` | `results/s6/characterize/screen/preps.csv` | unit=unit:בא, frame=B, p_family=none | sum(n) | exploratory |
| 111 | לא נקבעו | פרק | `scr.unit:בא.semantic_field` | `results/s6/characterize/screen/status.csv` | unit=unit:בא | semantic_field | exploratory |
| 112 | תוצר ניתוח או תפקידים | פרק | `scr.unit:בא.status` | `results/s6/characterize/screen/status.csv` | unit=unit:בא | status | exploratory |
| 113 | 87,929 | פרק | `rev.unit:יצא.n_tokens` | `results/s6/both/confirmation.csv` | unit=unit:יצא | n_tokens | exploratory |
| 114 | 4 | פרק | `scr.unit:יצא.a_all` | `results/s6/characterize/screen/status.csv` | unit=unit:יצא | a_all | exploratory |
| 115 | 3 | פרק | `scr.unit:יצא.b_all` | `results/s6/characterize/screen/status.csv` | unit=unit:יצא | b_all | exploratory |
| 116 | 0 | פרק | `scr.unit:יצא.n_nonbase` | `results/s6/characterize/screen/status.csv` | unit=unit:יצא | n_nonbase | exploratory |
| 117 | 3 | פרק | `scrpp.unit:יצא.A.MIN` | `results/s6/characterize/screen/preps.csv` | unit=unit:יצא, frame=A, p_family=MIN | sum(n) | exploratory |
| 118 | 2 | פרק | `scrpp.unit:יצא.A.B` | `results/s6/characterize/screen/preps.csv` | unit=unit:יצא, frame=A, p_family=B | sum(n) | exploratory |
| 119 | 1 | פרק | `scrpp.unit:יצא.B.B` | `results/s6/characterize/screen/preps.csv` | unit=unit:יצא, frame=B, p_family=B | sum(n) | exploratory |
| 120 | 1 | פרק | `scrpp.unit:יצא.B.OTHER` | `results/s6/characterize/screen/preps.csv` | unit=unit:יצא, frame=B, p_family=OTHER | sum(n) | exploratory |
| 121 | 1 | פרק | `scrpp.unit:יצא.B.none` | `results/s6/characterize/screen/preps.csv` | unit=unit:יצא, frame=B, p_family=none | sum(n) | exploratory |
| 122 | לא נקבעו | פרק | `scr.unit:יצא.semantic_field` | `results/s6/characterize/screen/status.csv` | unit=unit:יצא | semantic_field | exploratory |
| 123 | תוצר ניתוח או תפקידים | פרק | `scr.unit:יצא.status` | `results/s6/characterize/screen/status.csv` | unit=unit:יצא | status | exploratory |
| 124 | 72,863 | פרק | `rev.unit:נכנס.n_tokens` | `results/s6/both/confirmation.csv` | unit=unit:נכנס | n_tokens | exploratory |
| 125 | 8 | פרק | `scr.unit:נכנס.a_all` | `results/s6/characterize/screen/status.csv` | unit=unit:נכנס | a_all | exploratory |
| 126 | 1 | פרק | `scr.unit:נכנס.b_all` | `results/s6/characterize/screen/status.csv` | unit=unit:נכנס | b_all | exploratory |
| 127 | 0 | פרק | `scr.unit:נכנס.n_nonbase` | `results/s6/characterize/screen/status.csv` | unit=unit:נכנס | n_nonbase | exploratory |
| 128 | 0 | פרק | `scr.unit:נכנס.n_not_genuine` | `results/s6/characterize/screen/status.csv` | unit=unit:נכנס | n_not_genuine | exploratory |
| 129 | 5 | פרק | `scrpp.unit:נכנס.A.LE` | `results/s6/characterize/screen/preps.csv` | unit=unit:נכנס, frame=A, p_family=LE | sum(n) | exploratory |
| 130 | 4 | פרק | `scrpp.unit:נכנס.A.B` | `results/s6/characterize/screen/preps.csv` | unit=unit:נכנס, frame=A, p_family=B | sum(n) | exploratory |
| 131 | 1 | פרק | `scrpp.unit:נכנס.A.OTHER` | `results/s6/characterize/screen/preps.csv` | unit=unit:נכנס, frame=A, p_family=OTHER | sum(n) | exploratory |
| 132 | 1 | פרק | `scrpp.unit:נכנס.A.none` | `results/s6/characterize/screen/preps.csv` | unit=unit:נכנס, frame=A, p_family=none | sum(n) | exploratory |
| 133 | 1 | פרק | `scrpp.unit:נכנס.B.OTHER` | `results/s6/characterize/screen/preps.csv` | unit=unit:נכנס, frame=B, p_family=OTHER | sum(n) | exploratory |
| 134 | לא נקבעו | פרק | `scr.unit:נכנס.semantic_field` | `results/s6/characterize/screen/status.csv` | unit=unit:נכנס | semantic_field | exploratory |
| 135 | תוצר ניתוח או תפקידים | פרק | `scr.unit:נכנס.status` | `results/s6/characterize/screen/status.csv` | unit=unit:נכנס | status | exploratory |
| 136 | 75,602 | פרק | `rev.unit:זכה.n_tokens` | `results/s6/both/confirmation.csv` | unit=unit:זכה | n_tokens | exploratory |
| 137 | 1 | פרק | `scr.unit:זכה.a_all` | `results/s6/characterize/screen/status.csv` | unit=unit:זכה | a_all | exploratory |
| 138 | 2 | פרק | `scr.unit:זכה.b_all` | `results/s6/characterize/screen/status.csv` | unit=unit:זכה | b_all | exploratory |
| 139 | 0 | פרק | `scr.unit:זכה.n_nonbase` | `results/s6/characterize/screen/status.csv` | unit=unit:זכה | n_nonbase | exploratory |
| 140 | 0 | פרק | `scr.unit:זכה.n_not_genuine` | `results/s6/characterize/screen/status.csv` | unit=unit:זכה | n_not_genuine | exploratory |
| 141 | 1 | פרק | `scrpp.unit:זכה.A.AL` | `results/s6/characterize/screen/preps.csv` | unit=unit:זכה, frame=A, p_family=AL | sum(n) | exploratory |
| 142 | 2 | פרק | `scrpp.unit:זכה.B.B` | `results/s6/characterize/screen/preps.csv` | unit=unit:זכה, frame=B, p_family=B | sum(n) | exploratory |
| 143 | לא נקבעו | פרק | `scr.unit:זכה.semantic_field` | `results/s6/characterize/screen/status.csv` | unit=unit:זכה | semantic_field | exploratory |
| 144 | חילוף לא מרחבי | פרק | `scr.unit:זכה.status` | `results/s6/characterize/screen/status.csv` | unit=unit:זכה | status | exploratory |
| 145 | 94.9% | פרק | `chg.unit:זכה.news.share_of_unit` | `results/s6/characterize/genre.csv` | unit=unit:זכה, genre=news | share_of_unit | descriptive |
| 146 | 82.8% | פרק | `chg.unit:זכה.news.genre_share_all_verbs` | `results/s6/characterize/genre.csv` | unit=unit:זכה, genre=news | genre_share_all_verbs | descriptive |
| 147 | 19.7% | פרק | `chg.unit:בא.kneset.share_of_unit` | `results/s6/characterize/genre.csv` | unit=unit:בא, genre=kneset | share_of_unit | descriptive |
| 148 | 8.9% | פרק | `chg.unit:בא.kneset.genre_share_all_verbs` | `results/s6/characterize/genre.csv` | unit=unit:בא, genre=kneset | genre_share_all_verbs | descriptive |
| 149 | 200 | פרק + משלים | `char.template_check.lemmas` | `results/s6/characterize/summary.json` | template_check.lemmas | value | exploratory |
| 150 | 124/133 | פרק | `char.template_check.frac` | `results/s6/characterize/summary.json` | template_check | agree/comparable | descriptive |
| 151 | 0.97 | פרק | `char.template_job.qc.kappa_template.kappa` | `results/s6/characterize/summary.json` | template_job.qc.kappa_template.kappa | value | exploratory |
| 152 | 0.230 | פרק | `test.macro_f1` | `results/s6/evidence/evidence_sources/modern-test.score.json` | sets.clean.variants.R0 | macro_f1 | primary |
| 153 | 242 | פרק | `test.n` | `results/s6/evidence/evidence_sources/modern-test.score.json` | sets.clean.variants.R0 | n | primary |
| 154 | 6/12 | פרק | `test.A.precision` | `results/s6/evidence/evidence_sources/modern-test.score.json` | sets.clean.variants.R0.A | tp/(tp+fp) | primary |
| 155 | 6/16 | פרק | `test.B.precision` | `results/s6/evidence/evidence_sources/modern-test.score.json` | sets.clean.variants.R0.B | tp/(tp+fp) | primary |
| 156 | 6/67 | פרק | `test.A.recall` | `results/s6/evidence/evidence_sources/modern-test.score.json` | sets.clean.variants.R0.A | tp/(tp+fn) | primary |
| 157 | 6/23 | פרק | `test.B.recall` | `results/s6/evidence/evidence_sources/modern-test.score.json` | sets.clean.variants.R0.B | tp/(tp+fn) | primary |
| 158 | B | פרק | `neverb.מוש.C.modern_class_k1` | `results/s6/eval/mh_never_b.csv` | entry=מוש.C | modern_class_k1 | primary |
| 159 | 133 | משלים | `char.template_check.comparable` | `results/s6/characterize/summary.json` | template_check.comparable | value | exploratory |
| 160 | 124 | משלים | `char.template_check.agree` | `results/s6/characterize/summary.json` | template_check.agree | value | exploratory |
| 161 | 93.2% | משלים | `char.template_check.agree_share` | `results/s6/characterize/summary.json` | template_check.agree_share | value | exploratory |
| 162 | 111/120 | משלים | `char.template_check.single.frac` | `results/s6/characterize/summary.json` | template_check.single_value_proxy | agree/comparable | descriptive |
| 163 | 56 | משלים | `char.template_check.proxy_unknown` | `results/s6/characterize/summary.json` | template_check.proxy_unknown | value | exploratory |
| 164 | 17 | משלים | `char.template_check.silver_unclear` | `results/s6/characterize/summary.json` | template_check.silver_unclear | value | exploratory |
| 165 | 11 | משלים | `char.template_check.silver_not_a_verb` | `results/s6/characterize/summary.json` | template_check.silver_not_a_verb | value | exploratory |
| 166 | 0.902 | משלים | `both.job.kappa_first_run.frame.kappa` | `results/s6/both/summary.json` | job.kappa_first_run.frame.kappa | value | exploratory |
| 167 | 989 | משלים | `both.job.kappa_first_run.frame.n` | `results/s6/both/summary.json` | job.kappa_first_run.frame.n | value | exploratory |
| 168 | 0.856 | משלים | `both.job.kappa_first_run.locative.kappa` | `results/s6/both/summary.json` | job.kappa_first_run.locative.kappa | value | exploratory |
| 169 | 0.945 | משלים | `both.job.kappa_first_run.is_target_verb.kappa` | `results/s6/both/summary.json` | job.kappa_first_run.is_target_verb.kappa | value | exploratory |
| 170 | 0.975 | משלים | `char.template_job.qc.kappa_template.kappa` | `results/s6/characterize/summary.json` | template_job.qc.kappa_template.kappa | value | exploratory |
| 171 | 200 | משלים | `char.template_job.qc.kappa_template.n` | `results/s6/characterize/summary.json` | template_job.qc.kappa_template.n | value | exploratory |
| 172 | 63,163 | משלים | `cls.unit.full.all.k2.all.min1.TOTAL.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=2, key_kind=all, min_tokens=1 | sum(n_verbs) | sensitivity |
| 173 | 2,353 | משלים | `cls.unit.full.all.k2.all.min1.A.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=2, key_kind=all, min_tokens=1, class=A | n_verbs | sensitivity |
| 174 | 3,843 | משלים | `cls.unit.full.all.k2.all.min1.A/B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=2, key_kind=all, min_tokens=1, class=A/B | n_verbs | sensitivity |
| 175 | 1,493 | משלים | `cls.unit.full.all.k2.all.min1.B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=2, key_kind=all, min_tokens=1, class=B | n_verbs | sensitivity |
| 176 | 326 | משלים | `cls.unit.full.all.k2.all.min1.AMBIGUOUS.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=2, key_kind=all, min_tokens=1, class=AMBIGUOUS | n_verbs | sensitivity |
| 177 | 4,206 | משלים | `cls.unit.full.all.k2.all.min1.NON_LOCATIVE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=2, key_kind=all, min_tokens=1, class=NON_LOCATIVE | n_verbs | sensitivity |
| 178 | 50,942 | משלים | `cls.unit.full.all.k2.all.min1.INSUFFICIENT_EVIDENCE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=2, key_kind=all, min_tokens=1, class=INSUFFICIENT_EVIDENCE | n_verbs | sensitivity |
| 179 | 91.8% | משלים | `cls.unit.full.all.k2.all.min1.A/B.share_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=2, key_kind=all, min_tokens=1, class=A/B | share_tokens | sensitivity |
| 180 | 63,163 | משלים | `cls.unit.full.all.k3.all.min1.TOTAL.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=3, key_kind=all, min_tokens=1 | sum(n_verbs) | sensitivity |
| 181 | 1,292 | משלים | `cls.unit.full.all.k3.all.min1.A.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=3, key_kind=all, min_tokens=1, class=A | n_verbs | sensitivity |
| 182 | 740 | משלים | `cls.unit.full.all.k3.all.min1.B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=3, key_kind=all, min_tokens=1, class=B | n_verbs | sensitivity |
| 183 | 326 | משלים | `cls.unit.full.all.k3.all.min1.AMBIGUOUS.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=3, key_kind=all, min_tokens=1, class=AMBIGUOUS | n_verbs | sensitivity |
| 184 | 4,206 | משלים | `cls.unit.full.all.k3.all.min1.NON_LOCATIVE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=3, key_kind=all, min_tokens=1, class=NON_LOCATIVE | n_verbs | sensitivity |
| 185 | 53,566 | משלים | `cls.unit.full.all.k3.all.min1.INSUFFICIENT_EVIDENCE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=3, key_kind=all, min_tokens=1, class=INSUFFICIENT_EVIDENCE | n_verbs | sensitivity |
| 186 | 1,065 | משלים | `cls.unit.full.all.k1.all.min20.A.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=20, class=A | n_verbs | sensitivity |
| 187 | 4,569 | משלים | `cls.unit.full.all.k1.all.min20.A/B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=20, class=A/B | n_verbs | sensitivity |
| 188 | 702 | משלים | `cls.unit.full.all.k1.all.min20.B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=20, class=B | n_verbs | sensitivity |
| 189 | 30 | משלים | `cls.unit.full.all.k1.all.min20.AMBIGUOUS.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=20, class=AMBIGUOUS | n_verbs | sensitivity |
| 190 | 1,112 | משלים | `cls.unit.full.all.k1.all.min20.NON_LOCATIVE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=20, class=NON_LOCATIVE | n_verbs | sensitivity |
| 191 | 2,543 | משלים | `cls.unit.full.all.k1.all.min20.INSUFFICIENT_EVIDENCE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=20, class=INSUFFICIENT_EVIDENCE | n_verbs | sensitivity |
| 192 | 94.7% | משלים | `cls.unit.full.all.k1.all.min20.A/B.share_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=all, min_tokens=20, class=A/B | share_tokens | sensitivity |
| 193 | 63,163 | משלים | `cls.unit.curated.all.k1.all.min1.TOTAL.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=curated, scope=all, k=1, key_kind=all, min_tokens=1 | sum(n_verbs) | sensitivity |
| 194 | 5,702 | משלים | `cls.unit.curated.all.k1.all.min1.A.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=curated, scope=all, k=1, key_kind=all, min_tokens=1, class=A | n_verbs | sensitivity |
| 195 | 5,967 | משלים | `cls.unit.curated.all.k1.all.min1.A/B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=curated, scope=all, k=1, key_kind=all, min_tokens=1, class=A/B | n_verbs | sensitivity |
| 196 | 3,995 | משלים | `cls.unit.curated.all.k1.all.min1.B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=curated, scope=all, k=1, key_kind=all, min_tokens=1, class=B | n_verbs | sensitivity |
| 197 | 326 | משלים | `cls.unit.curated.all.k1.all.min1.AMBIGUOUS.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=curated, scope=all, k=1, key_kind=all, min_tokens=1, class=AMBIGUOUS | n_verbs | sensitivity |
| 198 | 4,205 | משלים | `cls.unit.curated.all.k1.all.min1.NON_LOCATIVE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=curated, scope=all, k=1, key_kind=all, min_tokens=1, class=NON_LOCATIVE | n_verbs | sensitivity |
| 199 | 42,968 | משלים | `cls.unit.curated.all.k1.all.min1.INSUFFICIENT_EVIDENCE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=curated, scope=all, k=1, key_kind=all, min_tokens=1, class=INSUFFICIENT_EVIDENCE | n_verbs | sensitivity |
| 200 | 93.8% | משלים | `cls.unit.curated.all.k1.all.min1.A/B.share_tokens` | `results/s6/tables/classes.csv` | level=unit, view=curated, scope=all, k=1, key_kind=all, min_tokens=1, class=A/B | share_tokens | sensitivity |
| 201 | 63,163 | משלים | `cls.unit.full.no_function_use.k1.all.min1.TOTAL.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=no_function_use, k=1, key_kind=all, min_tokens=1 | sum(n_verbs) | sensitivity |
| 202 | 5,702 | משלים | `cls.unit.full.no_function_use.k1.all.min1.A.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=no_function_use, k=1, key_kind=all, min_tokens=1, class=A | n_verbs | sensitivity |
| 203 | 5,967 | משלים | `cls.unit.full.no_function_use.k1.all.min1.A/B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=no_function_use, k=1, key_kind=all, min_tokens=1, class=A/B | n_verbs | sensitivity |
| 204 | 3,995 | משלים | `cls.unit.full.no_function_use.k1.all.min1.B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=no_function_use, k=1, key_kind=all, min_tokens=1, class=B | n_verbs | sensitivity |
| 205 | 326 | משלים | `cls.unit.full.no_function_use.k1.all.min1.AMBIGUOUS.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=no_function_use, k=1, key_kind=all, min_tokens=1, class=AMBIGUOUS | n_verbs | sensitivity |
| 206 | 4,204 | משלים | `cls.unit.full.no_function_use.k1.all.min1.NON_LOCATIVE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=no_function_use, k=1, key_kind=all, min_tokens=1, class=NON_LOCATIVE | n_verbs | sensitivity |
| 207 | 42,969 | משלים | `cls.unit.full.no_function_use.k1.all.min1.INSUFFICIENT_EVIDENCE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=no_function_use, k=1, key_kind=all, min_tokens=1, class=INSUFFICIENT_EVIDENCE | n_verbs | sensitivity |
| 208 | 93.5% | משלים | `cls.unit.full.no_function_use.k1.all.min1.A/B.share_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=no_function_use, k=1, key_kind=all, min_tokens=1, class=A/B | share_tokens | sensitivity |
| 209 | 65,041 | משלים | `cls.lemma.full.all.k1.all.min1.TOTAL.n_verbs` | `results/s6/tables/classes.csv` | level=lemma, view=full, scope=all, k=1, key_kind=all, min_tokens=1 | sum(n_verbs) | sensitivity |
| 210 | 5,880 | משלים | `cls.lemma.full.all.k1.all.min1.A.n_verbs` | `results/s6/tables/classes.csv` | level=lemma, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=A | n_verbs | sensitivity |
| 211 | 7,236 | משלים | `cls.lemma.full.all.k1.all.min1.A/B.n_verbs` | `results/s6/tables/classes.csv` | level=lemma, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=A/B | n_verbs | sensitivity |
| 212 | 4,089 | משלים | `cls.lemma.full.all.k1.all.min1.B.n_verbs` | `results/s6/tables/classes.csv` | level=lemma, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=B | n_verbs | sensitivity |
| 213 | 329 | משלים | `cls.lemma.full.all.k1.all.min1.AMBIGUOUS.n_verbs` | `results/s6/tables/classes.csv` | level=lemma, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=AMBIGUOUS | n_verbs | sensitivity |
| 214 | 4,387 | משלים | `cls.lemma.full.all.k1.all.min1.NON_LOCATIVE.n_verbs` | `results/s6/tables/classes.csv` | level=lemma, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=NON_LOCATIVE | n_verbs | sensitivity |
| 215 | 43,120 | משלים | `cls.lemma.full.all.k1.all.min1.INSUFFICIENT_EVIDENCE.n_verbs` | `results/s6/tables/classes.csv` | level=lemma, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=INSUFFICIENT_EVIDENCE | n_verbs | sensitivity |
| 216 | 92.5% | משלים | `cls.lemma.full.all.k1.all.min1.A/B.share_tokens` | `results/s6/tables/classes.csv` | level=lemma, view=full, scope=all, k=1, key_kind=all, min_tokens=1, class=A/B | share_tokens | sensitivity |
| 217 | 294 | משלים | `cls.unit.full.all.k1.lexicon.min1.A.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=lexicon, min_tokens=1, class=A | n_verbs | descriptive |
| 218 | 330 | משלים | `cls.unit.full.all.k1.lexicon.min1.A/B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=lexicon, min_tokens=1, class=A/B | n_verbs | descriptive |
| 219 | 87 | משלים | `cls.unit.full.all.k1.lexicon.min1.B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=lexicon, min_tokens=1, class=B | n_verbs | descriptive |
| 220 | 13 | משלים | `cls.unit.full.all.k1.lexicon.min1.AMBIGUOUS.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=lexicon, min_tokens=1, class=AMBIGUOUS | n_verbs | descriptive |
| 221 | 29 | משלים | `cls.unit.full.all.k1.lexicon.min1.NON_LOCATIVE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=lexicon, min_tokens=1, class=NON_LOCATIVE | n_verbs | descriptive |
| 222 | 567 | משלים | `cls.unit.full.all.k1.lexicon.min1.INSUFFICIENT_EVIDENCE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=lexicon, min_tokens=1, class=INSUFFICIENT_EVIDENCE | n_verbs | descriptive |
| 223 | 2,073,863 | משלים | `cls.unit.full.all.k1.lexicon.min1.TOTAL.n_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=lexicon, min_tokens=1 | sum(n_tokens) | descriptive |
| 224 | 1,422 | משלים | `cls.unit.full.all.k1.unit.min1.A.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unit, min_tokens=1, class=A | n_verbs | descriptive |
| 225 | 2,869 | משלים | `cls.unit.full.all.k1.unit.min1.A/B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unit, min_tokens=1, class=A/B | n_verbs | descriptive |
| 226 | 1,104 | משלים | `cls.unit.full.all.k1.unit.min1.B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unit, min_tokens=1, class=B | n_verbs | descriptive |
| 227 | 83 | משלים | `cls.unit.full.all.k1.unit.min1.AMBIGUOUS.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unit, min_tokens=1, class=AMBIGUOUS | n_verbs | descriptive |
| 228 | 1,046 | משלים | `cls.unit.full.all.k1.unit.min1.NON_LOCATIVE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unit, min_tokens=1, class=NON_LOCATIVE | n_verbs | descriptive |
| 229 | 9,332 | משלים | `cls.unit.full.all.k1.unit.min1.INSUFFICIENT_EVIDENCE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unit, min_tokens=1, class=INSUFFICIENT_EVIDENCE | n_verbs | descriptive |
| 230 | 16,559,627 | משלים | `cls.unit.full.all.k1.unit.min1.TOTAL.n_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unit, min_tokens=1 | sum(n_tokens) | descriptive |
| 231 | 3,986 | משלים | `cls.unit.full.all.k1.unlemmatized.min1.A.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unlemmatized, min_tokens=1, class=A | n_verbs | descriptive |
| 232 | 2,768 | משלים | `cls.unit.full.all.k1.unlemmatized.min1.A/B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unlemmatized, min_tokens=1, class=A/B | n_verbs | descriptive |
| 233 | 2,804 | משלים | `cls.unit.full.all.k1.unlemmatized.min1.B.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unlemmatized, min_tokens=1, class=B | n_verbs | descriptive |
| 234 | 230 | משלים | `cls.unit.full.all.k1.unlemmatized.min1.AMBIGUOUS.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unlemmatized, min_tokens=1, class=AMBIGUOUS | n_verbs | descriptive |
| 235 | 3,131 | משלים | `cls.unit.full.all.k1.unlemmatized.min1.NON_LOCATIVE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unlemmatized, min_tokens=1, class=NON_LOCATIVE | n_verbs | descriptive |
| 236 | 33,068 | משלים | `cls.unit.full.all.k1.unlemmatized.min1.INSUFFICIENT_EVIDENCE.n_verbs` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unlemmatized, min_tokens=1, class=INSUFFICIENT_EVIDENCE | n_verbs | descriptive |
| 237 | 978,965 | משלים | `cls.unit.full.all.k1.unlemmatized.min1.TOTAL.n_tokens` | `results/s6/tables/classes.csv` | level=unit, view=full, scope=all, k=1, key_kind=unlemmatized, min_tokens=1 | sum(n_tokens) | descriptive |
| 238 | 66,353 | משלים | `unl.full.outcome.A.n` | `results/s6/tables/unlemmatized.csv` | view=full, measure=outcome, value=A | n | descriptive |
| 239 | 6.8% | משלים | `unl.full.outcome.A.share` | `results/s6/tables/unlemmatized.csv` | view=full, measure=outcome, value=A | share | descriptive |
| 240 | 37,840 | משלים | `unl.full.outcome.B.n` | `results/s6/tables/unlemmatized.csv` | view=full, measure=outcome, value=B | n | descriptive |
| 241 | 3.9% | משלים | `unl.full.outcome.B.share` | `results/s6/tables/unlemmatized.csv` | view=full, measure=outcome, value=B | share | descriptive |
| 242 | 5,240 | משלים | `unl.full.outcome.AMBIGUOUS.n` | `results/s6/tables/unlemmatized.csv` | view=full, measure=outcome, value=AMBIGUOUS | n | descriptive |
| 243 | 0.5% | משלים | `unl.full.outcome.AMBIGUOUS.share` | `results/s6/tables/unlemmatized.csv` | view=full, measure=outcome, value=AMBIGUOUS | share | descriptive |
| 244 | 121,876 | משלים | `unl.full.outcome.NON_LOCATIVE.n` | `results/s6/tables/unlemmatized.csv` | view=full, measure=outcome, value=NON_LOCATIVE | n | descriptive |
| 245 | 12.4% | משלים | `unl.full.outcome.NON_LOCATIVE.share` | `results/s6/tables/unlemmatized.csv` | view=full, measure=outcome, value=NON_LOCATIVE | share | descriptive |
| 246 | 747,656 | משלים | `unl.full.outcome.UNDETERMINED.n` | `results/s6/tables/unlemmatized.csv` | view=full, measure=outcome, value=UNDETERMINED | n | descriptive |
| 247 | 19,612,455 | משלים | `out.full.ALL.TOTAL.n_instances` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=ALL | sum(n_instances) | descriptive |
| 248 | 6.7% | משלים | `out.full.ALL.A.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=ALL, outcome=A | share | descriptive |
| 249 | 3.4% | משלים | `out.full.ALL.B.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=ALL, outcome=B | share | descriptive |
| 250 | 12.6% | משלים | `out.full.ALL.NON_LOCATIVE.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=ALL, outcome=NON_LOCATIVE | share | descriptive |
| 251 | 93.8% | משלים | `gcls.full.ALL.A/B.share` | `results/s6/tables/class_tokens_by_genre.csv` | view=full, genre=ALL, class_primary=A/B | share | descriptive |
| 252 | 16,245,840 | משלים | `out.full.news.TOTAL.n_instances` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=news | sum(n_instances) | descriptive |
| 253 | 7.0% | משלים | `out.full.news.A.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=news, outcome=A | share | descriptive |
| 254 | 3.6% | משלים | `out.full.news.B.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=news, outcome=B | share | descriptive |
| 255 | 12.7% | משלים | `out.full.news.NON_LOCATIVE.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=news, outcome=NON_LOCATIVE | share | descriptive |
| 256 | 93.7% | משלים | `gcls.full.news.A/B.share` | `results/s6/tables/class_tokens_by_genre.csv` | view=full, genre=news, class_primary=A/B | share | descriptive |
| 257 | 1,754,252 | משלים | `out.full.kneset.TOTAL.n_instances` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=kneset | sum(n_instances) | descriptive |
| 258 | 5.8% | משלים | `out.full.kneset.A.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=kneset, outcome=A | share | descriptive |
| 259 | 2.8% | משלים | `out.full.kneset.B.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=kneset, outcome=B | share | descriptive |
| 260 | 12.7% | משלים | `out.full.kneset.NON_LOCATIVE.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=kneset, outcome=NON_LOCATIVE | share | descriptive |
| 261 | 78.3% | משלים | `out.full.kneset.UNDETERMINED.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=kneset, outcome=UNDETERMINED | share | descriptive |
| 262 | 1,015,807 | משלים | `out.full.blogs.TOTAL.n_instances` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=blogs | sum(n_instances) | descriptive |
| 263 | 4.0% | משלים | `out.full.blogs.A.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=blogs, outcome=A | share | descriptive |
| 264 | 2.6% | משלים | `out.full.blogs.B.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=blogs, outcome=B | share | descriptive |
| 265 | 12.8% | משלים | `out.full.blogs.NON_LOCATIVE.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=blogs, outcome=NON_LOCATIVE | share | descriptive |
| 266 | 80.3% | משלים | `out.full.blogs.UNDETERMINED.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=blogs, outcome=UNDETERMINED | share | descriptive |
| 267 | 93.1% | משלים | `gcls.full.blogs.A/B.share` | `results/s6/tables/class_tokens_by_genre.csv` | view=full, genre=blogs, class_primary=A/B | share | descriptive |
| 268 | 297,421 | משלים | `out.full.medical.TOTAL.n_instances` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=medical | sum(n_instances) | descriptive |
| 269 | 4.3% | משלים | `out.full.medical.A.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=medical, outcome=A | share | descriptive |
| 270 | 1.7% | משלים | `out.full.medical.B.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=medical, outcome=B | share | descriptive |
| 271 | 8.2% | משלים | `out.full.medical.NON_LOCATIVE.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=medical, outcome=NON_LOCATIVE | share | descriptive |
| 272 | 94.7% | משלים | `gcls.full.medical.A/B.share` | `results/s6/tables/class_tokens_by_genre.csv` | view=full, genre=medical, class_primary=A/B | share | descriptive |
| 273 | 184,699 | משלים | `out.full.literary.TOTAL.n_instances` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=literary | sum(n_instances) | descriptive |
| 274 | 5.8% | משלים | `out.full.literary.A.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=literary, outcome=A | share | descriptive |
| 275 | 3.4% | משלים | `out.full.literary.B.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=literary, outcome=B | share | descriptive |
| 276 | 11.5% | משלים | `out.full.literary.NON_LOCATIVE.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=literary, outcome=NON_LOCATIVE | share | descriptive |
| 277 | 78.8% | משלים | `out.full.literary.UNDETERMINED.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=literary, outcome=UNDETERMINED | share | descriptive |
| 278 | 91.9% | משלים | `gcls.full.literary.A/B.share` | `results/s6/tables/class_tokens_by_genre.csv` | view=full, genre=literary, class_primary=A/B | share | descriptive |
| 279 | 114,436 | משלים | `out.full.tapuz.TOTAL.n_instances` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=tapuz | sum(n_instances) | descriptive |
| 280 | 5.2% | משלים | `out.full.tapuz.A.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=tapuz, outcome=A | share | descriptive |
| 281 | 3.8% | משלים | `out.full.tapuz.B.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=tapuz, outcome=B | share | descriptive |
| 282 | 9.4% | משלים | `out.full.tapuz.NON_LOCATIVE.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=tapuz, outcome=NON_LOCATIVE | share | descriptive |
| 283 | 81.1% | משלים | `out.full.tapuz.UNDETERMINED.share` | `results/s6/tables/outcomes_by_genre.csv` | view=full, genre=tapuz, outcome=UNDETERMINED | share | descriptive |
| 284 | 90.0% | משלים | `gcls.full.tapuz.A/B.share` | `results/s6/tables/class_tokens_by_genre.csv` | view=full, genre=tapuz, class_primary=A/B | share | descriptive |
| 285 | 538 | משלים | `eval.paper.k1_comparable.decided` | `results/s6/eval/summary.json` | paper.k1_comparable.decided | value | primary |
| 286 | 226 | משלים | `eval.paper.k1_comparable.agree` | `results/s6/eval/summary.json` | paper.k1_comparable.agree | value | primary |
| 287 | 0.251 | משלים | `eval.paper.k1_comparable.macro_f1` | `results/s6/eval/summary.json` | paper.k1_comparable.macro_f1 | value | primary |
| 288 | 962 | משלים | `eval.paper.k2_comparable.keys` | `results/s6/eval/summary.json` | paper.k2_comparable.keys | value | primary |
| 289 | 361 | משלים | `eval.paper.k2_comparable.decided` | `results/s6/eval/summary.json` | paper.k2_comparable.decided | value | primary |
| 290 | 137 | משלים | `eval.paper.k2_comparable.agree` | `results/s6/eval/summary.json` | paper.k2_comparable.agree | value | primary |
| 291 | 962 | משלים | `eval.paper.k3_comparable.keys` | `results/s6/eval/summary.json` | paper.k3_comparable.keys | value | primary |
| 292 | 279 | משלים | `eval.paper.k3_comparable.decided` | `results/s6/eval/summary.json` | paper.k3_comparable.decided | value | primary |
| 293 | 100 | משלים | `eval.paper.k3_comparable.agree` | `results/s6/eval/summary.json` | paper.k3_comparable.agree | value | primary |
| 294 | 139 | משלים | `eval.paper.k1_exact.decided` | `results/s6/eval/summary.json` | paper.k1_exact.decided | value | primary |
| 295 | 41 | משלים | `eval.paper.k1_exact.agree` | `results/s6/eval/summary.json` | paper.k1_exact.agree | value | primary |
| 296 | 0.216 | משלים | `eval.paper.k1_exact.macro_f1` | `results/s6/eval/summary.json` | paper.k1_exact.macro_f1 | value | primary |
| 297 | 147 | משלים | `eval.paper.k2_exact.keys` | `results/s6/eval/summary.json` | paper.k2_exact.keys | value | primary |
| 298 | 132 | משלים | `eval.paper.k2_exact.decided` | `results/s6/eval/summary.json` | paper.k2_exact.decided | value | primary |
| 299 | 39 | משלים | `eval.paper.k2_exact.agree` | `results/s6/eval/summary.json` | paper.k2_exact.agree | value | primary |
| 300 | 0.190 | משלים | `eval.paper.k2_exact.macro_f1` | `results/s6/eval/summary.json` | paper.k2_exact.macro_f1 | value | primary |
| 301 | 147 | משלים | `eval.paper.k3_exact.keys` | `results/s6/eval/summary.json` | paper.k3_exact.keys | value | primary |
| 302 | 123 | משלים | `eval.paper.k3_exact.decided` | `results/s6/eval/summary.json` | paper.k3_exact.decided | value | primary |
| 303 | 36 | משלים | `eval.paper.k3_exact.agree` | `results/s6/eval/summary.json` | paper.k3_exact.agree | value | primary |
| 304 | 0.181 | משלים | `eval.paper.k3_exact.macro_f1` | `results/s6/eval/summary.json` | paper.k3_exact.macro_f1 | value | primary |
| 305 | 157 | משלים | `pconf.k1.comparable.A.A.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=A, modern_class=A | n_keys | primary |
| 306 | 25 | משלים | `pconf.k1.comparable.A/B.A.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=A/B, modern_class=A | n_keys | primary |
| 307 | 33 | משלים | `pconf.k1.comparable.B.A.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=B, modern_class=A | n_keys | primary |
| 308 | 56 | משלים | `pconf.k1.comparable.A/B.A/B.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=A/B, modern_class=A/B | n_keys | primary |
| 309 | 34 | משלים | `pconf.k1.comparable.A.B.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=A, modern_class=B | n_keys | primary |
| 310 | 6 | משלים | `pconf.k1.comparable.A/B.B.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=A/B, modern_class=B | n_keys | primary |
| 311 | 9 | משלים | `pconf.k1.comparable.A.AMBIGUOUS.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=A, modern_class=AMBIGUOUS | n_keys | primary |
| 312 | 2 | משלים | `pconf.k1.comparable.A/B.AMBIGUOUS.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=A/B, modern_class=AMBIGUOUS | n_keys | primary |
| 313 | 0 | משלים | `pconf.k1.comparable.B.AMBIGUOUS.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=B, modern_class=AMBIGUOUS | n_keys | primary |
| 314 | 13 | משלים | `pconf.k1.comparable.A.NON_LOCATIVE.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=A, modern_class=NON_LOCATIVE | n_keys | primary |
| 315 | 3 | משלים | `pconf.k1.comparable.A/B.NON_LOCATIVE.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=A/B, modern_class=NON_LOCATIVE | n_keys | primary |
| 316 | 9 | משלים | `pconf.k1.comparable.B.NON_LOCATIVE.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=B, modern_class=NON_LOCATIVE | n_keys | primary |
| 317 | 46 | משלים | `pconf.k1.comparable.A/B.INSUFFICIENT_EVIDENCE.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=A/B, modern_class=INSUFFICIENT_EVIDENCE | n_keys | primary |
| 318 | 59 | משלים | `pconf.k1.comparable.B.INSUFFICIENT_EVIDENCE.n_keys` | `results/s6/eval/paper_confusion.csv` | k=1, key_set=comparable, paper_class=B, modern_class=INSUFFICIENT_EVIDENCE | n_keys | primary |
| 319 | 1,603 | משלים | `pool.a_and_b.n_units` | `results/s6/both/candidate_pools.csv` | sources=a_and_b | n_units | descriptive |
| 320 | 0 | משלים | `pool.a_and_b.n_reviewed` | `results/s6/both/candidate_pools.csv` | sources=a_and_b | n_reviewed | descriptive |
| 321 | 658 | משלים | `pool.a_and_b+signatures.n_units` | `results/s6/both/candidate_pools.csv` | sources=a_and_b¦signatures | n_units | descriptive |
| 322 | 0 | משלים | `pool.a_and_b+signatures.n_reviewed` | `results/s6/both/candidate_pools.csv` | sources=a_and_b¦signatures | n_reviewed | descriptive |
| 323 | 99 | משלים | `pool.a_and_b+signatures+swap.n_reviewed` | `results/s6/both/candidate_pools.csv` | sources=a_and_b¦signatures¦swap | n_reviewed | descriptive |
| 324 | 880 | משלים | `pool.a_and_b+swap.n_units` | `results/s6/both/candidate_pools.csv` | sources=a_and_b¦swap | n_units | descriptive |
| 325 | 1 | משלים | `pool.a_and_b+swap.n_reviewed` | `results/s6/both/candidate_pools.csv` | sources=a_and_b¦swap | n_reviewed | descriptive |
| 326 | 716 | משלים | `pool.signatures.n_units` | `results/s6/both/candidate_pools.csv` | sources=signatures | n_units | descriptive |
| 327 | 0 | משלים | `pool.signatures.n_reviewed` | `results/s6/both/candidate_pools.csv` | sources=signatures | n_reviewed | descriptive |
| 328 | 230 | משלים | `pool.signatures+swap.n_units` | `results/s6/both/candidate_pools.csv` | sources=signatures¦swap | n_units | descriptive |
| 329 | 0 | משלים | `pool.signatures+swap.n_reviewed` | `results/s6/both/candidate_pools.csv` | sources=signatures¦swap | n_reviewed | descriptive |
| 330 | 990 | משלים | `pool.swap.n_units` | `results/s6/both/candidate_pools.csv` | sources=swap | n_units | descriptive |
| 331 | 0 | משלים | `pool.swap.n_reviewed` | `results/s6/both/candidate_pools.csv` | sources=swap | n_reviewed | descriptive |
| 332 | 88 | משלים | `ragr.A.A.n_items` | `results/s6/both/review_agreement.csv` | r0_outcome=A, silver_decision=A | n_items | descriptive |
| 333 | 0 | משלים | `ragr.A.B.n_items` | `results/s6/both/review_agreement.csv` | r0_outcome=A, silver_decision=B | n_items | descriptive |
| 334 | 7 | משלים | `ragr.B.B.n_items` | `results/s6/both/review_agreement.csv` | r0_outcome=B, silver_decision=B | n_items | descriptive |
| 335 | 0 | משלים | `ragr.A.AMBIGUOUS.n_items` | `results/s6/both/review_agreement.csv` | r0_outcome=A, silver_decision=AMBIGUOUS | n_items | descriptive |
| 336 | 2 | משלים | `ragr.B.AMBIGUOUS.n_items` | `results/s6/both/review_agreement.csv` | r0_outcome=B, silver_decision=AMBIGUOUS | n_items | descriptive |
| 337 | 338 | משלים | `ragr.A.NON_LOCATIVE.n_items` | `results/s6/both/review_agreement.csv` | r0_outcome=A, silver_decision=NON_LOCATIVE | n_items | descriptive |
| 338 | 61 | משלים | `ragr.A.NOT_TARGET.n_items` | `results/s6/both/review_agreement.csv` | r0_outcome=A, silver_decision=NOT_TARGET | n_items | descriptive |
| 339 | 62 | משלים | `ragr.B.NOT_TARGET.n_items` | `results/s6/both/review_agreement.csv` | r0_outcome=B, silver_decision=NOT_TARGET | n_items | descriptive |
| 340 | 13 | משלים | `ragr.A.ABSTAINED.n_items` | `results/s6/both/review_agreement.csv` | r0_outcome=A, silver_decision=ABSTAINED | n_items | descriptive |
| 341 | 15 | משלים | `ragr.B.ABSTAINED.n_items` | `results/s6/both/review_agreement.csv` | r0_outcome=B, silver_decision=ABSTAINED | n_items | descriptive |
<!-- APPENDIX-A END -->

## נ4 שחזור

כל הטבלאות והאיורים של הפרק נוצרים בסקריפטים שבתיקייה `scripts/` מתוך פלטי המערכת בגרסה המוקפאת, ללא שינוי בקוד המערכת. כל הרצה חוזרת נותנת קבצים זהים, וכל תיקייה כוללת `manifest.json` עם טביעת sha256 של כל קלט ופלט. כל סקריפט מורץ בפקודה `uv run python <script>`, לפי הסדר הזה (`section6_characterize.py` מרוקן את התיקייה שלו, ולכן `section6_screen.py` רץ אחריו):

<div dir="ltr">

```
scripts/section6_tables.py        # results/s6/tables/
scripts/section6_eval.py          # results/s6/eval/
scripts/section6_both.py          # results/s6/both/
scripts/section6_characterize.py  # results/s6/characterize/
scripts/section6_screen.py        # results/s6/characterize/screen/
scripts/section6_figures.py       # results/s6/figures/
scripts/section6_evidence.py      # results/s6/evidence/
scripts/section6_qc.py            # QC; rewrites the traceability table
```

</div>

הסקריפטים קוראים את נתוני החילוץ של כל הפעלים בעברית המודרנית ואת עבודות תיוג הכסף. נתונים אלה אינם במאגר הקוד: החילוץ משוחזר מחבילת הניתוח של הפרויקט, ועבודות התיוג שמורות בגיבוי פרטי. בתיקייה `results/s6/` מתפרסמים רק מזהים, למות, ספירות ושיעורים.

</div>
