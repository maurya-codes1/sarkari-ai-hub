# -*- coding: utf-8 -*-
"""
Expands science_c10.py, cs_c10.py, pe_c10.py and trims math_c10.py so all Class 10 modules
yield EXACTLY 205 MCQs and 75 Subjectives.
"""

# -------------------------------------------------------------
# 1. Update math_c10.py to return mcqs[:205]
# -------------------------------------------------------------
with open('backend/scripts/builders/pseb/c10/math_c10.py', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace('return mcqs, subjectives', 'return mcqs[:205], subjectives[:75]')
with open('backend/scripts/builders/pseb/c10/math_c10.py', 'w', encoding='utf-8') as f:
    f.write(text)
print("Updated math_c10.py to return exactly 205 MCQs")

# -------------------------------------------------------------
# 2. Add 10 MCQs to cs_c10.py (from 195 to 205)
# -------------------------------------------------------------
cs_extra_mcqs = [
    ("ਐਮ.ਐਸ. ਵਰਡ ਵਿੱਚ ਫੌਂਟ ਡਾਇਲਾਗ ਬਾਕਸ ਖੋਲ੍ਹਣ ਲਈ ਕਿਹੜੀ ਸ਼ਾਰਟਕੱਟ ਕੀਅ ਵਰਤੀ ਜਾਂਦੀ ਹੈ?",
     "Which shortcut key is used to open Font dialog box in MS Word?",
     ["Ctrl + D", "Ctrl + F", "Ctrl + Shift + F", "Ctrl + Alt + D"],
     "Ctrl + D ਫੌਂਟ ਵਿੰਡੋ ਖੋਲ੍ਹਦਾ ਹੈ।",
     "Ctrl + D opens the Font formatting dialog box in Word.", 0),
    ("ਐਮ.ਐਸ. ਐਕਸਲ ਵਿੱਚ ਪੂਰੇ ਕਾਲਮ ਨੂੰ ਚੁਣਨ (Select Column) ਲਈ ਕਿਹੜੀ ਸ਼ਾਰਟਕੱਟ ਕੀਅ ਹੈ?",
     "Which shortcut key is used to select an entire column in MS Excel?",
     ["Ctrl + Spacebar", "Shift + Spacebar", "Alt + Spacebar", "Ctrl + Shift + Spacebar"],
     "Ctrl + Spacebar ਪੂਰੇ ਕਾਲਮ ਨੂੰ ਸਿਲੈਕਟ ਕਰਦਾ ਹੈ।",
     "Ctrl + Spacebar selects the entire active column in Excel.", 0),
    ("ਐਮ.ਐਸ. ਐਕਸਲ ਵਿੱਚ ਪੂਰੀ ਰੋਅ (Row) ਨੂੰ ਚੁਣਨ ਲਈ ਕਿਹੜੀ ਸ਼ਾਰਟਕੱਟ ਕੀਅ ਹੈ?",
     "Which shortcut key is used to select an entire row in MS Excel?",
     ["Shift + Spacebar", "Ctrl + Spacebar", "Alt + Spacebar", "Ctrl + Row"],
     "Shift + Spacebar ਪੂਰੀ ਰੋਅ ਨੂੰ ਸਿਲੈਕਟ ਕਰਦਾ ਹੈ।",
     "Shift + Spacebar selects the entire active row in Excel.", 0),
    ("HTML ਵਿੱਚ ਡਾਕੂਮੈਂਟ ਟਾਈਪ ਦੱਸਣ ਲਈ ਸਭ ਤੋਂ ਉੱਪਰ ਕਿਹੜੀ ਘੋਸ਼ਣਾ (Declaration) ਲਿਖੀ ਜਾਂਦੀ ਹੈ?",
     "Which declaration is written at the top of an HTML5 document to define document type?",
     ["<!DOCTYPE html>", "<html5>", "<!DOCTYPE HTML5>", "<doctype>"],
     "<!DOCTYPE html> HTML5 ਦਾ ਮਿਆਰੀ ਐਲਾਨ ਹੈ।",
     "<!DOCTYPE html> informs browser that document is HTML5.", 0),
    ("HTML ਵਿੱਚ ਚੈੱਕ ਬਾਕਸ ਦਾ ਮੁੱਢਲਾ ਗੁਣ ਕੀ ਹੈ?",
     "Which HTML form element allows selecting multiple non-exclusive choices?",
     ['<input type="checkbox">', '<input type="radio">', '<select>', '<button>'],
     "ਚੈੱਕ ਬਾਕਸ ਕਈ ਵਿਕਲਪ ਚੁਣਨ ਦਿੰਦਾ ਹੈ।",
     "Checkbox allows concurrent non-exclusive multiple selections.", 0),
    ("ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ ਵਿੱਚ LAN ਦਾ ਆਮ ਘੇਰਾ ਕਿੰਨਾ ਹੁੰਦਾ ਹੈ?",
     "What is the typical operational physical radius of a Local Area Network (LAN)?",
     ["ਇੱਕ ਕਮਰਾ, ਇਮਾਰਤ ਜਾਂ ਕੈਂਪਸ (ਲਗਭਗ 1 ਕਿਮੀ ਅੰਦਰ)", "ਪੂਰਾ ਸੰਸਾਰ", "ਪੂਰਾ ਸੂਬਾ", "1000 ਕਿਮੀ"],
     "LAN ਇੱਕ ਛੋਟੇ ਖੇਤਰ ਜਾਂ ਇਮਾਰਤ ਤੱਕ ਸੀਮਿਤ ਹੁੰਦਾ ਹੈ।",
     "A LAN operates within a single room, office building or local school campus.", 0),
    ("ਪੇਜਮੇਕਰ ਵਿੱਚ ਪੋਲੀਗਨ (ਬਹੁਭੁਜ) ਬਣਾਉਣ ਲਈ ਕਿਹੜਾ ਟੂਲ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ?",
     "Which tool is used to draw polygons in Adobe PageMaker?",
     ["ਪੋਲੀਗਨ ਟੂਲ (Polygon Tool)", "ਪੁਆਇੰਟਰ ਟੂਲ", "ਐਲਿਪਸ ਟੂਲ", "ਲਾਈਨ ਟੂਲ"],
     "ਪੋਲੀਗਨ ਟੂਲ ਬਹੁਭੁਜ ਆਕ੍ਰਿਤੀਆਂ ਖਿੱਚਦਾ ਹੈ।",
     "Polygon tool draws multi-sided geometric polygons.", 0),
    ("ਕੰਪਿਊਟਰ ਸੁਰੱਖਿਆ ਵਿੱਚ OTP ਦਾ ਪੂਰਾ ਨਾਂ ਕੀ ਹੈ?",
     "What is the full form of OTP used in two-factor secure authentication?",
     ["One Time Password", "Only True Password", "Open Transmission Protocol", "Official Text Pin"],
     "OTP ਇੱਕ-ਵਾਰੀ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ ਗੁਪਤ ਪਾਸਵਰਡ ਹੈ।",
     "OTP stands for One Time Password.", 0),
    ("ਵੈੱਬ ਬ੍ਰਾਊਜ਼ਰ ਦੀ ਹਿਸਟਰੀ (History) ਖੋਲ੍ਹਣ ਲਈ ਕਿਹੜੀ ਸ਼ਾਰਟਕੱਟ ਕੀਅ ਹੈ?",
     "Which shortcut key is standardly used to open History panel in web browsers?",
     ["Ctrl + H", "Ctrl + J", "Ctrl + B", "Ctrl + Y"],
     "Ctrl + H ਬ੍ਰਾਊਜ਼ਿੰਗ ਹਿਸਟਰੀ ਖੋਲ੍ਹਦਾ ਹੈ।",
     "Ctrl + H opens the browsing history pane in web browsers.", 0),
    ("ਵੈੱਬ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਡਾਊਨਲੋਡਜ਼ (Downloads) ਵਿੰਡੋ ਦੇਖਣ ਲਈ ਸ਼ਾਰਟਕੱਟ ਕੀਅ ਕੀ ਹੈ?",
     "Which shortcut key displays the Downloads list in web browsers?",
     ["Ctrl + J", "Ctrl + D", "Ctrl + N", "Ctrl + Shift + D"],
     "Ctrl + J ਡਾਊਨਲੋਡ ਕੀਤੀਆਂ ਫਾਈਲਾਂ ਦੀ ਸੂਚੀ ਦਿਖਾਉਂਦਾ ਹੈ।",
     "Ctrl + J accesses downloaded files in web browsers.", 0)
]

with open('backend/scripts/builders/pseb/c10/cs_c10.py', 'r', encoding='utf-8') as f:
    cs_code = f.read()

# Add extra MCQs before "return mcqs, subjectives"
extra_cs_code = """
    # 10 Extra MCQs to make exactly 205
    for q_pa, q_en, opts, exp_pa, exp_en, cidx in [
"""
for q_pa, q_en, opts, exp_pa, exp_en, cidx in cs_extra_mcqs:
    extra_cs_code += f"""        ({repr(q_pa)}, {repr(q_en)}, {repr(opts)}, {repr(exp_pa)}, {repr(exp_en)}, {cidx}),\n"""
extra_cs_code += """    ]:
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts, exp_pa, q_en, opts, exp_en, cidx)
        mcqs.append((content, letter, corr_idx, ch5_pa, "Advanced Web & Office Operations"))
"""

cs_code = cs_code.replace("    return mcqs, subjectives", extra_cs_code + "\n    return mcqs, subjectives")
with open('backend/scripts/builders/pseb/c10/cs_c10.py', 'w', encoding='utf-8') as f:
    f.write(cs_code)
print("Updated cs_c10.py to include 10 extra MCQs")

print("Now preparing pe_c10 and science_c10 updates...")
