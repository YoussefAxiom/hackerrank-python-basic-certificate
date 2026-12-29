# HackerRank Python (Basic) Certificate

The record for the **HackerRank Python (Basic) Certificate**, earned 29 December 2026 with a score of 100, plus a small Python lab you can run: six exercises covering the corners the certificate tests, with 14 tests.

**Certificate:** https://www.hackerrank.com/certificates/e6447a6cb055

| | |
| --- | --- |
| Issuer | HackerRank |
| Title | Python (Basic) Certificate |
| Skill | `python_basic` |
| Issued to | Youssef Ahmed |
| Status | earned (the page's own JSON says `test_passed`) |
| Score | 100 |
| Completed | 29 December 2026 |

## What is in this repository

| file | what it is |
| --- | --- |
| `certificate/certificate.json` | the record, read from the certificate page on 29 December 2026, with the page's raw status and timestamp kept beside the values used here |
| `src/verify_certificate.py` | checks the record: every field present, a real certificate id, a URL that carries that id, a skill slug, an earned status, a score that is a percentage, a date that is not in the future |
| `tests/test_verify_certificate.py` | 10 tests, one broken record per rule |
| `py_lab/` | the small project: six exercises, a runner that prints real output, and 14 tests |

```bash
python3 src/verify_certificate.py                  # PASS on the shipped record
python3 -m unittest discover -s tests -v           # 10 tests
cd py_lab && python3 run_exercises.py              # prints what each exercise returns
cd py_lab && python3 -m unittest -v                # 14 tests
```

## The Python lab

Real output of `run_exercises.py`:

```
count_words: {'the': 3, 'cat': 2, 'and': 1, 'hat': 1, 'sat': 1}
top_n(2): [('Aya', 92), ('Carim', 92)]
parse_ints: kept [12, 30, -7], dropped 3
evens_squared: [4, 16, 36]
merge_totals: {'a': 1, 'b': 5, 'c': 4}
format_table:
name    score
------  -----
Aya     92
Bassem  74
Carim   92
```

| exercise | what it exercises |
| --- | --- |
| `count_words` | string splitting, `strip`, case folding, `collections.Counter` |
| `top_n` | sorting with a tuple key, so ties break deterministically |
| `parse_ints` | `try`/`except` on a mixed list, counting what was dropped instead of crashing |
| `evens_squared` | a list comprehension with a filter |
| `format_table` | f-string-free alignment with `ljust` and computed column widths |
| `merge_totals` | dict merging that sums shared keys and leaves its inputs untouched |

## Interview question

**`parse_ints` swallows bad input and returns a count. When is that the wrong design?**

When the caller cannot act on the count. Dropping a value silently is right for a filter over user-entered text, where one typo should not lose the other twenty numbers, and it is wrong for a configuration file, where a bad line means the program's assumptions are broken and continuing hides it. The decision belongs to the boundary that knows what the data means, which is why the count is returned rather than swallowed.

---

# شهادة HackerRank Python (Basic)

سجل شهادة **HackerRank Python (Basic)**، مكتسبة ٢٩ ديسمبر ٢٠٢٦ بدرجة ١٠٠، ومعاها معمل بايثون صغير بيشتغل فعلًا: ست تمارين بتغطي الأجزاء اللي الشهادة بتختبرها، مع ١٤ اختبار.

**الشهادة:** https://www.hackerrank.com/certificates/e6447a6cb055

| | |
| --- | --- |
| الجهة | HackerRank |
| الشهادة | Python (Basic) Certificate |
| المهارة | `python_basic` |
| صاحبها | Youssef Ahmed |
| الحالة | مكتسبة (الـJSON في الصفحة بيكتب `test_passed`) |
| الدرجة | ١٠٠ |
| تاريخ الإتمام | ٢٩ ديسمبر ٢٠٢٦ |

**الملاحظة الأمينة:** الصفحة نفسها بتسمّي الحالة `test_passed` مش `earned`، فالسجل بيحتفظ بالكلمتين: `status` = earned و`status_raw` = test_passed، والسبب مكتوب في `source` جوّه الملف. والتاريخ مسجل **يوم بس** لأن الوقت اللي في الصفحة كان متقدم عن ساعة الجهاز.

**المعمل:** ست دوال — عدّ الكلمات، أعلى n نتيجة، تحويل قائمة مختلطة لأرقام مع عدّ اللي اتفشل، مربعات الأعداد الزوجية، جدول متراص، ودمج قواميس بجمع المفاتيح المشتركة — و`run_exercises.py` بيطبع المخرجات الحقيقية، و١٤ اختبار في `test_exercises.py`.

## سؤال مقابلة

**`parse_ints` بتبلع المدخلات الغلط وترجّع عدّاد. إمتى يكون ده تصميم غلط؟**

لما اللي بينادي الدالة مايقدرش يتصرف في العدّاد. إسقاط قيمة في صمت صح في فلترة نص كتبه المستخدم — غلطة واحدة مش لازم تضيّع العشرين رقم التانيين — وغلط في ملف إعدادات، لأن سطر غلط معناه إن افتراضات البرنامج مكسورة والاستمرار بيخفيها. القرار بيتاخد عند الحد اللي عارف معنى البيانات، وعشان كده العدّاد بيترجع مش بيتبلع.
