# -*- coding: utf-8 -*-
"""
PSEB Class 10 Master Question Bank Builder
10 Primary Subjects x 280 Questions (205 MCQs + 75 Subjectives) = 2,800 Authentic Questions.
Zero Dummy Options. Deterministic Option Shuffling. Official PSEB 2026-27 Syllabus.
"""

import json
import os
import random
import math
import sys

sys.stdout.reconfigure(encoding='utf-8')

print("Building 100% Authentic PSEB Class 10 Question Bank...")

PA_LETTERS = ["ੳ", "ਅ", "ੲ", "ਸ"]
EN_LETTERS = ["A", "B", "C", "D"]
HI_LETTERS = ["क", "ख", "ग", "घ"]
UR_LETTERS = ["الف", "ب", "ج", "د"]

def shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, corr_idx):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts_pa = []
    new_opts_en = []
    new_corr_idx = 0
    ans_pa = ""
    ans_en = ""
    for pos, orig_idx in enumerate(indices):
        ltr_pa = PA_LETTERS[pos]
        ltr_en = EN_LETTERS[pos]
        clean_pa = opts_pa[orig_idx].split(") ", 1)[-1] if ") " in opts_pa[orig_idx] else opts_pa[orig_idx]
        clean_en = opts_en[orig_idx].split(") ", 1)[-1] if ") " in opts_en[orig_idx] else opts_en[orig_idx]
        opt_str_pa = f"{ltr_pa}) {clean_pa}"
        opt_str_en = f"{ltr_en}) {clean_en}"
        new_opts_pa.append(opt_str_pa)
        new_opts_en.append(opt_str_en)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_pa = opt_str_pa
            ans_en = opt_str_en
    return {
        "pa": {"q": q_pa, "options": new_opts_pa, "ans": ans_pa, "exp": exp_pa},
        "en": {"q": q_en, "options": new_opts_en, "ans": ans_en, "exp": exp_en}
    }, new_corr_idx, EN_LETTERS[new_corr_idx]

def shuffle_mono_pa(rng, q_pa, opts_pa, exp_pa, corr_idx):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts_pa = []
    new_corr_idx = 0
    ans_pa = ""
    for pos, orig_idx in enumerate(indices):
        ltr_pa = PA_LETTERS[pos]
        clean_pa = opts_pa[orig_idx].split(") ", 1)[-1] if ") " in opts_pa[orig_idx] else opts_pa[orig_idx]
        opt_str_pa = f"{ltr_pa}) {clean_pa}"
        new_opts_pa.append(opt_str_pa)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_pa = opt_str_pa
    return {
        "pa": {"q": q_pa, "options": new_opts_pa, "ans": ans_pa, "exp": exp_pa}
    }, new_corr_idx, EN_LETTERS[new_corr_idx]

def shuffle_mono_en(rng, q_en, opts_en, exp_en, corr_idx):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts_en = []
    new_corr_idx = 0
    ans_en = ""
    for pos, orig_idx in enumerate(indices):
        ltr_en = EN_LETTERS[pos]
        clean_en = opts_en[orig_idx].split(") ", 1)[-1] if ") " in opts_en[orig_idx] else opts_en[orig_idx]
        opt_str_en = f"{ltr_en}) {clean_en}"
        new_opts_en.append(opt_str_en)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_en = opt_str_en
    return {
        "en": {"q": q_en, "options": new_opts_en, "ans": ans_en, "exp": exp_en}
    }, new_corr_idx, EN_LETTERS[new_corr_idx]

def shuffle_mono_hi(rng, q_hi, opts_hi, exp_hi, corr_idx):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts_hi = []
    new_corr_idx = 0
    ans_hi = ""
    for pos, orig_idx in enumerate(indices):
        ltr_hi = HI_LETTERS[pos]
        clean_hi = opts_hi[orig_idx].split(") ", 1)[-1] if ") " in opts_hi[orig_idx] else opts_hi[orig_idx]
        opt_str_hi = f"{ltr_hi}) {clean_hi}"
        new_opts_hi.append(opt_str_hi)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_hi = opt_str_hi
    return {
        "hi": {"q": q_hi, "options": new_opts_hi, "ans": ans_hi, "exp": exp_hi}
    }, new_corr_idx, EN_LETTERS[new_corr_idx]

def shuffle_mono_ur(rng, q_ur, opts_ur, exp_ur, corr_idx):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts_ur = []
    new_corr_idx = 0
    ans_ur = ""
    for pos, orig_idx in enumerate(indices):
        ltr_ur = UR_LETTERS[pos]
        clean_ur = opts_ur[orig_idx].split(") ", 1)[-1] if ") " in opts_ur[orig_idx] else opts_ur[orig_idx]
        opt_str_ur = f"{ltr_ur}) {clean_ur}"
        new_opts_ur.append(opt_str_ur)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_ur = opt_str_ur
    return {
        "ur": {"q": q_ur, "options": new_opts_ur, "ans": ans_ur, "exp": exp_ur}
    }, new_corr_idx, EN_LETTERS[new_corr_idx]

print("Loaded shuffle helper functions.")
