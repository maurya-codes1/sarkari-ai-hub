# -*- coding: utf-8 -*-
"""
MPBSE (Madhya Pradesh Board) Shuffling and Formatting Helpers
Deterministic option shuffling and strict script isolation.
"""

import random

HI_PREFIXES = ["विकल्प क)", "विकल्प ख)", "विकल्प ग)", "विकल्प घ)"]
EN_PREFIXES = ["Option A)", "Option B)", "Option C)", "Option D)"]
SA_PREFIXES = ["विकल्पः (क)", "विकल्पः (ख)", "विकल्पः (ग)", "विकल्पः (घ)"]
UR_PREFIXES = ["آپشن (الف)", "آپشن (ب)", "آپشن (ج)", "آپشن (د)"]
PA_PREFIXES = ["ਵਿਕਲਪ ੳ)", "ਵਿਕਲਪ ਅ)", "ਵਿਕਲਪ ੲ)", "ਵਿਕਲਪ ਸ)"]
BN_PREFIXES = ["বিকল্প ক)", "বিকল্প খ)", "বিকল্প গ)", "বিকল্প ঘ)"]
MR_PREFIXES = ["पर्याय अ)", "पर्याय ब)", "पर्याय क)", "पर्याय ड)"]
KEYS = ["A", "B", "C", "D"]

def shuffle_monolingual(rng, lang_key, q_text, opts_raw, exp_text, prefix_list, corr_idx=0):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts = []
    new_corr_idx = 0
    ans_text = ""
    for pos, orig_idx in enumerate(indices):
        prefix = prefix_list[pos]
        raw_val = opts_raw[orig_idx]
        for p in prefix_list + HI_PREFIXES + EN_PREFIXES + MR_PREFIXES:
            if raw_val.startswith(p):
                raw_val = raw_val[len(p):].strip()
                break
        clean_text = raw_val.lstrip(") :-.").strip()
        opt_str = f"{prefix} {clean_text}"
        new_opts.append(opt_str)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_text = opt_str
            
    content = {
        lang_key: {
            "question": q_text,
            "options": new_opts,
            "ans": ans_text,
            "explanation": exp_text
        }
    }
    return content, new_corr_idx, KEYS[new_corr_idx]

def shuffle_bilingual(rng, q_hi, opts_hi_raw, exp_hi, q_en, opts_en_raw, exp_en, corr_idx=0):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts_hi = []
    new_opts_en = []
    new_corr_idx = 0
    ans_hi = ""
    ans_en = ""
    for pos, orig_idx in enumerate(indices):
        ltr_hi = ["क)", "ख)", "ग)", "घ)"][pos]
        ltr_en = ["A)", "B)", "C)", "D)"][pos]
        raw_hi = opts_hi_raw[orig_idx]
        raw_en = opts_en_raw[orig_idx]
        if ") " in raw_hi:
            raw_hi = raw_hi.split(") ", 1)[-1]
        if ") " in raw_en:
            raw_en = raw_en.split(") ", 1)[-1]
        opt_hi = f"विकल्प {ltr_hi} {raw_hi.strip()}"
        opt_en = f"Option {ltr_en} {raw_en.strip()}"
        new_opts_hi.append(opt_hi)
        new_opts_en.append(opt_en)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_hi = opt_hi
            ans_en = opt_en
    content = {
        "hi": {
            "question": q_hi,
            "options": new_opts_hi,
            "ans": ans_hi,
            "explanation": exp_hi
        },
        "en": {
            "question": q_en,
            "options": new_opts_en,
            "ans": ans_en,
            "explanation": exp_en
        }
    }
    return content, new_corr_idx, KEYS[new_corr_idx]
