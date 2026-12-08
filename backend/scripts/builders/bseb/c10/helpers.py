# -*- coding: utf-8 -*-
"""
BSEB Class 10 Shuffling and Formatting Helpers
Deterministic option shuffling and strict script isolation.
"""

import random

HI_LETTERS = ["विकल्प क)", "विकल्प ख)", "विकल्प ग)", "विकल्प घ)"]
HI_SHORT_LETTERS = ["क)", "ख)", "ग)", "घ)"]
EN_LETTERS = ["Option A)", "Option B)", "Option C)", "Option D)"]
EN_SHORT_LETTERS = ["A)", "B)", "C)", "D)"]
SA_LETTERS = ["विकल्पः (क)", "विकल्पः (ख)", "विकल्पः (ग)", "विकल्पः (घ)"]
UR_LETTERS = ["الف)", "ب)", "ج)", "د)"]
MAI_LETTERS = ["विकल्प क)", "विकल्प ख)", "विकल्प ग)", "विकल्प घ)"]
KEYS = ["A", "B", "C", "D"]

def shuffle_mono_hi(rng, q_text, opts_raw, exp_text, corr_idx=0):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts = []
    new_corr_idx = 0
    ans_text = ""
    for pos, orig_idx in enumerate(indices):
        ltr = HI_LETTERS[pos]
        clean = opts_raw[orig_idx].split(") ", 1)[-1] if ") " in opts_raw[orig_idx] else opts_raw[orig_idx]
        opt_str = f"{ltr} {clean}"
        new_opts.append(opt_str)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_text = opt_str
    return {
        "hi": {
            "question": q_text,
            "options": new_opts,
            "ans": ans_text,
            "explanation": exp_text
        }
    }, new_corr_idx, KEYS[new_corr_idx]

def shuffle_mono_en(rng, q_text, opts_raw, exp_text, corr_idx=0):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts = []
    new_corr_idx = 0
    ans_text = ""
    for pos, orig_idx in enumerate(indices):
        ltr = EN_LETTERS[pos]
        clean = opts_raw[orig_idx].split(") ", 1)[-1] if ") " in opts_raw[orig_idx] else opts_raw[orig_idx]
        opt_str = f"{ltr} {clean}"
        new_opts.append(opt_str)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_text = opt_str
    return {
        "en": {
            "question": q_text,
            "options": new_opts,
            "ans": ans_text,
            "explanation": exp_text
        }
    }, new_corr_idx, KEYS[new_corr_idx]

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

def shuffle_mono_sa(rng, q_text, opts_raw, exp_text, corr_idx=0):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts = []
    new_corr_idx = 0
    ans_text = ""
    for pos, orig_idx in enumerate(indices):
        ltr = SA_LETTERS[pos]
        clean = opts_raw[orig_idx].split(" ", 1)[-1] if " " in opts_raw[orig_idx] and "(" in opts_raw[orig_idx] else opts_raw[orig_idx]
        opt_str = f"{ltr} {clean}"
        new_opts.append(opt_str)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_text = opt_str
    return {
        "sa": {
            "question": q_text,
            "options": new_opts,
            "ans": ans_text,
            "explanation": exp_text
        }
    }, new_corr_idx, KEYS[new_corr_idx]

def shuffle_mono_ur(rng, q_text, opts_raw, exp_text, corr_idx=0):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts = []
    new_corr_idx = 0
    ans_text = ""
    for pos, orig_idx in enumerate(indices):
        ltr = UR_LETTERS[pos]
        clean = opts_raw[orig_idx].split(") ", 1)[-1] if ") " in opts_raw[orig_idx] else opts_raw[orig_idx]
        opt_str = f"{ltr} {clean}"
        new_opts.append(opt_str)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_text = opt_str
    return {
        "ur": {
            "question": q_text,
            "options": new_opts,
            "ans": ans_text,
            "explanation": exp_text
        }
    }, new_corr_idx, KEYS[new_corr_idx]

def shuffle_mono_mai(rng, q_text, opts_raw, exp_text, corr_idx=0):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts = []
    new_corr_idx = 0
    ans_text = ""
    for pos, orig_idx in enumerate(indices):
        ltr = MAI_LETTERS[pos]
        clean = opts_raw[orig_idx].split(") ", 1)[-1] if ") " in opts_raw[orig_idx] else opts_raw[orig_idx]
        opt_str = f"{ltr} {clean}"
        new_opts.append(opt_str)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_text = opt_str
    return {
        "mai": {
            "question": q_text,
            "options": new_opts,
            "ans": ans_text,
            "explanation": exp_text
        }
    }, new_corr_idx, KEYS[new_corr_idx]
