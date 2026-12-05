# مكتبة prefect_shell للغة APL

مكتبة prefect_shell للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `prefect_shell`.

## التثبيت

```
عمار مكتبة تحميل prefect_shell
```

أو من داخل مشروعك:

```apl
استورد prefect_shell
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `prefect_shell`، فلازم تكون متسطبة:

```
pip install prefect-shell
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 15، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بريفيكت_شيل_كوماندس_جوب_بلوك_قائمة_نص` | `prefect_shell.commands.JobBlock[list[str]]` | دالة |
| `بريفيكت_شيل_كوماندس_جوب_بلوك_قائمة_نص_موديل_بوست_ينيت` | `prefect_shell.commands.JobBlock[list[str]].model_post_init` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_بروسيس` | `prefect_shell.commands.ShellProcess` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_بروسيس_افيتش_نتيجة` | `prefect_shell.commands.ShellProcess.afetch_result` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_بروسيس_انتظار_فور_كومبليتيون` | `prefect_shell.commands.ShellProcess.wait_for_completion` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_بروسيس_اويت_فور_كومبليتيون` | `prefect_shell.commands.ShellProcess.await_for_completion` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_بروسيس_فيتش_نتيجة` | `prefect_shell.commands.ShellProcess.fetch_result` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_وبيراتيون` | `prefect_shell.commands.ShellOperation` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_وبيراتيون_أغلق` | `prefect_shell.commands.ShellOperation.close` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_وبيراتيون_اتريجير` | `prefect_shell.commands.ShellOperation.atrigger` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_وبيراتيون_ارون` | `prefect_shell.commands.ShellOperation.arun` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_وبيراتيون_اكلوس` | `prefect_shell.commands.ShellOperation.aclose` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_وبيراتيون_تريجير` | `prefect_shell.commands.ShellOperation.trigger` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_وبيراتيون_شغّل` | `prefect_shell.commands.ShellOperation.run` | دالة |
| `بريفيكت_شيل_كوماندس_شيل_وبيراتيون_موديل_بوست_ينيت` | `prefect_shell.commands.ShellOperation.model_post_init` | دالة |
