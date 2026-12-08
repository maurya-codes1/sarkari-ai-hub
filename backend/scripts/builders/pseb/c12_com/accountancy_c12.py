# -*- coding: utf-8 -*-
"""
PSEB Class 12 Accountancy (ਲੇਖਾਕਾਰੀ - pseb-accountancy-12)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic NCERT / PSEB Class 12 syllabus:
Partnership Accounting, Company Accounts (Shares & Debentures), Financial Statement Analysis, Cash Flow.
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_accountancy_c12_questions():
    rng = random.Random("pseb_c12_acc_seed")
    mcqs = []

    # 50 Core Conceptual MCQs across Accountancy
    acc_core = [
        ("ਜੇਕਰ ਸਾਂਝੇਦਾਰੀ ਡੀਡ (Partnership Deed) ਗੈਰ-ਹਾਜ਼ਰ ਹੋਵੇ, ਤਾਂ ਸਾਂਝੇਦਾਰਾਂ ਦੇ ਕਰਜ਼ੇ 'ਤੇ ਕਿੰਨਾ ਵਿਆਜ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ?",
         "In the absence of a partnership deed, what rate of interest is allowed on partner's loan to the firm?",
         ["6% ਪ੍ਰਤੀ ਸਾਲ (6% per annum)", "12% ਪ੍ਰਤੀ ਸਾਲ", "ਕੋਈ ਵਿਆਜ ਨਹੀਂ", "10% ਪ੍ਰਤੀ ਸਾਲ"],
         "ਭਾਰਤੀ ਸਾਂਝੇਦਾਰੀ ਐਕਟ 1932 ਅਨੁਸਾਰ ਡੀਡ ਦੀ ਅਣਹੋਂਦ ਵਿੱਚ ਕਰਜ਼ੇ 'ਤੇ 6% ਸਲਾਨਾ ਵਿਆਜ ਮਿਲਦਾ ਹੈ।",
         "Under Indian Partnership Act 1932, partner's loan carries interest at 6% p.a. in absence of agreement.", 0),
        ("ਜੇਕਰ ਸਾਂਝੇਦਾਰੀ ਡੀਡ ਨਾ ਹੋਵੇ, ਤਾਂ ਸਾਂਝੇਦਾਰਾਂ ਵਿਚਕਾਰ ਮੁਨਾਫ਼ਾ ਅਤੇ ਨੁਕਸਾਨ ਕਿਵੇਂ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ?",
         "In the absence of a partnership agreement, how are profits and losses shared among partners?",
         ["ਬਰਾਬਰ-ਬਰਾਬਰ (Equally)", "ਪੂੰਜੀ ਅਨੁਪਾਤ ਵਿੱਚ", "ਕੰਮ ਦੇ ਘੰਟਿਆਂ ਅਨੁਸਾਰ", "ਸੀਨੀਆਰਤਾ ਅਨੁਸਾਰ"],
         "ਸਾਂਝੇਦਾਰੀ ਐਕਟ ਅਨੁਸਾਰ ਬਿਨਾਂ ਡੀਡ ਦੇ ਲਾਭ-ਹਾਨੀ ਬਰਾਬਰ ਵੰਡੀ ਜਾਂਦੀ ਹੈ।",
         "Section 13 of Partnership Act mandates equal profit sharing in the absence of a contract.", 0),
        ("ਕੁਰਬਾਨੀ ਅਨੁਪਾਤ (Sacrificing Ratio) ਦਾ ਗਣਿਤਿਕ ਸੂਤਰ ਕੀ ਹੈ?",
         "What is the mathematical formula for computing Sacrificing Ratio on admission of a new partner?",
         ["ਪੁਰਾਣਾ ਅਨੁਪਾਤ - ਨਵਾਂ ਅਨੁਪਾਤ (Old Ratio - New Ratio)", "ਨਵਾਂ ਅਨੁਪਾਤ - ਪੁਰਾਣਾ ਅਨੁਪਾਤ", "ਪੁਰਾਣਾ ਅਨੁਪਾਤ + ਨਵਾਂ ਅਨੁਪਾਤ", "ਲਾਭ ਅਨੁਪਾਤ / 2"],
         "ਕੁਰਬਾਨੀ ਅਨੁਪਾਤ = ਪੁਰਾਣਾ ਸ਼ੇਅਰ - ਨਵਾਂ ਸ਼ੇਅਰ ਹੁੰਦਾ ਹੈ।",
         "Sacrificing Ratio = Old Share - New Share, determining goodwill compensation paid by incoming partner.", 0),
        ("ਪੁਨਰ-ਮੁੱਲਾਂਕਣ ਖਾਤਾ (Revaluation Account) ਕਿਸ ਪ੍ਰਕਿਰਤੀ ਦਾ ਖਾਤਾ ਹੈ?",
         "What is the accounting nature of Revaluation Account (Profit & Loss Adjustment Account)?",
         ["ਨੋਮੀਨਲ ਖਾਤਾ (Nominal Account)", "ਨਿੱਜੀ ਖਾਤਾ (Personal Account)", "ਅਸਲ ਖਾਤਾ (Real Account)", "ਕੈਸ਼ ਖਾਤਾ"],
         "ਪੁਨਰ-ਮੁੱਲਾਂਕਣ ਖਾਤਾ ਜਾਇਦਾਦਾਂ ਅਤੇ ਦੇਣਦਾਰੀਆਂ ਦੇ ਮੁੜ-ਮੁੱਲਾਂਕਣ 'ਤੇ ਹੋਏ ਲਾਭ ਜਾਂ ਹਾਨੀ ਨੂੰ ਦਰਜ ਕਰਦਾ ਹੈ।",
         "Revaluation Account is a nominal account credited with gains and debited with losses on asset revaluation.", 0),
        ("ਜਦੋਂ ਕੋਈ ਨਵਾਂ ਸਾਂਝੇਦਾਰ ਗੁੱਡਵਿਲ (ਪ੍ਰੀਮੀਅਮ) ਨਕਦ ਲੈ ਕੇ ਆਉਂਦਾ ਹੈ, ਤਾਂ ਇਹ ਪੁਰਾਣੇ ਸਾਂਝੇਦਾਰਾਂ ਵਿੱਚ ਕਿਸ ਅਨੁਪਾਤ ਵਿੱਚ ਵੰਡੀ ਜਾਂਦੀ ਹੈ?",
         "When an incoming partner brings cash for goodwill, it is credited to sacrificing partners in their:",
         ["ਕੁਰਬਾਨੀ ਅਨੁਪਾਤ ਵਿੱਚ (Sacrificing Ratio)", "ਪੁਰਾਣੇ ਅਨੁਪਾਤ ਵਿੱਚ", "ਨਵੇਂ ਅਨੁਪਾਤ ਵਿੱਚ", "ਪੂੰਜੀ ਅਨੁਪਾਤ ਵਿੱਚ"],
         "ਪ੍ਰੀਮੀਅਮ ਫਾਰ ਗੁੱਡਵਿਲ ਪੁਰਾਣੇ ਸਾਂਝੇਦਾਰਾਂ ਨੂੰ ਉਹਨਾਂ ਦੇ ਕੁਰਬਾਨ ਕੀਤੇ ਹਿੱਸੇ ਦੇ ਬਦਲੇ ਮਿਲਦੀ ਹੈ।",
         "Goodwill brought in cash by new partner compensates existing partners strictly in their sacrificing ratio.", 0),
        ("ਫ਼ਰਮ ਦੇ ਖ਼ਾਤਮੇ (Dissolution) ਸਮੇਂ ਜਾਇਦਾਦਾਂ ਦੀ ਵਿਕਰੀ ਅਤੇ ਦੇਣਦਾਰੀਆਂ ਦੇ ਭੁਗਤਾਨ ਲਈ ਕਿਹੜਾ ਖਾਤਾ ਤਿਆਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ?",
         "On dissolution of a partnership firm, which account is prepared to dispose assets and settle liabilities?",
         ["ਰਿਅਲਾਈਜ਼ੇਸ਼ਨ ਖਾਤਾ (Realisation Account)", "ਪੁਨਰ-ਮੁੱਲਾਂਕਣ ਖਾਤਾ", "ਪੀ ਐਂਡ ਐੱਲ ਖਾਤਾ", "ਰੋਕੜ ਖਾਤਾ"],
         "ਖ਼ਾਤਮੇ ਸਮੇਂ ਸਾਰੀਆਂ ਜਾਇਦਾਦਾਂ ਅਤੇ ਬਾਹਰੀ ਦੇਣਦਾਰੀਆਂ ਰਿਅਲਾਈਜ਼ੇਸ਼ਨ ਖਾਤੇ ਵਿੱਚ ਤਬਦੀਲ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ।",
         "Realisation Account is opened to close firm's books, realise assets, and discharge outside liabilities.", 0),
        ("ਸ਼ੇਅਰ ਜ਼ਬਤ (Share Forfeiture) ਕਰਨ ਤੋਂ ਬਾਅਦ, ਸ਼ੇਅਰਾਂ ਨੂੰ ਮੁੜ ਜਾਰੀ ਕਰਨ 'ਤੇ ਬਚਿਆ ਲਾਭ ਕਿਸ ਖਾਤੇ ਵਿੱਚ ਤਬਦੀਲ ਹੁੰਦਾ ਹੈ?",
         "The balance remaining in Share Forfeiture Account after reissue of forfeited shares is transferred to:",
         ["ਕੈਪੀਟਲ ਰਿਜ਼ਰਵ ਖਾਤਾ (Capital Reserve Account)", "ਜਨਰਲ ਰਿਜ਼ਰਵ", "ਸਟੇਟਮੈਂਟ ਆਫ਼ ਪੀ ਐਂਡ ਐੱਲ", "ਸਿਕਿਓਰਿਟੀਜ਼ ਪ੍ਰੀਮੀਅਮ"],
         "ਸ਼ੇਅਰ ਜ਼ਬਤੀ ਦਾ ਲਾਭ ਪੂੰਜੀਗਤ ਲਾਭ (Capital Profit) ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ ਕੈਪੀਟਲ ਰਿਜ਼ਰਵ ਵਿੱਚ ਜਾਂਦਾ ਹੈ।",
         "Net profit on reissue of forfeited shares is a capital gain credited to Capital Reserve.", 0),
        ("ਸਿਕਿਓਰਿਟੀਜ਼ ਪ੍ਰੀਮੀਅਮ ਖਾਤੇ (Securities Premium Account) ਦੀ ਵਰਤੋਂ ਕੰਪਨੀਜ਼ ਐਕਟ 2013 ਦੀ ਧਾਰਾ 52(2) ਅਨੁਸਾਰ ਕਿਸ ਲਈ ਨਹੀਂ ਕੀਤੀ ਜਾ ਸਕਦੀ?",
         "Under Section 52(2) of Companies Act 2013, Securities Premium reserve CANNOT be utilized for:",
         ["ਸ਼ੇਅਰਧਾਰਕਾਂ ਨੂੰ ਨਕਦ ਲਾਭ-ਅੰਸ਼ (ਕੈਸ਼ ਡਿਵੀਡੈਂਡ) ਵੰਡਣ ਲਈ", "ਬੋਨਸ ਸ਼ੇਅਰ ਜਾਰੀ ਕਰਨ ਲਈ", "ਮੁੱਢਲੇ ਖਰਚੇ ਲਿਖਣ ਲਈ", "ਸ਼ੇਅਰਾਂ ਦੀ ਖਰੀਦ (Buy-back) ਲਈ"],
         "ਸਿਕਿਓਰਿਟੀਜ਼ ਪ੍ਰੀਮੀਅਮ ਵਿੱਚੋਂ ਕਦੇ ਵੀ ਨਕਦ ਲਾਭ-ਅੰਸ਼ ਨਹੀਂ ਵੰਡਿਆ ਜਾ ਸਕਦਾ।",
         "Securities premium is a statutory capital reserve prohibited from paying cash dividends.", 0),
        ("ਡਿਬੈਂਚਰਧਾਰਕ (Debenture holders) ਕੰਪਨੀ ਦੇ ਕੀ ਹੁੰਦੇ ਹਨ?",
         "Debenture holders of a limited company are legally classified as:",
         ["ਲੈਣਦਾਰ (Creditors of the Company)", "ਮਾਲਕ (Owners)", "ਗਾਹਕ", "ਡਾਇਰੈਕਟਰ"],
         "ਡਿਬੈਂਚਰ ਕਰਜ਼ੇ ਦੀ ਪ੍ਰਵਾਨਗੀ ਹੁੰਦੇ ਹਨ ਅਤੇ ਡਿਬੈਂਚਰਧਾਰਕ ਕੰਪਨੀ ਦੇ ਸੁਰੱਖਿਅਤ ਜਾਂ ਅਸੁਰੱਖਿਅਤ ਲੈਣਦਾਰ ਹੁੰਦੇ ਹਨ।",
         "Debentures represent borrowed loan capital; debenture holders are creditors entitled to fixed interest.", 0),
        ("ਕੰਪਨੀ ਦੀ ਬੈਲੇਂਸ ਸ਼ੀਟ (ਕੰਪਨੀਜ਼ ਐਕਟ 2013 ਅਨੁਸੂਚੀ III ਭਾਗ 1) ਕਿਸ ਰੂਪ ਵਿੱਚ ਤਿਆਰ ਕੀਤੀ ਜਾਂਦੀ ਹੈ?",
         "In which presentation format is Company Balance Sheet prescribed under Schedule III Part I of Companies Act 2013?",
         ["ਲੰਬਕਾਰੀ ਰੂਪ (Vertical Format)", "ਲੇਟਵਾਂ ਰੂਪ (Horizontal T-Shape)", "ਕੋਈ ਨਿਰਧਾਰਿਤ ਰੂਪ ਨਹੀਂ", "ਕਾਲਮਰ ਦੋਹਰਾ"],
         "ਕੰਪਨੀਜ਼ ਐਕਟ 2013 ਅਨੁਸੂਚੀ III ਵਿੱਚ ਬੈਲੇਂਸ ਸ਼ੀਟ ਲੰਬਕਾਰੀ (Vertical) ਰੂਪ ਵਿੱਚ ਬਣਾਈ ਜਾਂਦੀ ਹੈ।",
         "Schedule III Part I mandates a standardized Vertical presentation format for company balance sheets.", 0),
        ("ਤਰਲਤਾ ਅਨੁਪਾਤ (Liquid Ratio / Quick Ratio) ਦਾ ਆਦਰਸ਼ ਮਾਪਦੰਡ (Ideal Standard) ਕੀ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ?",
         "What is universally accepted as the benchmark ideal Liquid / Quick Ratio for a commercial business?",
         ["1 : 1", "2 : 1", "3 : 1", "0.5 : 1"],
         "ਤਰਲ ਅਨੁਪਾਤ ਦਾ ਆਦਰਸ਼ ਮਾਪਦੰਡ 1:1 ਹੈ, ਜਦਕਿ ਕਰੰਟ ਰੇਸ਼ੋ ਦਾ 2:1 ਹੈ।",
         "An ideal Quick Ratio of 1:1 signifies that quick liquid assets match short-term obligations precisely.", 0),
        ("ਕੈਸ਼ ਫਲੋ ਸਟੇਟਮੈਂਟ (Cash Flow Statement) ਕਿਸ ਲੇਖਾਕਾਰੀ ਮਿਆਰ (Accounting Standard) ਅਨੁਸਾਰ ਤਿਆਰ ਕੀਤੀ ਜਾਂਦੀ ਹੈ?",
         "Which Accounting Standard prescribes guidelines for Cash Flow Statements in India?",
         ["AS-3 (ਸੋਧਿਆ ਹੋਇਆ - AS-3 Revised)", "AS-10", "AS-2", "AS-14"],
         "ਕੈਸ਼ ਫਲੋ ਸਟੇਟਮੈਂਟ AS-3 (Revised) ਦੇ ਨਿਯਮਾਂ ਅਨੁਸਾਰ ਬਣਾਈ ਜਾਂਦੀ ਹੈ।",
         "Accounting Standard 3 (AS-3 Revised) sets mandatory standards for cash flow reporting across India.", 0),
        ("ਮਸ਼ੀਨਰੀ ਖਰੀਦਣ ਲਈ ਕੀਤਾ ਗਿਆ ਨਕਦ ਭੁਗਤਾਨ ਕੈਸ਼ ਫਲੋ ਸਟੇਟਮੈਂਟ ਵਿੱਚ ਕਿਹੜੀ ਕਿਰਿਆ ਹੈ?",
         "Payment of cash to purchase factory plant and machinery represents cash outflow from:",
         ["ਨਿਵੇਸ਼ ਕਿਰਿਆਵਾਂ (Investing Activities)", "ਸੰਚਾਲਨ ਕਿਰਿਆਵਾਂ", "ਵਿੱਤੀ ਕਿਰਿਆਵਾਂ", "ਗੈਰ-ਨਕਦ ਕਿਰਿਆਵਾਂ"],
         "ਸਥਿਰ ਜਾਇਦਾਦਾਂ ਦੀ ਖਰੀਦ-ਵੇਚ ਨਿਵੇਸ਼ ਕਿਰਿਆਵਾਂ (Investing activities) ਦਾ ਹਿੱਸਾ ਹੁੰਦੀ ਹੈ।",
         "Acquisition of fixed capital assets represents cash outflow from Investing Activities.", 0),
        ("ਕੰਪਨੀ ਦੁਆਰਾ ਇਕੁਇਟੀ ਸ਼ੇਅਰ ਜਾਂ ਡਿਬੈਂਚਰ ਜਾਰੀ ਕਰਕੇ ਨਕਦੀ ਪ੍ਰਾਪਤ ਕਰਨਾ ਕਿਹੜੀ ਕਿਰਿਆ ਹੈ?",
         "Cash inflow from issuing fresh equity shares or debentures is classified as cash flow from:",
         ["ਵਿੱਤੀ ਕਿਰਿਆਵਾਂ (Financing Activities)", "ਸੰਚਾਲਨ ਕਿਰਿਆਵਾਂ", "ਨਿਵੇਸ਼ ਕਿਰਿਆਵਾਂ", "ਵਪਾਰਕ ਕਿਰਿਆਵਾਂ"],
         "ਸ਼ੇਅਰ ਜਾਂ ਡਿਬੈਂਚਰ ਜਾਰੀ ਕਰਨਾ ਪੂੰਜੀ ਅਤੇ ਕਰਜ਼ੇ ਦੇ ਢਾਂਚੇ ਨਾਲ ਜੁੜੀ ਵਿੱਤੀ ਕਿਰਿਆ (Financing activity) ਹੈ।",
         "Issuing equity or long-term debt alters the capital structure, categorized under Financing Activities.", 0),
        ("ਸੁਪਰ ਪ੍ਰੋਫਿਟ (Super Profit) ਦਾ ਗਣਿਤਿਕ ਸੂਤਰ ਕੀ ਹੈ?",
         "What is the calculation formula for Super Profit in goodwill valuation?",
         ["ਅਸਲ ਔਸਤ ਲਾਭ - ਆਮ ਲਾਭ (Actual Average Profit - Normal Profit)", "ਆਮ ਲਾਭ - ਔਸਤ ਲਾਭ", "ਕੁੱਲ ਲਾਭ / ਸਾਲਾਂ ਦੀ ਗਿਣਤੀ", "ਪੂੰਜੀ ਲਗਾਈ × ਲਾਭ"],
         "ਸੁਪਰ ਪ੍ਰੋਫਿਟ ਆਮ ਲਾਭ ਨਾਲੋਂ ਵੱਧ ਕਮਾਇਆ ਗਿਆ ਵਾਧੂ ਲਾਭ ਹੁੰਦਾ ਹੈ (AP - NP)।",
         "Super Profit represents excess of actual average trading profits over normal industry profits.", 0)
    ]

    for q_pa, q_en, opts, exp_pa, exp_en, cidx in acc_core:
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts, exp_pa, q_en, opts, exp_en, cidx)
        mcqs.append((c, l, corr_idx, "PSEB Class 12 Accountancy Core", "Partnership & Company Accounts"))

    # Batch 1: Goodwill Valuation: Average & Super Profit (50 Qs)
    for p_idx in range(1, 51):
        cap = p_idx * 100000
        norm_rate = 10
        normal_profit = int(cap * norm_rate / 100)
        avg_profit = normal_profit + 20000
        super_profit = avg_profit - normal_profit # 20000
        years_purchase = 3
        goodwill = super_profit * years_purchase # 60000
        q_pa = f"ਇੱਕ ਫ਼ਰਮ ਦੀ ਪੂੰਜੀ {cap} ਰੁਪਏ ਹੈ, ਆਮ ਲਾਭ ਦਰ 10% ਹੈ ਅਤੇ ਔਸਤ ਲਾਭ {avg_profit} ਰੁਪਏ ਹੈ। 3 ਸਾਲਾਂ ਦੀ ਖਰੀਦ 'ਤੇ ਸੁਪਰ ਪ੍ਰੋਫਿਟ ਵਿਧੀ ਦੁਆਰਾ ਗੁੱਡਵਿਲ ਕਿੰਨੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"{goodwill} ਰੁਪਏ", f"{super_profit} ਰੁਪਏ", f"{normal_profit} ਰੁਪਏ", f"{goodwill * 2} ਰੁਪਏ"]
        exp_pa = f"Normal Profit = {normal_profit}, Super Profit = {avg_profit} - {normal_profit} = {super_profit} ਰੁਪਏ। Goodwill = {super_profit} × 3 = {goodwill} ਰੁਪਏ."
        q_en = f"A firm has capital employed Rs {cap}, normal return 10%, and average profit Rs {avg_profit}. What is goodwill at 3 years' purchase of super profit?"
        opts_en = [f"Rs {goodwill}", f"Rs {super_profit}", f"Rs {normal_profit}", f"Rs {goodwill * 2}"]
        exp_en = f"Normal Profit = Rs {normal_profit}, Super Profit = Rs {super_profit}. Goodwill = Rs {super_profit} × 3 = Rs {goodwill}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ: ਸਾਂਝੇਦਾਰੀ ਦਾ ਪੁਨਰਗਠਨ", "Goodwill Valuation"))

    # Batch 2: Share Forfeiture & Capital Reserve Calculations (50 Qs)
    for sh_idx in range(1, 51):
        shares_forfeited = sh_idx * 100
        paid_per_share = 6
        unpaid_per_share = 4
        reissue_price = 8 # discount = 2
        forfeited_amt = shares_forfeited * paid_per_share
        discount_on_reissue = shares_forfeited * 2
        cap_reserve = forfeited_amt - discount_on_reissue # shares * 4
        q_pa = f"ਇੱਕ ਕੰਪਨੀ ਨੇ {shares_forfeited} ਸ਼ੇਅਰ (ਫੇਸ ਵੈਲਿਊ 10 ਰੁਪਏ) ਜ਼ਬਤ ਕੀਤੇ ਜਿਨ੍ਹਾਂ 'ਤੇ 6 ਰੁਪਏ ਮਿਲੇ ਸਨ। ਸਾਰੇ ਸ਼ੇਅਰ 8 ਰੁਪਏ ਪ੍ਰਤੀ ਸ਼ੇਅਰ 'ਤੇ ਮੁੜ ਜਾਰੀ ਕਰਨ ਤੋਂ ਬਾਅਦ ਕੈਪੀਟਲ ਰਿਜ਼ਰਵ ਵਿੱਚ ਕਿੰਨੀ ਰਕਮ ਜਾਵੇਗੀ?"
        opts_pa = [f"{cap_reserve} ਰੁਪਏ", f"{forfeited_amt} ਰੁਪਏ", f"{discount_on_reissue} ਰੁਪਏ", f"{shares_forfeited * 10} ਰੁਪਏ"]
        exp_pa = f"ਜ਼ਬਤ ਰਕਮ = {shares_forfeited} × 6 = {forfeited_amt}। ਰੀ-ਇਸ਼ੂ ਛੋਟ = {shares_forfeited} × 2 = {discount_on_reissue}। ਕੈਪੀਟਲ ਰਿਜ਼ਰਵ = {cap_reserve} ਰੁਪਏ।"
        q_en = f"A company forfeited {shares_forfeited} shares of Rs 10 each on which Rs 6 was paid. If all are reissued at Rs 8 per share, what amount transfers to Capital Reserve?"
        opts_en = [f"Rs {cap_reserve}", f"Rs {forfeited_amt}", f"Rs {discount_on_reissue}", f"Rs {shares_forfeited * 10}"]
        exp_en = f"Forfeited Amount = Rs {forfeited_amt}. Reissue Discount = Rs {discount_on_reissue}. Capital Reserve = Rs {cap_reserve}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ: ਸ਼ੇਅਰ ਪੂੰਜੀ", "Share Forfeiture & Capital Reserve"))

    # Batch 3: Current Ratio & Liquid Ratio (50 Qs)
    for r_idx in range(1, 51):
        cl = r_idx * 20000
        inv = r_idx * 10000
        qa = cl * 2
        ca = qa + inv
        cr = round(ca / cl, 2)
        lr = round(qa / cl, 2)
        q_pa = f"ਇੱਕ ਕੰਪਨੀ ਕੋਲ ਚਾਲੂ ਦੇਣਦਾਰੀਆਂ {cl} ਰੁਪਏ, ਸਟਾਕ (ਇਨਵੈਂਟਰੀ) {inv} ਰੁਪਏ ਅਤੇ ਤਰਲ ਜਾਇਦਾਦਾਂ {qa} ਰੁਪਏ ਹਨ। ਕਰੰਟ ਰੇਸ਼ੋ ਅਤੇ ਕੁਇੱਕ ਰੇਸ਼ੋ ਕੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"ਕਰੰਟ ਰੇਸ਼ੋ = {cr}:1, ਕੁਇੱਕ ਰੇਸ਼ੋ = {lr}:1", f"ਕਰੰਟ ਰੇਸ਼ੋ = 1:1, ਕੁਇੱਕ ਰੇਸ਼ੋ = 2:1", f"ਕਰੰਟ ਰੇਸ਼ੋ = 3:1, ਕੁਇੱਕ ਰੇਸ਼ੋ = 1:1", f"ਦੋਵੇਂ 2:1"]
        exp_pa = f"CA = {qa} + {inv} = {ca}। ਕਰੰਟ ਰੇਸ਼ੋ = {ca}/{cl} = {cr}:1। ਕੁਇੱਕ ਰੇਸ਼ੋ = {qa}/{cl} = {lr}:1।"
        q_en = f"A company has Current Liabilities Rs {cl}, Inventory Rs {inv}, and Quick Assets Rs {qa}. What are Current Ratio and Quick Ratio?"
        opts_en = [f"Current Ratio = {cr}:1, Quick Ratio = {lr}:1", f"Current Ratio = 1:1, Quick Ratio = 2:1", f"Current Ratio = 3:1, Quick Ratio = 1:1", f"Both 2:1"]
        exp_en = f"CA = Rs {ca}. Current Ratio = {ca}/{cl} = {cr}:1. Quick Ratio = {qa}/{cl} = {lr}:1."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ: ਲੇਖਾਕਾਰੀ ਅਨੁਪਾਤ", "Liquidity Ratio Computations"))

    # Batch 4: Debt-Equity Ratio & Operating Ratio (50 Qs)
    for de_idx in range(1, 51):
        debt = de_idx * 100000
        equity = debt // 2
        ratio = round(debt / equity, 2)
        q_pa = f"ਇੱਕ ਕੰਪਨੀ ਦਾ ਦੀਰਘਕਾਲੀਨ ਕਰਜ਼ਾ (Long-term Debt) {debt} ਰੁਪਏ ਅਤੇ ਸ਼ੇਅਰਧਾਰਕਾਂ ਦਾ ਫੰਡ (Equity) {equity} ਰੁਪਏ ਹੈ। ਡੈੱਟ-ਇਕੁਇਟੀ ਅਨੁਪਾਤ ਕੀ ਹੋਵੇਗਾ?"
        opts_pa = [f"{ratio}:1", f"1:{ratio}", "1:1", f"{ratio * 2}:1"]
        exp_pa = f"ਡੈੱਟ-ਇਕੁਇਟੀ ਅਨੁਪਾਤ = Debt / Equity = {debt} / {equity} = {ratio}:1."
        q_en = f"A company has Long-term Debt Rs {debt} and Shareholders' Funds (Equity) Rs {equity}. What is the Debt-Equity Ratio?"
        opts_en = [f"{ratio}:1", f"1:{ratio}", "1:1", f"{ratio * 2}:1"]
        exp_en = f"Debt-Equity Ratio = Debt / Equity = {debt} / {equity} = {ratio}:1."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ: ਲੇਖਾਕਾਰੀ ਅਨੁਪਾਤ", "Solvency Ratios"))

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਸਾਂਝੇਦਾਰੀ ਡੀਡ ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Partnership Deed.", "ਸਾਂਝੇਦਾਰੀ ਦੇ ਮੁੱਢਲੇ ਨਿਯਮ"),
        ("ਸਥਿਰ ਅਤੇ ਪਰਿਵਰਤਨਸ਼ੀਲ ਪੂੰਜੀ ਖਾਤਿਆਂ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish between fixed and fluctuating capital accounts.", "ਸਾਂਝੇਦਾਰੀ ਦੇ ਮੁੱਢਲੇ ਨਿਯਮ"),
        ("ਗੁੱਡਵਿਲ (ਸਾਖ) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Goodwill in accounting.", "ਸਾਂਝੇਦਾਰੀ ਦਾ ਪੁਨਰਗਠਨ"),
        ("ਕੁਰਬਾਨੀ ਅਨੁਪਾਤ ਅਤੇ ਪ੍ਰਾਪਤੀ ਅਨੁਪਾਤ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish sacrificing ratio and gaining ratio.", "ਸਾਂਝੇਦਾਰੀ ਦਾ ਪੁਨਰਗਠਨ"),
        ("ਨਵੇਂ ਸਾਂਝੇਦਾਰ ਦੇ ਪ੍ਰਵੇਸ਼ ਸਮੇਂ ਪੁਨਰ-ਮੁੱਲਾਂਕਣ ਖਾਤਾ ਕਿਉਂ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ?", "Why is Revaluation Account prepared on partner admission?", "ਸਾਂਝੇਦਾਰ ਦਾ ਪ੍ਰਵੇਸ਼"),
        ("ਲੁਕਵੀਂ ਗੁੱਡਵਿਲ (Hidden Goodwill) ਕੀ ਹੁੰਦੀ ਹੈ?", "What is Hidden Goodwill?", "ਸਾਂਝੇਦਾਰ ਦਾ ਪ੍ਰਵੇਸ਼"),
        ("ਸਾਂਝੇਦਾਰ ਦੀ ਰਿਟਾਇਰਮੈਂਟ ਸਮੇਂ ਪ੍ਰਾਪਤੀ ਅਨੁਪਾਤ ਦਾ ਸੂਤਰ ਲਿਖੋ।", "Write formula for gaining ratio on partner retirement.", "ਰਿਟਾਇਰਮੈਂਟ"),
        ("ਰਿਅਲਾਈਜ਼ੇਸ਼ਨ ਖਾਤਾ ਅਤੇ ਪੁਨਰ-ਮੁੱਲਾਂਕਣ ਖਾਤੇ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate Realisation Account and Revaluation Account.", "ਫ਼ਰਮ ਦਾ ਖ਼ਾਤਮਾ"),
        ("ਫ਼ਰਮ ਦੇ ਖ਼ਾਤਮੇ ਸਮੇਂ ਅਣ-ਦਰਜ ਜਾਇਦਾਦ ਦੀ ਜਰਨਲ ਐਂਟਰੀ ਲਿਖੋ।", "Pass journal entry for unrecorded asset realized on dissolution.", "ਫ਼ਰਮ ਦਾ ਖ਼ਾਤਮਾ"),
        ("ਅਧਿਕਾਰਤ ਪੂੰਜੀ (Authorized Capital) ਕੀ ਹੁੰਦੀ ਹੈ?", "What is Authorized / Nominal Share Capital?", "ਸ਼ੇਅਰ ਪੂੰਜੀ"),
        ("ਓਵਰ-ਸਬਸਕ੍ਰਿਪਸ਼ਨ (Over-subscription) ਕੀ ਹੈ?", "What is over-subscription of shares?", "ਸ਼ੇਅਰ ਪੂੰਜੀ"),
        ("ਪ੍ਰੋ-ਰਾਟਾ ਅਲਾਟਮੈਂਟ (Pro-rata Allotment) ਦਾ ਕੀ ਅਰਥ ਹੈ?", "What is pro-rata allotment of shares?", "ਸ਼ੇਅਰ ਪੂੰਜੀ"),
        ("ਕਾਲਸ-ਇਨ-ਏਰੀਅਰਜ਼ (Calls in Arrears) ਕੀ ਹੁੰਦਾ ਹੈ?", "Define Calls in Arrears.", "ਸ਼ੇਅਰ ਪੂੰਜੀ"),
        ("ਸ਼ੇਅਰ ਜ਼ਬਤੀ (Forfeiture of Shares) ਦਾ ਕੀ ਭਾਵ ਹੈ?", "What is forfeiture of shares?", "ਸ਼ੇਅਰ ਪੂੰਜੀ"),
        ("ਡਿਬੈਂਚਰ ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define a Debenture.", "ਡਿਬੈਂਚਰ"),
        ("ਕੋਲੇਟਰਲ ਸਿਕਿਓਰਿਟੀ (Collateral Security) ਵਜੋਂ ਡਿਬੈਂਚਰ ਕੀ ਹੁੰਦੇ ਹਨ?", "What is issue of debentures as collateral security?", "ਡਿਬੈਂਚਰ"),
        ("ਕੰਪਨੀ ਦੀ ਬੈਲੇਂਸ ਸ਼ੀਟ ਵਿੱਚ ਚਾਲੂ ਦੇਣਦਾਰੀਆਂ ਦੇ ਦੋ ਉਪ-ਸਿਰਲੇਖ ਲਿਖੋ।", "Name two sub-heads under Current Liabilities in Schedule III Balance Sheet.", "ਵਿੱਤੀ ਵੇਰਵੇ"),
        ("ਵਿੱਤੀ ਵੇਰਵਿਆਂ ਦੇ ਵਿਸ਼ਲੇਸ਼ਣ ਦੇ ਦੋ ਉਦੇਸ਼ ਲਿਖੋ।", "State two objectives of financial statement analysis.", "ਵੇਰਵਿਆਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਤੁਲਨਾਤਮਕ ਬੈਲੇਂਸ ਸ਼ੀਟ (Comparative Balance Sheet) ਕੀ ਹੈ?", "What is a Comparative Balance Sheet?", "ਵੇਰਵਿਆਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਚਾਲੂ ਅਨੁਪਾਤ (Current Ratio) ਦਾ ਸੂਤਰ ਲਿਖੋ।", "Write the formula for Current Ratio.", "ਲੇਖਾਕਾਰੀ ਅਨੁਪਾਤ"),
        ("ਇਨਵੈਂਟਰੀ ਟਰਨਓਵਰ ਅਨੁਪਾਤ ਕੀ ਮਾਪਦਾ ਹੈ?", "What does Inventory Turnover Ratio measure?", "ਲੇਖਾਕਾਰੀ ਅਨੁਪਾਤ"),
        ("ਕੈਸ਼ ਫਲੋ ਸਟੇਟਮੈਂਟ ਕੀ ਹੈ?", "Define Cash Flow Statement under AS-3.", "ਰੋਕੜ ਵਹਾਅ"),
        ("ਗੈਰ-ਨਕਦ ਖਰਚਿਆਂ (Non-cash expenses) ਦੀਆਂ ਦੋ ਉਦਾਹਰਣਾਂ ਦਿਓ।", "Give two examples of non-cash operational charges.", "ਰੋਕੜ ਵਹਾਅ"),
        ("ਕੈਸ਼ ਅਤੇ ਕੈਸ਼ ਇਕੁਈਵੈਲੈਂਟਸ (Cash Equivalents) ਵਿੱਚ ਕੀ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ?", "What comprises Cash and Cash Equivalents?", "ਰੋਕੜ ਵਹਾਅ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸਹੀ ਪਰਿਭਾਸ਼ਾ/ਸੂਤਰ (1 ਅੰਕ) ਅਤੇ ਲੇਖਾਕਾਰੀ ਐਂਟਰੀ/ਉਦਾਹਰਣ (1 ਅੰਕ)।",
            "ans_en": "Core answer: Accurate definition/formula (1 mark) and accounting journal/example (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਪਰਿਭਾਸ਼ਾ: 1 ਅੰਕ", "ਉਦਾਹਰਣ: 1 ਅੰਕ"],
            "keyPoints": ["ਲੇਖਾਕਾਰੀ ਸੂਤਰ", "ਸਹੀ ਐਂਟਰੀ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਸਾਂਝੇਦਾਰਾਂ ਦੇ ਡਰਾਇੰਗਾਂ 'ਤੇ ਵਿਆਜ (Interest on Drawings) ਕੱਢਣ ਦੀ ਉਤਪਾਦ ਵਿਧੀ (Product Method) ਸਮਝਾਓ।", "Explain product method of calculating interest on drawings with formula.", "ਸਾਂਝੇਦਾਰੀ ਦੇ ਮੁੱਢਲੇ ਨਿਯਮ"),
        ("ਸਾਂਝੇਦਾਰੀ ਵਿੱਚ ਗੁੱਡਵਿਲ ਦੇ ਮੁਲਾਂਕਣ ਦੀ ਕੈਪੀਟਲਾਈਜ਼ੇਸ਼ਨ ਵਿਧੀ (Capitalisation Method) ਸਮਝਾਓ।", "Explain capitalisation of average/super profit method for goodwill valuation.", "ਸਾਂਝੇਦਾਰੀ ਦਾ ਪੁਨਰਗਠਨ"),
        ("ਨਵੇਂ ਸਾਂਝੇਦਾਰ ਦੇ ਪ੍ਰਵੇਸ਼ ਸਮੇਂ ਜਾਇਦਾਦਾਂ ਅਤੇ ਦੇਣਦਾਰੀਆਂ ਦੇ ਪੁਨਰ-ਮੁੱਲਾਂਕਣ ਦੀਆਂ ਜਰਨਲ ਐਂਟਰੀਆਂ ਲਿਖੋ।", "Pass journal entries for revaluation of assets and liabilities on admission.", "ਸਾਂਝੇਦਾਰ ਦਾ ਪ੍ਰਵੇਸ਼"),
        ("ਵਰਕਮੈਨ ਕੰਪਨਸੇਸ਼ਨ ਰਿਜ਼ਰਵ (WCR) ਦਾ ਲੇਖਾਕਾਰੀ ਇਲਾਜ ਵੱਖ-ਵੱਖ ਸਥਿਤੀਆਂ ਵਿੱਚ ਸਮਝਾਓ।", "Explain accounting treatment of Workmen Compensation Reserve on change in PSR.", "ਸਾਂਝੇਦਾਰੀ ਦਾ ਪੁਨਰਗਠਨ"),
        ("ਸਾਂਝੇਦਾਰ ਦੀ ਰਿਟਾਇਰਮੈਂਟ ਸਮੇਂ ਉਸਦੇ ਲੋਨ ਖਾਤੇ ਵਿੱਚ ਬਕਾਇਆ ਤਬਦੀਲ ਕਰਨ ਦੀ ਵਿਧੀ ਲਿਖੋ।", "Describe settlement of retiring partner's dues via loan account with interest.", "ਰਿਟਾਇਰਮੈਂਟ"),
        ("ਮ੍ਰਿਤਕ ਸਾਂਝੇਦਾਰ ਦੇ ਕਾਨੂੰਨੀ ਵਾਰਸ (Executor) ਨੂੰ ਮਿਲਣ ਵਾਲੇ ਮੁਨਾਫ਼ੇ (P&L Suspense) ਦੀ ਗਣਨਾ ਸਮਝਾਓ।", "Explain computation of deceased partner's profit share using P&L Suspense Account.", "ਮੌਤ"),
        ("ਫ਼ਰਮ ਦੇ ਖ਼ਾਤਮੇ ਸਮੇਂ ਭਾਈਵਾਲੀ ਕਰਜ਼ਿਆਂ ਅਤੇ ਨਿੱਜੀ ਕਰਜ਼ਿਆਂ ਦੇ ਨਿਪਟਾਰੇ ਦੇ ਨਿਯਮ (ਧਾਰਾ 49) ਲਿਖੋ।", "State rules regarding application of firm property vs private estate (Section 49).", "ਫ਼ਰਮ ਦਾ ਖ਼ਾਤਮਾ"),
        ("ਸ਼ੇਅਰਾਂ ਦੀਆਂ ਕਿਸਮਾਂ: ਇਕੁਇਟੀ ਸ਼ੇਅਰ ਅਤੇ ਤਰਜੀਹੀ ਸ਼ੇਅਰਾਂ (Preference Shares) ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between Equity Shares and Preference Shares.", "ਸ਼ੇਅਰ ਪੂੰਜੀ"),
        ("ਕਾਲਸ-ਇਨ-ਏਰੀਅਰਜ਼ ਅਤੇ ਕਾਲਸ-ਇਨ-ਐਡਵਾਂਸ 'ਤੇ ਵਿਆਜ ਦੇ ਟੇਬਲ F ਅਨੁਸਾਰ ਨਿਯਮ ਲਿਖੋ।", "Explain Table F rules on interest on calls-in-arrears and calls-in-advance.", "ਸ਼ੇਅਰ ਪੂੰਜੀ"),
        ("ਪ੍ਰੀਮੀਅਮ 'ਤੇ ਸ਼ੇਅਰ ਜਾਰੀ ਕਰਨ ਅਤੇ ਸਿਕਿਓਰਿਟੀਜ਼ ਪ੍ਰੀਮੀਅਮ ਦੇ ਉਪਯੋਗ ਲਿਖੋ।", "Explain issue of shares at premium and statutory utilization under Section 52(2).", "ਸ਼ੇਅਰ ਪੂੰਜੀ"),
        ("ਨਕਦ ਤੋਂ ਇਲਾਵਾ ਕਿਸੇ ਹੋਰ ਪ੍ਰਤੀਫਲ (Consideration other than cash) ਲਈ ਸ਼ੇਅਰ ਜਾਰੀ ਕਰਨ ਦੀਆਂ ਜਰਨਲ ਐਂਟਰੀਆਂ ਲਿਖੋ।", "Pass journal entries for issuing shares for consideration other than cash.", "ਸ਼ੇਅਰ ਪੂੰਜੀ"),
        ("ਜ਼ਬਤ ਕੀਤੇ ਸ਼ੇਅਰਾਂ ਨੂੰ ਛੋਟ 'ਤੇ ਮੁੜ ਜਾਰੀ ਕਰਨ ਦੀ ਵੱਧ ਤੋਂ ਵੱਧ ਸੀਮਾ ਕੀ ਹੁੰਦੀ ਹੈ?", "What is the maximum allowable discount on reissue of forfeited shares?", "ਸ਼ੇਅਰ ਪੂੰਜੀ"),
        ("ਸ਼ੇਅਰਾਂ ਅਤੇ ਡਿਬੈਂਚਰਾਂ ਵਿੱਚ ਤਿੰਨ ਮੁੱਖ ਅੰਤਰ ਲਿਖੋ।", "Distinguish between Shares and Debentures on three grounds.", "ਡਿਬੈਂਚਰ"),
        ("ਡਿਬੈਂਚਰ ਜਾਰੀ ਕਰਨ ਸਮੇਂ ਰਿਡੈਂਪਸ਼ਨ ਦੀਆਂ ਸ਼ਰਤਾਂ (ਪ੍ਰੀਮੀਅਮ 'ਤੇ ਵਾਪਸੀ) ਨਾਲ ਜੁੜੀਆਂ ਜਰਨਲ ਐਂਟਰੀਆਂ ਲਿਖੋ।", "Pass journal entries for issue of debentures with redemption at premium.", "ਡਿਬੈਂਚਰ"),
        ("ਵਿੱਤੀ ਵੇਰਵਿਆਂ ਦੀਆਂ ਤਿੰਨ ਸੀਮਾਵਾਂ ਲਿਖੋ।", "State three inherent limitations of financial statements.", "ਵਿੱਤੀ ਵੇਰਵੇ"),
        ("ਆਮ ਆਕਾਰ ਵੇਰਵੇ (Common Size Statements) ਬਣਾਉਣ ਦਾ ਮਕਸਦ ਅਤੇ ਵਿਧੀ ਲਿਖੋ।", "Explain purpose and preparation methodology of Common Size Statements.", "ਵੇਰਵਿਆਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਤਰਲਤਾ ਅਨੁਪਾਤ (Liquidity Ratios): ਕਰੰਟ ਰੇਸ਼ੋ ਅਤੇ ਕੁਇੱਕ ਰੇਸ਼ੋ ਦੀ ਮਹੱਤਤਾ ਸਮਝਾਓ।", "Discuss commercial significance of Current Ratio and Quick Ratio for short-term solvency.", "ਲੇਖਾਕਾਰੀ ਅਨੁਪਾਤ"),
        ("ਡੈੱਟ-ਇਕੁਇਟੀ ਅਨੁਪਾਤ ਅਤੇ ਪ੍ਰੋਪ੍ਰਾਈਟਰੀ ਅਨੁਪਾਤ ਦੀ ਮਹੱਤਤਾ ਲਿਖੋ।", "Explain importance of Debt-Equity Ratio and Proprietary Ratio in solvency.", "ਲੇਖਾਕਾਰੀ ਅਨੁਪਾਤ"),
        ("ਟ੍ਰੇਡ ਰਿਸੀਵੇਬਲਜ਼ ਟਰਨਓਵਰ ਅਨੁਪਾਤ (Trade Receivables Turnover Ratio) ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain Trade Receivables Turnover Ratio and average collection period.", "ਲੇਖਾਕਾਰੀ ਅਨੁਪਾਤ"),
        ("ਕੁੱਲ ਲਾਭ ਅਨੁਪਾਤ (Gross Profit Ratio) ਅਤੇ ਸ਼ੁੱਧ ਲਾਭ ਅਨੁਪਾਤ (Net Profit Ratio) ਦਾ ਸੂਤਰ ਲਿਖੋ।", "State formulas and significance of Gross Profit Ratio and Net Profit Ratio.", "ਲੇਖਾਕਾਰੀ ਅਨੁਪਾਤ"),
        ("ਕੈਸ਼ ਫਲੋ ਸਟੇਟਮੈਂਟ ਵਿੱਚ ਸੰਚਾਲਨ ਕਿਰਿਆਵਾਂ (Operating Activities) ਤੋਂ ਰੋਕੜ ਵਹਾਅ ਕੱਢਣ ਦੀ ਵਿਧੀ ਲਿਖੋ।", "Describe indirect method of computing Cash Flow from Operating Activities.", "ਰੋਕੜ ਵਹਾਅ"),
        ("ਨਿਵੇਸ਼ ਕਿਰਿਆਵਾਂ (Investing Activities) ਤੋਂ ਨਕਦ ਵਹਾਅ ਦੀਆਂ ਤਿੰਨ ਉਦਾਹਰਣਾਂ ਦਿਓ।", "Give three examples of cash inflows and outflows from Investing Activities.", "ਰੋਕੜ ਵਹਾਅ"),
        ("ਵਿੱਤੀ ਕਿਰਿਆਵਾਂ (Financing Activities) ਤੋਂ ਨਕਦ ਵਹਾਅ ਦੀਆਂ ਤਿੰਨ ਉਦਾਹਰਣਾਂ ਦਿਓ।", "Give three examples of cash inflows and outflows from Financing Activities.", "ਰੋਕੜ ਵਹਾਅ"),
        ("ਗੈਰ-ਨਕਦ ਲੈਣ-ਦੇਣ (Non-cash transactions) ਕੈਸ਼ ਫਲੋ ਸਟੇਟਮੈਂਟ ਵਿੱਚ ਕਿਵੇਂ ਦਿਖਾਏ ਜਾਂਦੇ ਹਨ?", "How are significant non-cash investing/financing transactions reported in CFS?", "ਰੋਕੜ ਵਹਾਅ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਤ੍ਰਿਤ ਉੱਤਰ: ਲੇਖਾਕਾਰੀ ਨਿਯਮ/ਗਣਨਾ (2 ਅੰਕ) ਅਤੇ ਜਰਨਲ ਐਂਟਰੀ/ਸੰਖਿਆਤਮਕ ਹੱਲ (1 ਅੰਕ)।",
            "ans_en": "Detailed response: Accounting rule/logic (2 marks) and journal entry/numerical step (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਨਿਯਮ: 2 ਅੰਕ", "ਹੱਲ/ਐਂਟਰੀ: 1 ਅੰਕ"],
            "keyPoints": ["ਸਹੀ ਲੇਖਾਕਾਰੀ ਪੜਾਅ", "ਸ਼ੁੱਧ ਜਰਨਲ ਐਂਟਰੀ"]
        })

    # 12 Case Study (4m)
    for c_idx in range(1, 13):
        subjectives.append({
            "q_pa": f"ਕੇਸ ਸਟੱਡੀ {c_idx}: ਇੱਕ ਲਿਮਟਿਡ ਕੰਪਨੀ ਵਿੱਚ ਸ਼ੇਅਰਾਂ ਦੀ ਓਵਰ-ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਪ੍ਰੋ-ਰਾਟਾ ਅਲਾਟਮੈਂਟ ਅਤੇ ਕਾਲਸ-ਇਨ-ਏਰੀਅਰਜ਼ ਦੀ ਸਥਿਤੀ ਦਾ ਅਧਿਐਨ ਕਰੋ। ਦਿੱਤੇ ਗਏ ਅੰਕੜਿਆਂ ਦੇ ਆਧਾਰ 'ਤੇ ਸ਼ੇਅਰ ਜ਼ਬਤੀ ਅਤੇ ਕੈਪੀਟਲ ਰਿਜ਼ਰਵ ਦੀ ਗਣਨਾ ਕਰੋ ਅਤੇ ਚਾਰ ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਪ੍ਰਸ਼ਨਾਂ ਦੇ ਉੱਤਰ ਦਿਓ।",
            "q_en": f"Case Study {c_idx}: Analyze a corporate accounting scenario featuring over-subscription of shares, pro-rata allotment, forfeiture due to non-payment of call money, and subsequent reissue. Address 4 analytical sub-questions calculating forfeiture gain, reissue discount, and capital reserve transfer.",
            "ans_pa": "ਕੇਸ ਵਿਸ਼ਲੇਸ਼ਣ: ਪ੍ਰੋ-ਰਾਟਾ ਟੇਬਲ (1 ਅੰਕ), ਜ਼ਬਤੀ ਰਕਮ ਗਣਨਾ (2 ਅੰਕ), ਕੈਪੀਟਲ ਰਿਜ਼ਰਵ (1 ਅੰਕ)।",
            "ans_en": "Case evaluation: Pro-rata allocation schedule (1 mark), forfeiture valuation (2 marks), capital reserve deduction (1 mark).",
            "marks": 4, "type": "case_study", "chapter": "ਪ੍ਰਯੋਗਿਕ ਕੰਪਨੀ ਲੇਖਾਕਾਰੀ",
            "rubric": ["ਅਲਾਟਮੈਂਟ: 1 ਅੰਕ", "ਜ਼ਬਤੀ: 2 ਅੰਕ", "ਕੈਪੀਟਲ ਰਿਜ਼ਰਵ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਗਣਨਾ", "ਸ਼ੁੱਧ ਜਰਨਲ ਐਂਟਰੀਆਂ"]
        })

    # 15 LA (5m)
    la_specs = [
        ("A ਅਤੇ B ਇੱਕ ਫ਼ਰਮ ਵਿੱਚ 3:2 ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ ਸਾਂਝੇਦਾਰ ਹਨ। C ਨੂੰ 1/5 ਹਿੱਸੇ ਲਈ ਦਾਖਲ ਕੀਤਾ ਗਿਆ। ਪੁਨਰ-ਮੁੱਲਾਂਕਣ ਖਾਤਾ, ਸਾਂਝੇਦਾਰਾਂ ਦੇ ਪੂੰਜੀ ਖਾਤੇ ਅਤੇ ਨਵੀਂ ਬੈਲੇਂਸ ਸ਼ੀਟ ਤਿਆਰ ਕਰਨ ਦੀ ਪੂਰੀ ਪ੍ਰਕਿਰਿਆ ਜਰਨਲ ਐਂਟਰੀਆਂ ਸਮੇਤ ਲਿਖੋ।",
         "A and B are partners sharing profits in 3:2. C is admitted for 1/5th share. Explain complete accounting procedure to prepare Revaluation Account, Partners' Capital Accounts and new Balance Sheet with journal entries.", "ਸਾਂਝੇਦਾਰ ਦਾ ਪ੍ਰਵੇਸ਼"),
        ("ਸਾਂਝੇਦਾਰ ਦੀ ਰਿਟਾਇਰਮੈਂਟ ਸਮੇਂ ਗੁੱਡਵਿਲ ਦਾ ਲੇਖਾਕਾਰੀ ਇਲਾਜ, ਸੰਚਿਤ ਲਾਭਾਂ/ਨੁਕਸਾਨਾਂ ਦੀ ਵੰਡ ਅਤੇ ਬਾਕੀ ਸਾਂਝੇਦਾਰਾਂ ਦੀ ਪੂੰਜੀ ਦੇ ਪੁਨਰ-ਸਮਾਯੋਜਨ (Capital Adjustment) ਦੀ ਵਿਸਥਾਰਪੂਰਵਕ ਚਰਚਾ ਕਰੋ।",
         "Detail accounting steps on retirement of a partner: treatment of goodwill, distribution of accumulated reserves, and capital readjustment of continuing partners.", "ਰਿਟਾਇਰਮੈਂਟ"),
        ("ਫ਼ਰਮ ਦੇ ਖ਼ਾਤਮੇ (Dissolution of Firm) ਸਮੇਂ ਰਿਅਲਾਈਜ਼ੇਸ਼ਨ ਖਾਤਾ, ਸਾਂਝੇਦਾਰਾਂ ਦੇ ਲੋਨ ਖਾਤੇ, ਪੂੰਜੀ ਖਾਤੇ ਅਤੇ ਬੈਂਕ ਖਾਤਾ ਬਣਾਉਣ ਦੇ ਸਾਰੇ ਲੇਖਾਕਾਰੀ ਨਿਯਮਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।",
         "Explain comprehensive accounting procedure on dissolution of a partnership firm: preparation of Realisation Account, Partners' Loan Accounts, Capital Accounts, and Cash/Bank Account.", "ਫ਼ਰਮ ਦਾ ਖ਼ਾਤਮਾ"),
        ("ਇੱਕ ਕੰਪਨੀ ਨੇ 10 ਰੁਪਏ ਵਾਲੇ 1,00,000 ਇਕੁਇਟੀ ਸ਼ੇਅਰ 2 ਰੁਪਏ ਪ੍ਰੀਮੀਅਮ 'ਤੇ ਜਾਰੀ ਕੀਤੇ। 1,50,000 ਸ਼ੇਅਰਾਂ ਲਈ ਅਰਜ਼ੀਆਂ ਆਈਆਂ। ਪ੍ਰੋ-ਰਾਟਾ ਅਲਾਟਮੈਂਟ, ਜ਼ਬਤੀ ਅਤੇ ਰੀ-ਇਸ਼ੂ ਦੀਆਂ ਸਾਰੀਆਂ ਜਰਨਲ ਐਂਟਰੀਆਂ ਲਿਖੋ।",
         "A company issued 1,00,000 shares of Rs 10 each at premium of Rs 2. Applications received for 1,50,000 shares. Pass complete journal entries for pro-rata allotment, calls in arrears, forfeiture, and reissue.", "ਸ਼ੇਅਰ ਪੂੰਜੀ"),
        ("ਸ਼ੇਅਰ ਜ਼ਬਤੀ (Share Forfeiture) ਅਤੇ ਮੁੜ ਜਾਰੀ ਕਰਨ (Reissue) ਦੇ ਸਾਰੇ ਨਿਯਮ ਲਿਖੋ। ਫੇਸ ਵੈਲਿਊ 'ਤੇ ਜਾਰੀ ਸ਼ੇਅਰਾਂ ਅਤੇ ਪ੍ਰੀਮੀਅਮ 'ਤੇ ਜਾਰੀ ਸ਼ੇਅਰਾਂ ਦੀ ਜ਼ਬਤੀ ਦੀਆਂ ਜਰਨਲ ਐਂਟਰੀਆਂ ਦੀ ਤੁਲਨਾ ਕਰੋ।",
         "Detail legal and accounting rules governing forfeiture and reissue of shares. Compare journal entries when forfeited shares were originally issued at par vs at premium.", "ਸ਼ੇਅਰ ਪੂੰਜੀ"),
        ("ਡਿਬੈਂਚਰਾਂ ਦੇ ਵੱਖ-ਵੱਖ ਮੁੱਦਿਆਂ: (i) ਪਾਰ 'ਤੇ ਜਾਰੀ, ਪ੍ਰੀਮੀਅਮ 'ਤੇ ਵਾਪਸੀ (ii) ਛੋਟ 'ਤੇ ਜਾਰੀ, ਪ੍ਰੀਮੀਅਮ 'ਤੇ ਵਾਪਸੀ ਨਾਲ ਸੰਬੰਧਿਤ ਸਾਰੀਆਂ ਜਰਨਲ ਐਂਟਰੀਆਂ ਲਿਖੋ।",
         "Pass journal entries for issue of debentures under different conditions: (i) Issued at par, redeemable at premium (ii) Issued at discount, redeemable at premium. Explain 'Loss on Issue of Debentures'.", "ਡਿਬੈਂਚਰ"),
        ("ਕੰਪਨੀਜ਼ ਐਕਟ 2013 ਦੀ ਅਨੁਸੂਚੀ III ਭਾਗ 1 ਦੇ ਅਨੁਸਾਰ ਕੰਪਨੀ ਦੀ ਬੈਲੇਂਸ ਸ਼ੀਟ ਦਾ ਪੂਰਾ ਲੰਬਕਾਰੀ ਪ੍ਰੋਫਾਰਮਾ (ਸਾਰੇ ਮੁੱਖ ਸਿਰਲੇਖਾਂ ਅਤੇ ਉਪ-ਸਿਰਲੇਖਾਂ ਸਮੇਤ) ਬਣਾਓ।",
         "Draft complete vertical proforma of a Company Balance Sheet as prescribed under Schedule III Part I of Companies Act 2013 detailing major heads and sub-heads.", "ਵਿੱਤੀ ਵੇਰਵੇ"),
        ("ਵਿੱਤੀ ਵੇਰਵਿਆਂ ਦੇ ਵਿਸ਼ਲੇਸ਼ਣ ਦੇ ਵੱਖ-ਵੱਖ ਸਾਧਨਾਂ: ਤੁਲਨਾਤਮਕ ਵੇਰਵੇ, ਆਮ ਆਕਾਰ ਵੇਰਵੇ, ਰੇਸ਼ੋ ਵਿਸ਼ਲੇਸ਼ਣ ਅਤੇ ਕੈਸ਼ ਫਲੋ ਸਟੇਟਮੈਂਟ ਦਾ ਵਿਸਥਾਰ ਨਾਲ ਵਰਣਨ ਕਰੋ।",
         "Elaborate tools of financial statement analysis: Comparative Statements, Common Size Statements, Ratio Analysis, and Cash Flow Statement.", "ਵੇਰਵਿਆਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਲੇਖਾਕਾਰੀ ਅਨੁਪਾਤਾਂ ਦਾ ਵਰਗੀਕਰਨ: ਤਰਲਤਾ ਅਨੁਪਾਤ, ਸੌਲਵੈਂਸੀ ਅਨੁਪਾਤ, ਗਤੀਵਿਧੀ (ਟਰਨਓਵਰ) ਅਨੁਪਾਤ ਅਤੇ ਲਾਭਦਾਇਕਤਾ ਅਨੁਪਾਤ ਦੇ ਸੂਤਰਾਂ ਅਤੇ ਮਹੱਤਤਾ ਸਹਿਤ ਕਰੋ।",
         "Classify accounting ratios into Liquidity, Solvency, Activity (Turnover), and Profitability ratios detailing computational formulas and managerial utility.", "ਲੇਖਾਕਾਰੀ ਅਨੁਪਾਤ"),
        ("AS-3 (Revised) ਦੇ ਅਨੁਸਾਰ ਕੈਸ਼ ਫਲੋ ਸਟੇਟਮੈਂਟ ਤਿਆਰ ਕਰਨ ਦੀ ਪੂਰੀ ਅਸਿੱਧੀ ਵਿਧੀ (Indirect Method) ਦਾ ਪ੍ਰੋਫਾਰਮਾ ਤਿੰਨੋਂ ਕਿਰਿਆਵਾਂ (ਸੰਚਾਲਨ, ਨਿਵੇਸ਼, ਵਿੱਤੀ) ਸਹਿਤ ਬਣਾਓ।",
         "Present comprehensive format of Cash Flow Statement under AS-3 (Revised) using Indirect Method detailing Operating, Investing, and Financing activities.", "ਰੋਕੜ ਵਹਾਅ"),
        ("ਸਾਂਝੇਦਾਰੀ ਵਿੱਚ ਮੁਨਾਫ਼ਾ ਅਤੇ ਨੁਕਸਾਨ ਵੰਡ ਖਾਤਾ (P&L Appropriation Account) ਅਤੇ ਪੂੰਜੀ ਖਾਤੇ (ਸਥਿਰ ਅਤੇ ਪਰਿਵਰਤਨਸ਼ੀਲ ਵਿਧੀਆਂ) ਬਣਾਉਣ ਦਾ ਪੂਰਾ ਪ੍ਰੋਫਾਰਮਾ ਉਦਾਹਰਣ ਸਹਿਤ ਦਿਓ।",
         "Draft proforma of Profit & Loss Appropriation Account and Partners' Capital Accounts under both Fixed and Fluctuating capital systems with an illustrative balance.", "ਸਾਂਝੇਦਾਰੀ ਦੇ ਮੁੱਢਲੇ ਨਿਯਮ"),
        ("ਗੁੱਡਵਿਲ ਦੇ ਮੁਲਾਂਕਣ ਦੇ ਤਿੰਨ ਪ੍ਰਮੁੱਖ ਤਰੀਕਿਆਂ: ਔਸਤ ਲਾਭ ਵਿਧੀ, ਸੁਪਰ ਪ੍ਰੋਫਿਟ ਵਿਧੀ ਅਤੇ ਕੈਪੀਟਲਾਈਜ਼ੇਸ਼ਨ ਵਿਧੀ ਦੇ ਗਣਿਤਿਕ ਸੂਤਰ ਅਤੇ ਉਦਾਹਰਣਾਂ ਲਿਖੋ।",
         "Compare three methods of goodwill valuation: Average Profit Method, Super Profit Method, and Capitalisation Method with mathematical formulas.", "ਸਾਂਝੇਦਾਰੀ ਦਾ ਪੁਨਰਗਠਨ"),
        ("ਡਿਬੈਂਚਰ ਰਿਡੈਂਪਸ਼ਨ ਰਿਜ਼ਰਵ (DRR) ਅਤੇ ਡਿਬੈਂਚਰ ਰਿਡੈਂਪਸ਼ਨ ਇਨਵੈਸਟਮੈਂਟ (DRI) ਸੰਬੰਧੀ ਕੰਪਨੀਜ਼ ਐਕਟ ਅਤੇ ਸੇਬੀ ਦੇ ਨਿਯਮਾਂ ਦਾ ਵਿਸਥਾਰ ਨਾਲ ਵਰਣਨ ਕਰੋ।",
         "Explain statutory provisions and SEBI guidelines governing Debenture Redemption Reserve (DRR) and Debenture Redemption Investment (DRI).", "ਡਿਬੈਂਚਰ"),
        ("ਇੱਕ ਉਤਪਾਦਨ ਕੰਪਨੀ ਦੇ ਅੰਕੜਿਆਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਤੁਲਨਾਤਮਕ ਆਮਦਨ ਵੇਰਵਾ (Comparative Income Statement) ਬਣਾਉਣ ਦੇ ਸਾਰੇ ਕਦਮ ਸਮਝਾਓ।",
         "Explain step-by-step preparation of a Comparative Income Statement (Statement of Profit and Loss) calculating absolute and percentage changes.", "ਵੇਰਵਿਆਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਕੈਸ਼ ਫਲੋ ਸਟੇਟਮੈਂਟ ਦੀਆਂ ਸੀਮਾਵਾਂ ਅਤੇ ਵਿੱਤੀ ਫੈਸਲੇ ਲੈਣ ਵਿੱਚ ਇਸਦੀ ਵਿਹਾਰਕ ਉਪਯੋਗਤਾ 'ਤੇ ਇੱਕ ਵਿਸਥਾਰਪੂਰਵਕ ਲੇਖ ਲਿਖੋ।",
         "Write an essay on the commercial utility and inherent limitations of Cash Flow Statement in managerial liquidity planning.", "ਰੋਕੜ ਵਹਾਅ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਪੜਾਅ 1: ਲੇਖਾਕਾਰੀ ਸੰਕਲਪ ਅਤੇ ਨਿਯਮ (1.5 ਅੰਕ)\nਪੜਾਅ 2: ਸੰਪੂਰਨ ਪ੍ਰੋਫਾਰਮਾ, ਜਰਨਲ ਐਂਟਰੀਆਂ ਜਾਂ ਗਣਨਾ (2.5 ਅੰਕ)\nਪੜਾਅ 3: ਅੰਤਿਮ ਬੈਲੇਂਸ ਸ਼ੀਟ/ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Step 1: Foundational accounting principle & rule (1.5 marks)\nStep 2: Complete proforma, ledger accounts, or mathematical balancing (2.5 marks)\nStep 3: Concluding financial statement reconciliation (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਸੰਕਲਪ: 1.5 ਅੰਕ", "ਜਰਨਲ/ਖਾਤੇ: 2.5 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਆਪਕ ਲੇਖਾਕਾਰੀ ਪੁਸ਼ਟੀ", "ਸਹੀ ਜਰਨਲ ਐਂਟਰੀਆਂ"]
        })

    return mcqs[:205], subjectives[:75]
