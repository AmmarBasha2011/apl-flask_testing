"""مولّد تلقائياً — مكتبة flask_testing لـ APL.

مكتبة flask_testing للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_testing، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_TESTING_FUNCS = {
    "فلاسك_تيستينج_خطأ": "flask_testing.Error",
    "فلاسك_تيستينج_وتيلس_تيست_كاس": "flask_testing.utils.TestCase",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_إنشاء_اب": "flask_testing.utils.TestCase.create_app",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_200": "flask_testing.utils.TestCase.assert200",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_200_2": "flask_testing.utils.TestCase.assert_200",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_400": "flask_testing.utils.TestCase.assert400",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_400_2": "flask_testing.utils.TestCase.assert_400",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_401": "flask_testing.utils.TestCase.assert401",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_401_2": "flask_testing.utils.TestCase.assert_401",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_403": "flask_testing.utils.TestCase.assert403",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_403_2": "flask_testing.utils.TestCase.assert_403",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_404": "flask_testing.utils.TestCase.assert404",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_404_2": "flask_testing.utils.TestCase.assert_404",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_405": "flask_testing.utils.TestCase.assert405",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_405_2": "flask_testing.utils.TestCase.assert_405",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_500": "flask_testing.utils.TestCase.assert500",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_500_2": "flask_testing.utils.TestCase.assert_500",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_تيمبلات_وسيد": "flask_testing.utils.TestCase.assertTemplateUsed",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_تيمبلات_وسيد_2": "flask_testing.utils.TestCase.assert_template_used",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_ريديريكتس": "flask_testing.utils.TestCase.assertRedirects",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_ريديريكتس_2": "flask_testing.utils.TestCase.assert_redirects",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_ستاتوس": "flask_testing.utils.TestCase.assertStatus",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_ستاتوس_2": "flask_testing.utils.TestCase.assert_status",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_كونتيكست": "flask_testing.utils.TestCase.assertContext",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_كونتيكست_2": "flask_testing.utils.TestCase.assert_context",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_ميساج_فلاشيد": "flask_testing.utils.TestCase.assertMessageFlashed",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_اسيرت_ميساج_فلاشيد_2": "flask_testing.utils.TestCase.assert_message_flashed",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_جلب_كونتيكست_فاريابل": "flask_testing.utils.TestCase.get_context_variable",
    "فلاسك_تيستينج_وتيلس_تيست_كاس_ديبوج": "flask_testing.utils.TestCase.debug",
    "فلاسك_تيستينج_وتيلس_جسون_ريسبونس_ميكسين": "flask_testing.utils.JsonResponseMixin",
    "فلاسك_تيستينج_وتيلس_كونتيكست_فاريابل_دويس_نوت_يكسيست": "flask_testing.utils.ContextVariableDoesNotExist",
    "فلاسك_تيستينج_وتيلس_ليف_سيرفير_تيست_كاس": "flask_testing.utils.LiveServerTestCase",
    "فلاسك_تيستينج_وتيلس_ليف_سيرفير_تيست_كاس_إنشاء_اب": "flask_testing.utils.LiveServerTestCase.create_app",
    "فلاسك_تيستينج_وتيلس_ليف_سيرفير_تيست_كاس_جلب_سيرفير_ورل": "flask_testing.utils.LiveServerTestCase.get_server_url",
}

FLASK_TESTING_CONSTS = {
}

IMPORT_MODULES = ['flask_testing', 'flask_testing.utils']
IMPORT_CHECK = r"(?<![\w.])(?:flask_testing)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_TESTING_HELP = [
    "# flask_testing - مكتبة flask_testing للغة APL",
]

_FLASK_TESTING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_testing_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_TESTING_CONSTS:
        return FLASK_TESTING_CONSTS[word]
    if word in FLASK_TESTING_FUNCS:
        return FLASK_TESTING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_TESTING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_TESTING_TOKEN.sub(_flask_testing_replace, text)
