"""مولّد تلقائياً — مكتبة prefect_shell لـ APL.

مكتبة prefect_shell للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prefect_shell، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREFECT_SHELL_FUNCS = {
    "بريفيكت_شيل_كوماندس_جوب_بلوك_قائمة_نص": "prefect_shell.commands.JobBlock[list[str]]",
    "بريفيكت_شيل_كوماندس_جوب_بلوك_قائمة_نص_موديل_بوست_ينيت": "prefect_shell.commands.JobBlock[list[str]].model_post_init",
    "بريفيكت_شيل_كوماندس_شيل_بروسيس": "prefect_shell.commands.ShellProcess",
    "بريفيكت_شيل_كوماندس_شيل_بروسيس_افيتش_نتيجة": "prefect_shell.commands.ShellProcess.afetch_result",
    "بريفيكت_شيل_كوماندس_شيل_بروسيس_انتظار_فور_كومبليتيون": "prefect_shell.commands.ShellProcess.wait_for_completion",
    "بريفيكت_شيل_كوماندس_شيل_بروسيس_اويت_فور_كومبليتيون": "prefect_shell.commands.ShellProcess.await_for_completion",
    "بريفيكت_شيل_كوماندس_شيل_بروسيس_فيتش_نتيجة": "prefect_shell.commands.ShellProcess.fetch_result",
    "بريفيكت_شيل_كوماندس_شيل_وبيراتيون": "prefect_shell.commands.ShellOperation",
    "بريفيكت_شيل_كوماندس_شيل_وبيراتيون_أغلق": "prefect_shell.commands.ShellOperation.close",
    "بريفيكت_شيل_كوماندس_شيل_وبيراتيون_اتريجير": "prefect_shell.commands.ShellOperation.atrigger",
    "بريفيكت_شيل_كوماندس_شيل_وبيراتيون_ارون": "prefect_shell.commands.ShellOperation.arun",
    "بريفيكت_شيل_كوماندس_شيل_وبيراتيون_اكلوس": "prefect_shell.commands.ShellOperation.aclose",
    "بريفيكت_شيل_كوماندس_شيل_وبيراتيون_تريجير": "prefect_shell.commands.ShellOperation.trigger",
    "بريفيكت_شيل_كوماندس_شيل_وبيراتيون_شغّل": "prefect_shell.commands.ShellOperation.run",
    "بريفيكت_شيل_كوماندس_شيل_وبيراتيون_موديل_بوست_ينيت": "prefect_shell.commands.ShellOperation.model_post_init",
}

PREFECT_SHELL_CONSTS = {
}

IMPORT_MODULES = ['prefect_shell', 'prefect_shell.commands']
IMPORT_CHECK = r"(?<![\w.])(?:prefect_shell)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREFECT_SHELL_HELP = [
    "# prefect_shell - مكتبة prefect_shell للغة APL",
]

_PREFECT_SHELL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prefect_shell_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREFECT_SHELL_CONSTS:
        return PREFECT_SHELL_CONSTS[word]
    if word in PREFECT_SHELL_FUNCS:
        return PREFECT_SHELL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREFECT_SHELL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREFECT_SHELL_TOKEN.sub(_prefect_shell_replace, text)
