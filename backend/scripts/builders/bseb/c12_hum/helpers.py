# -*- coding: utf-8 -*-
"""
BSEB Class 12 Humanities Shuffling and Formatting Helpers
Deterministic option shuffling and strict script isolation.
"""

import random

HI_SHORT_LETTERS = ["क)", "ख)", "ग)", "घ)"]
EN_SHORT_LETTERS = ["A)", "B)", "C)", "D)"]
KEYS = ["A", "B", "C", "D"]

def shuffle_bilingual(rng, q_hi, opts_hi_raw, exp_hi, q_en, opts_en_raw, exp_en, corr_idx=0):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts_hi = []
    new_opts_en = []
    new_corr_idx = 0
    ans_hi = ""
    ans_en = ""
    for pos, orig_idx in enumerate(indices):
        ltr_hi = HI_SHORT_LETTERS[pos]
        ltr_en = EN_SHORT_LETTERS[pos]
        clean_hi = opts_hi_raw[orig_idx].split(") ", 1)[-1] if ") " in opts_hi_raw[orig_idx] else opts_hi_raw[orig_idx]
        clean_en = opts_en_raw[orig_idx].split(") ", 1)[-1] if ") " in opts_en_raw[orig_idx] else opts_en_raw[orig_idx]
        opt_hi = f"{ltr_hi} {clean_hi}"
        opt_en = f"{ltr_en} {clean_en}"
        new_opts_hi.append(opt_hi)
        new_opts_en.append(opt_en)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_hi = opt_hi
            ans_en = opt_en
    return {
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
    }, new_corr_idx, KEYS[new_corr_idx]
