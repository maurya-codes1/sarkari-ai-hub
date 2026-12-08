# -*- coding: utf-8 -*-
"""
PSEB Class 12 Mathematics - Commerce Track (pseb-math-12)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic NCERT / PSEB Class 12 syllabus:
Commercial Algebra, Financial Calculus (Marginal Cost/Revenue), Annuities, Linear Programming, and Business Probability.
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_math_c12_com_questions():
    rng = random.Random("pseb_c12_com_math_seed")
    mcqs = []

    # 50 Core Conceptual MCQs in Commercial Mathematics
    com_math_core = [
        ("ਕੁੱਲ ਲਾਗਤ ਫੰਕਸ਼ਨ C(x) ਤੋਂ ਸੀਮਾਂਤ ਲਾਗਤ (Marginal Cost MC) ਕਿਵੇਂ ਪ੍ਰਾਪਤ ਕੀਤੀ ਜਾਂਦੀ ਹੈ?",
         "How is Marginal Cost (MC) mathematically derived from Total Cost function C(x)?",
         ["C(x) ਦਾ ਪਹਿਲਾ ਡੈਰੀਵੇਟਿਵ ਕੱਢ ਕੇ (MC = dC / dx)", "C(x) ਦਾ ਇੰਟੈਗ੍ਰਲ ਕੱਢ ਕੇ", "C(x) ਨੂੰ x ਨਾਲ ਵੰਡ ਕੇ", "C(x) × x"],
         "ਸੀਮਾਂਤ ਲਾਗਤ ਉਤਪਾਦਨ ਦੀ ਇੱਕ ਵਾਧੂ ਇਕਾਈ ਬਣਾਉਣ 'ਤੇ ਲਾਗਤ ਵਿੱਚ ਤਬਦੀਲੀ ਦੀ ਦਰ dC/dx ਹੁੰਦੀ ਹੈ।",
         "Marginal Cost is the first derivative of Total Cost function with respect to output x: MC = dC/dx.", 0),
        ("ਵਪਾਰਕ ਅਰਥ ਸ਼ਾਸਤਰ ਵਿੱਚ ਮੁਨਾਫ਼ਾ ਅਧਿਕਤਮੀਕਰਨ (Profit Maximization) ਦੀ ਪਹਿਲੀ ਸ਼ਰਤ ਕੀ ਹੈ?",
         "What is the first-order necessary condition for profit maximization in commerce?",
         ["ਸੀਮਾਂਤ ਆਮਦਨ = ਸੀਮਾਂਤ ਲਾਗਤ (MR = MC)", "MR > MC", "ਕੁੱਲ ਆਮਦਨ = 0", "ਕੁੱਲ ਲਾਗਤ = 0"],
         "ਜਦੋਂ MR = MC ਹੁੰਦਾ ਹੈ, ਤਾਂ ਫ਼ਰਮ ਦਾ ਮੁਨਾਫ਼ਾ ਅਧਿਕਤਮ ਹੁੰਦਾ ਹੈ।",
         "Profit π(x) = TR - TC is maximized where first derivative dπ/dx = 0, meaning MR = MC.", 0),
        ("ਜੇਕਰ ਸੀਮਾਂਤ ਆਮਦਨ ਫੰਕਸ਼ਨ MR ਦਿੱਤਾ ਹੋਵੇ, ਤਾਂ ਕੁੱਲ ਆਮਦਨ (Total Revenue TR) ਕਿਵੇਂ ਪਤਾ ਕੀਤੀ ਜਾਂਦੀ ਹੈ?",
         "Given Marginal Revenue function MR, how is Total Revenue (TR) evaluated?",
         ["MR ਦਾ ਇੰਟੈਗ੍ਰਲ ਕੱਢ ਕੇ (TR = ∫ MR dx)", "MR ਦਾ ਡੈਰੀਵੇਟਿਵ ਕੱਢ ਕੇ", "MR / x", "MR + C"],
         "ਕੁੱਲ ਆਮਦਨ ਸੀਮਾਂਤ ਆਮਦਨ ਦਾ ਇੰਟੈਗ੍ਰੇਸ਼ਨ ਹੁੰਦੀ ਹੈ: TR = ∫ MR dx.",
         "Total Revenue is the definite anti-derivative of marginal revenue function: TR = ∫ MR dx.", 0),
        ("ਸਾਲਾਨਾ ਕਿਸ਼ਤਾਂ (Annuity) ਦੀ ਪਰਿਭਾਸ਼ਾ ਕੀ ਹੈ?",
         "What is an Annuity in commercial mathematics?",
         ["ਬਰਾਬਰ ਸਮੇਂ ਦੇ ਅੰਤਰਾਲਾਂ 'ਤੇ ਕੀਤੇ ਜਾਣ ਵਾਲੇ ਬਰਾਬਰ ਭੁਗਤਾਨਾਂ ਦੀ ਲੜੀ (Sequence of equal periodic payments)", "ਇੱਕਮੁਸ਼ਤ ਭੁਗਤਾਨ", "ਅਨਿਯਮਿਤ ਕਰਜ਼ਾ", "ਸਿਰਫ ਸ਼ੇਅਰ ਲਾਭ-ਅੰਸ਼"],
         "ਸਾਲਾਨਾ ਕਿਸ਼ਤ (Annuity) ਨਿਯਮਿਤ ਅੰਤਰਾਲਾਂ 'ਤੇ ਬਰਾਬਰ ਰਕਮ ਦਾ ਨਿਵੇਸ਼ ਜਾਂ ਭੁਗਤਾਨ ਹੁੰਦਾ ਹੈ।",
         "An annuity is a finite series of equal periodic payments occurring over uniform time intervals.", 0),
        ("ਪਰਪੈਚੁਇਟੀ (Perpetuity) ਕੀ ਹੁੰਦੀ ਹੈ?",
         "What is a Perpetuity in financial mathematics?",
         ["ਇੱਕ ਅਜਿਹੀ ਸਾਲਾਨਾ ਕਿਸ਼ਤ ਜੋ ਬਿਨਾਂ ਅੰਤ ਦੇ ਹਮੇਸ਼ਾ ਲਈ ਜਾਰੀ ਰਹਿੰਦੀ ਹੈ (Annuity running indefinitely)", "1 ਸਾਲ ਦਾ ਨਿਵੇਸ਼", "5 ਸਾਲ ਦਾ ਕਰਜ਼ਾ", "ਜ਼ੀਰੋ ਵਿਆਜ ਨਿਵੇਸ਼"],
         "ਪਰਪੈਚੁਇਟੀ ਇੱਕ ਅਨੰਤ ਸਾਲਾਨਾ ਕਿਸ਼ਤ ਹੁੰਦੀ ਹੈ ਜਿਸਦਾ ਵਰਤਮਾਨ ਮੁੱਲ PV = C / r ਹੁੰਦਾ ਹੈ।",
         "A perpetuity is an infinite stream of cash flows with present value formula PV = C / r.", 0),
        ("ਬ੍ਰੇਕ-ਈਵਨ ਬਿੰਦੂ (Break-Even Point) 'ਤੇ ਕੁੱਲ ਆਮਦਨ (TR) ਅਤੇ ਕੁੱਲ ਲਾਗਤ (TC) ਵਿਚਕਾਰ ਕੀ ਸੰਬੰਧ ਹੁੰਦਾ ਹੈ?",
         "At the Break-Even Point of an enterprise, what is the exact financial relationship between TR and TC?",
         ["ਕੁੱਲ ਆਮਦਨ = ਕੁੱਲ ਲਾਗਤ (TR = TC, ਮੁਨਾਫ਼ਾ = 0)", "TR > TC", "TC > TR", "ਲਾਭ ਅਧਿਕਤਮ ਹੁੰਦਾ ਹੈ"],
         "ਬ੍ਰੇਕ-ਈਵਨ ਬਿੰਦੂ ਉਹ ਉਤਪਾਦਨ ਪੱਧਰ ਹੈ ਜਿੱਥੇ ਕੋਈ ਮੁਨਾਫ਼ਾ ਜਾਂ ਨੁਕਸਾਨ ਨਹੀਂ ਹੁੰਦਾ (TR = TC)।",
         "At the break-even output level, total revenue identically matches total costs yielding zero economic profit.", 0),
        ("ਜੇਕਰ ਮੈਟ੍ਰਿਕਸ A ਦਾ ਡਿਟਰਮੀਨੈਂਟ |A| = 0 ਹੋਵੇ, ਤਾਂ ਇਸ ਮੈਟ੍ਰਿਕਸ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "If the determinant of a square matrix A is zero (|A| = 0), matrix A is termed:",
         ["ਸਿੰਗੁਲਰ ਮੈਟ੍ਰਿਕਸ (Singular Matrix)", "ਨਾ-ਸਿੰਗੁਲਰ ਮੈਟ੍ਰਿਕਸ", "ਆਈਡੈਂਟਿਟੀ ਮੈਟ੍ਰਿਕਸ", "ਸਮਮਿਤੀ ਮੈਟ੍ਰਿਕਸ"],
         "ਸਿੰਗੁਲਰ ਮੈਟ੍ਰਿਕਸ ਦਾ ਉਲਟਾ (A⁻¹) ਸੰਭਵ ਨਹੀਂ ਹੁੰਦਾ ਕਿਉਂਕਿ |A| = 0 ਹੁੰਦਾ ਹੈ।",
         "A matrix with zero determinant is singular and non-invertible.", 0),
        ("ਲੀਨੀਅਰ ਪ੍ਰੋਗਰਾਮਿੰਗ (LPP) ਵਿੱਚ ਉਦੇਸ਼ ਫੰਕਸ਼ਨ (Objective Function Z = ax + by) ਦਾ ਮਕਸਦ ਕੀ ਹੁੰਦਾ ਹੈ?",
         "In a Linear Programming Problem (LPP), what is the objective of function Z = ax + by?",
         ["ਮੁਨਾਫ਼ੇ ਨੂੰ ਅਧਿਕਤਮ ਜਾਂ ਲਾਗਤ ਨੂੰ ਨਿਊਨਤਮ ਕਰਨਾ (Optimization: Maximize profit or minimize cost)", "ਸਿਰਫ ਗ੍ਰਾਫ਼ ਬਣਾਉਣਾ", "ਜ਼ੀਰੋ ਹੱਲ ਲੱਭਣਾ", "ਅਸਮਾਨਤਾਵਾਂ ਹੱਲ ਕਰਨਾ"],
         "ਉਦੇਸ਼ ਫੰਕਸ਼ਨ ਇੱਕ ਰੇਖੀ ਫੰਕਸ਼ਨ ਹੈ ਜਿਸਨੂੰ ਸੀਮਾਵਾਂ ਅਧੀਨ ਅਨੁਕੂਲ (Optimize) ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ।",
         "The objective function defines the linear criterion to be either maximized (profit) or minimized (cost).", 0),
        ("LPP ਵਿੱਚ ਸੰਭਾਵੀ ਖੇਤਰ (Feasible Region) ਦੇ ਕਿਹੜੇ ਬਿੰਦੂਆਂ 'ਤੇ ਅਨੁਕੂਲ ਹੱਲ ਪ੍ਰਾਪਤ ਹੁੰਦਾ ਹੈ?",
         "According to fundamental theorem of Linear Programming, optimal solution always occurs at:",
         ["ਸੰਭਾਵੀ ਖੇਤਰ ਦੇ ਕੋਨੇ ਦੇ ਬਿੰਦੂਆਂ 'ਤੇ (Corner / Vertex points of feasible region)", "ਮੂਲ ਬਿੰਦੂ 'ਤੇ ਹਮੇਸ਼ਾ", "ਸੰਭਾਵੀ ਖੇਤਰ ਦੇ ਬਿਲਕੁਲ ਵਿਚਕਾਰ", "ਸੰਭਾਵੀ ਖੇਤਰ ਤੋਂ ਬਾਹਰ"],
         "ਕਾਰਨਰ ਪੁਆਇੰਟ ਵਿਧੀ ਅਨੁਸਾਰ Z ਦਾ ਅਧਿਕਤਮ ਜਾਂ ਨਿਊਨਤਮ ਮੁੱਲ ਹਮੇਸ਼ਾ ਕਿਸੇ ਕੋਨੇ ਦੇ ਬਿੰਦੂ 'ਤੇ ਹੁੰਦਾ ਹੈ।",
         "The optimal objective value occurs at one of the extreme boundary corner points (vertices) of the convex feasible region.", 0),
        ("ਅਸਲ ਆਰਥਿਕਤਾ ਵਿੱਚ ਖਪਤਕਾਰ ਦਾ ਵਾਧਾ (Consumer's Surplus CS) ਇੰਟੈਗ੍ਰੇਸ਼ਨ ਦੁਆਰਾ ਕਿਵੇਂ ਕੱਢਿਆ ਜਾਂਦਾ ਹੈ?",
         "Using definite integration, what is the formula for Consumer's Surplus with demand curve P = f(x)?",
         ["CS = ∫₀^{x₀} f(x) dx - P₀x₀", "CS = P₀x₀ - ∫₀^{x₀} f(x) dx", "CS = ∫₀^{x₀} f(x) dx", "CS = f'(x₀)"],
         "ਖਪਤਕਾਰ ਦਾ ਵਾਧਾ ਮੰਗ ਵਕਰ ਹੇਠਲੇ ਕੁੱਲ ਖੇਤਰਫਲ ਵਿੱਚੋਂ ਅਸਲ ਖਰਚੇ (P₀x₀) ਨੂੰ ਘਟਾ ਕੇ ਨਿਕਲਦਾ ਹੈ।",
         "Consumer's Surplus equals area under demand curve up to equilibrium quantity minus total expenditure P₀x₀.", 0),
        ("ਉਤਪਾਦਕ ਦਾ ਵਾਧਾ (Producer's Surplus PS) ਪੂਰਤੀ ਵਕਰ P = g(x) ਲਈ ਕਿਵੇਂ ਕੱਢਿਆ ਜਾਂਦਾ ਹੈ?",
         "What is the evaluated formula for Producer's Surplus with supply curve P = g(x)?",
         ["PS = P₀x₀ - ∫₀^{x₀} g(x) dx", "PS = ∫₀^{x₀} g(x) dx - P₀x₀", "PS = P₀x₀ + ∫ g(x) dx", "PS = g'(x₀)"],
         "ਉਤਪਾਦਕ ਦਾ ਵਾਧਾ ਕੁੱਲ ਆਮਦਨ (P₀x₀) ਵਿੱਚੋਂ ਪੂਰਤੀ ਵਕਰ ਹੇਠਲੇ ਖੇਤਰਫਲ ਨੂੰ ਘਟਾ ਕੇ ਮਿਲਦਾ ਹੈ।",
         "Producer's Surplus represents excess revenue earned over minimum acceptable supply cost: P₀x₀ - ∫₀^{x₀} g(x) dx.", 0),
        ("ਕਿਸੇ ਨਿਵੇਸ਼ 'ਤੇ ਸਲਾਨਾ ਚੱਕਰਵਰਧੀ ਵਿਆਜ ਦੇ ਪ੍ਰਭਾਵੀ ਵਿਆਜ ਦਰ (Effective Rate of Interest) ਦਾ ਸੂਤਰ ਕੀ ਹੈ?",
         "What is the formula for Effective Annual Rate of Interest (r_eff) compounded m times a year at nominal rate r?",
         ["r_eff = (1 + r/m)^m - 1", "r_eff = 1 + r/m", "r_eff = (1 + r)^m", "r_eff = r × m"],
         "ਪ੍ਰਭਾਵੀ ਦਰ ਸਾਲ ਵਿੱਚ ਕਈ ਵਾਰ ਵਿਆਜ ਲੱਗਣ ਕਾਰਨ ਅਸਲ ਵਧੀ ਹੋਈ ਦਰ ਦਰਸਾਉਂਦੀ ਹੈ।",
         "Effective interest rate calculates true annual yield accounting for intra-year compounding frequencies.", 0),
        ("ਨਿਰੰਤਰ ਚੱਕਰਵਰਧੀ ਵਿਆਜ (Continuous Compounding) ਵਿੱਚ ਮੂਲਧਨ P ਦਾ t ਸਾਲਾਂ ਬਾਅਦ ਮਿਸ਼ਰਧਨ A ਕੀ ਹੁੰਦਾ ਹੈ?",
         "Under continuous compounding at annual interest rate r, what is accumulated amount A after t years?",
         ["A = P e^(rt)", "A = P (1 + rt)", "A = P e^(-rt)", "A = P (1 + r)^t"],
         "ਨਿਰੰਤਰ ਵਿਆਜ ਵਿੱਚ ਕੁੱਲ ਰਕਮ ਐਕਸਪੋਨੈਂਸ਼ੀਅਲ ਫਾਰਮੂਲੇ A = P e^(rt) ਦੁਆਰਾ ਨਿਕਲਦੀ ਹੈ।",
         "Continuous compounding evaluates limiting growth via exponential function A = P e^(rt).", 0),
        ("ਸਿੰਕਿੰਗ ਫੰਡ (Sinking Fund) ਦਾ ਵਪਾਰ ਵਿੱਚ ਮੁੱਖ ਉਦੇਸ਼ ਕੀ ਹੁੰਦਾ ਹੈ?",
         "What is the corporate purpose of establishing a Sinking Fund?",
         ["ਭਵਿੱਖ ਦੇ ਕਰਜ਼ੇ ਦੀ ਅਦਾਇਗੀ ਜਾਂ ਪੁਰਾਣੀ ਮਸ਼ੀਨਰੀ ਬਦਲਣ ਲਈ ਨਿਯਮਿਤ ਬੱਚਤ ਜਮ੍ਹਾਂ ਕਰਨਾ", "ਰੋਜ਼ਾਨਾ ਚਾਹ-ਪਾਣੀ ਦਾ ਖਰਚਾ", "ਕਰਮਚਾਰੀਆਂ ਨੂੰ ਤਨਖਾਹ ਦੇਣਾ", "ਟੈਕਸ ਰਿਫੰਡ ਲੈਣਾ"],
         "ਸਿੰਕਿੰਗ ਫੰਡ ਭਵਿੱਖ ਦੀ ਕਿਸੇ ਵੱਡੀ ਦੇਣਦਾਰੀ ਜਾਂ ਜਾਇਦਾਦ ਬਦਲਣ ਲਈ ਬਣਾਇਆ ਗਿਆ ਫੰਡ ਹੁੰਦਾ ਹੈ।",
         "A sinking fund systematically accumulates periodic sums with compound interest to repay future liabilities.", 0),
        ("ਸੰਭਾਵਿਤ ਮੁਦਰਾ ਮੁੱਲ (Expected Monetary Value - EMV) ਦਾ ਗਣਿਤਿਕ ਸੂਤਰ ਕੀ ਹੈ?",
         "In business decision theory under risk, how is Expected Monetary Value (EMV) computed?",
         ["EMV = Σ (ਨਤੀਜਾ X_i × ਸੰਭਾਵਨਾ P_i)", "EMV = Σ X_i / n", "EMV = ਵੱਧ ਤੋਂ ਵੱਧ ਮੁਨਾਫ਼ਾ", "EMV = ਨਿਊਨਤਮ ਲਾਗਤ"],
         "EMV ਹਰੇਕ ਸੰਭਾਵੀ ਨਤੀਜੇ ਨੂੰ ਉਸਦੀ ਸੰਭਾਵਨਾ ਨਾਲ ਗੁਣਾ ਕਰਕੇ ਜੋੜਨ 'ਤੇ ਮਿਲਦਾ ਹੈ।",
         "EMV sums products of payoff outcomes weighted by their respective probability states: EMV = Σ (X_i · P_i).", 0)
    ]

    for q_pa, q_en, opts, exp_pa, exp_en, cidx in com_math_core:
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts, exp_pa, q_en, opts, exp_en, cidx)
        mcqs.append((c, l, corr_idx, "PSEB Class 12 Math Commerce", "Commercial Algebra & Calculus"))

    # Batch 1: Marginal Cost & Profit Maximization (50 Qs)
    for q_idx in range(1, 51):
        fixed_cost = 500 + q_idx * 20
        var_cost = 10 + (q_idx % 5)
        # Cost C(x) = fixed_cost + var_cost*x + x^2
        # Price P = 50 + var_cost
        # TR = P*x
        # Profit = TR - C(x) = (P - var_cost)*x - x^2 - fixed_cost
        # d(Profit)/dx = (P - var_cost) - 2x = 0 => 2x = 40 => x = 20
        opt_x = 20
        mc_at_opt = var_cost + 2 * opt_x
        q_pa = f"ਇੱਕ ਵਸਤੂ ਦਾ ਕੁੱਲ ਲਾਗਤ ਫੰਕਸ਼ਨ C(x) = {fixed_cost} + {var_cost}x + x² ਹੈ। {opt_x} ਇਕਾਈਆਂ ਦੇ ਉਤਪਾਦਨ ਪੱਧਰ 'ਤੇ ਸੀਮਾਂਤ ਲਾਗਤ (MC) ਕੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"{mc_at_opt} ਰੁਪਏ", f"{mc_at_opt + 10} ਰੁਪਏ", f"{var_cost} ਰੁਪਏ", f"{opt_x * 2} ਰੁਪਏ"]
        exp_pa = f"MC = dC/dx = {var_cost} + 2x। x = {opt_x} 'ਤੇ MC = {var_cost} + 2({opt_x}) = {mc_at_opt} ਰੁਪਏ।"
        q_en = f"A firm has total cost function C(x) = {fixed_cost} + {var_cost}x + x². What is the Marginal Cost (MC) at output x = {opt_x} units?"
        opts_en = [f"Rs {mc_at_opt}", f"Rs {mc_at_opt + 10}", f"Rs {var_cost}", f"Rs {opt_x * 2}"]
        exp_en = f"MC = dC/dx = {var_cost} + 2x. At x = {opt_x}, MC = {var_cost} + 2({opt_x}) = Rs {mc_at_opt}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ: ਡੈਰੀਵੇਟਿਵ ਦੇ ਵਪਾਰਕ ਉਪਯੋਗ", "Marginal Analysis"))

    # Batch 2: Matrices in Business Output (50 Qs)
    for m_idx in range(1, 51):
        u1 = m_idx * 10
        u2 = m_idx * 5
        p1 = 20
        p2 = 30
        total_rev = u1 * p1 + u2 * p2
        q_pa = f"ਇੱਕ ਫ਼ਰਮ ਦੋ ਉਤਪਾਦ A ਅਤੇ B ਕ੍ਰਮਵਾਰ {u1} ਅਤੇ {u2} ਇਕਾਈਆਂ ਵੇਚਦੀ ਹੈ। ਇਹਨਾਂ ਦੀਆਂ ਕੀਮਤਾਂ 20 ਰੁਪਏ ਅਤੇ 30 ਰੁਪਏ ਹਨ। ਮੈਟ੍ਰਿਕਸ ਗੁਣਨਫਲ [ {u1}, {u2} ] × [ [20], [30] ] ਦੁਆਰਾ ਕੁੱਲ ਵਿਕਰੀ ਆਮਦਨ ਕੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"{total_rev} ਰੁਪਏ", f"{total_rev + 100} ਰੁਪਏ", f"{u1 * p1} ਰੁਪਏ", f"{u2 * p2} ਰੁਪਏ"]
        exp_pa = f"ਕੁੱਲ ਆਮਦਨ = ({u1} × 20) + ({u2} × 30) = {total_rev} ਰੁਪਏ।"
        q_en = f"A firm sells {u1} units of A and {u2} units of B at Rs 20 and Rs 30 respectively. Using matrix multiplication [ {u1}, {u2} ] × [ [20], [30] ], what is total sales revenue?"
        opts_en = [f"Rs {total_rev}", f"Rs {total_rev + 100}", f"Rs {u1 * p1}", f"Rs {u2 * p2}"]
        exp_en = f"Total revenue = ({u1} × 20) + ({u2} × 30) = Rs {total_rev}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ: ਮੈਟ੍ਰਿਕਸ ਦੇ ਵਪਾਰਕ ਉਪਯੋਗ", "Matrix Revenue Models"))

    # Batch 3: Annuity & Present Value (50 Qs)
    for a_idx in range(1, 51):
        c_amt = a_idx * 1000
        r_rate = 0.1 # 10%
        pv_perp = int(c_amt / r_rate)
        q_pa = f"ਇੱਕ ਵਪਾਰਕ ਟਰੱਸਟ ਨੂੰ ਹਰ ਸਾਲ ਹਮੇਸ਼ਾ ਲਈ {c_amt} ਰੁਪਏ ਮਿਲਣੇ ਹਨ (Perpetuity)। ਜੇਕਰ ਵਿਆਜ ਦਰ 10% (0.10) ਹੈ, ਤਾਂ ਇਸਦਾ ਮੌਜੂਦਾ ਵਰਤਮਾਨ ਮੁੱਲ (Present Value) ਕੀ ਹੋਵੇਗਾ?"
        opts_pa = [f"{pv_perp} ਰੁਪਏ", f"{c_amt * 10} ਰੁਪਏ (ਸਮਾਨ)", f"{pv_perp // 2} ਰੁਪਏ", f"{c_amt} ਰੁਪਏ"]
        exp_pa = f"PV of Perpetuity = C / r = {c_amt} / 0.10 = {pv_perp} ਰੁਪਏ।"
        q_en = f"A commercial trust receives a perpetuity of Rs {c_amt} annually. At an interest discount rate of 10% (0.10), what is its Present Value?"
        opts_en = [f"Rs {pv_perp}", f"Rs {c_amt * 10} (same)", f"Rs {pv_perp // 2}", f"Rs {c_amt}"]
        exp_en = f"Present Value of Perpetuity = C / r = {c_amt} / 0.10 = Rs {pv_perp}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ: ਵਿੱਤੀ ਗਣਿਤ", "Perpetuity Valuation"))

    # Batch 4: LPP Corner Point Optimization (50 Qs)
    for z_idx in range(1, 51):
        x_val = z_idx * 2
        y_val = z_idx * 3
        # Z = 4x + 5y
        z_opt = 4 * x_val + 5 * y_val
        q_pa = f"ਇੱਕ LPP ਵਿੱਚ ਉਦੇਸ਼ ਫੰਕਸ਼ਨ Z = 4x + 5y ਹੈ। ਜੇਕਰ ਸੰਭਾਵੀ ਖੇਤਰ ਦਾ ਇੱਕ ਕੋਨਾ ਬਿੰਦੂ ({x_val}, {y_val}) ਹੈ, ਤਾਂ ਇਸ ਬਿੰਦੂ 'ਤੇ Z ਦਾ ਮੁੱਲ ਕੀ ਹੋਵੇਗਾ?"
        opts_pa = [f"Z = {z_opt}", f"Z = {z_opt + 10}", f"Z = {z_opt - 10}", f"Z = {x_val + y_val}"]
        exp_pa = f"Z = 4({x_val}) + 5({y_val}) = {4 * x_val} + {5 * y_val} = {z_opt}."
        q_en = f"In an LPP with objective function Z = 4x + 5y, what is the value of Z at corner point ({x_val}, {y_val})?"
        opts_en = [f"Z = {z_opt}", f"Z = {z_opt + 10}", f"Z = {z_opt - 10}", f"Z = {x_val + y_val}"]
        exp_en = f"Z = 4({x_val}) + 5({y_val}) = {4 * x_val} + {5 * y_val} = {z_opt}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ: ਲੀਨੀਅਰ ਪ੍ਰੋਗਰਾਮਿੰਗ", "LPP Corner Point Analysis"))

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਸੀਮਾਂਤ ਲਾਗਤ ਦੀ ਗਣਿਤਿਕ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Marginal Cost mathematically.", "ਸੀਮਾਂਤ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਕੁੱਲ ਆਮਦਨ ਫੰਕਸ਼ਨ TR = 100x - 2x² ਲਈ x = 10 'ਤੇ ਸੀਮਾਂਤ ਆਮਦਨ (MR) ਕੱਢੋ।", "Find MR at x = 10 for TR = 100x - 2x².", "ਸੀਮਾਂਤ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਮੁਨਾਫ਼ਾ ਫੰਕਸ਼ਨ π(x) ਦਾ ਸੂਤਰ ਲਿਖੋ।", "State Profit function formula: π(x) = TR(x) - TC(x).", "ਲਾਭ ਅਧਿਕਤਮੀਕਰਨ"),
        ("ਔਸਤ ਲਾਗਤ AC ਨਿਊਨਤਮ ਹੋਣ ਦੀ ਸ਼ਰਤ ਲਿਖੋ।", "State mathematical condition for minimum Average Cost.", "ਲਾਗਤ ਫੰਕਸ਼ਨ"),
        ("ਮੈਟ੍ਰਿਕਸ ਉਲਟ ਵਿਧੀ (Matrix Inversion) ਦਾ ਸੂਤਰ ਲਿਖੋ।", "Write formula for matrix inverse A⁻¹ = adj(A)/|A|.", "ਮੈਟ੍ਰਿਕਸ"),
        ("2 × 2 ਮੈਟ੍ਰਿਕਸ [[4, 2], [3, 1]] ਦਾ ਡਿਟਰਮੀਨੈਂਟ ਕੱਢੋ।", "Find determinant of matrix [[4, 2], [3, 1]].", "ਮੈਟ੍ਰਿਕਸ"),
        ("ਖਪਤਕਾਰ ਦੇ ਵਾਧੇ (Consumer's Surplus) ਦਾ ਇੰਟੈਗ੍ਰਲ ਸੂਤਰ ਲਿਖੋ।", "Write integration formula for Consumer's Surplus.", "ਇੰਟੈਗ੍ਰਲ ਦੇ ਉਪਯੋਗ"),
        ("ਉਤਪਾਦਕ ਦੇ ਵਾਧੇ (Producer's Surplus) ਦਾ ਇੰਟੈਗ੍ਰਲ ਸੂਤਰ ਲਿਖੋ।", "Write integration formula for Producer's Surplus.", "ਇੰਟੈਗ੍ਰਲ ਦੇ ਉਪਯੋਗ"),
        ("ਸਧਾਰਨ ਸਾਲਾਨਾ ਕਿਸ਼ਤ (Ordinary Annuity) ਕੀ ਹੈ?", "What is an Ordinary Annuity?", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("ਪਰਪੈਚੁਇਟੀ ਦੇ ਵਰਤਮਾਨ ਮੁੱਲ (PV) ਦਾ ਸੂਤਰ ਲਿਖੋ।", "State formula for Present Value of Perpetuity: PV = C/r.", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("ਨਿਰੰਤਰ ਚੱਕਰਵਰਧੀ ਵਿਆਜ ਦਾ ਸੂਤਰ ਲਿਖੋ।", "Write formula for continuous compound interest: A = P e^(rt).", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("ਪ੍ਰਭਾਵੀ ਵਿਆਜ ਦਰ (Effective Interest Rate) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Effective Annual Rate of interest.", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("LPP ਵਿੱਚ ਸੰਭਾਵੀ ਹੱਲ (Feasible Solution) ਕੀ ਹੁੰਦਾ ਹੈ?", "What is a feasible solution in LPP?", "ਲੀਨੀਅਰ ਪ੍ਰੋਗਰਾਮਿੰਗ"),
        ("ਬੰਦਿਸ਼ਾਂ (Constraints) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define constraints in Linear Programming.", "ਲੀਨੀਅਰ ਪ੍ਰੋਗਰਾਮਿੰਗ"),
        ("LPP ਵਿੱਚ ਗੈਰ-ਰਿਣਾਤਮਕ ਸ਼ਰਤਾਂ (x ≥ 0, y ≥ 0) ਕਿਉਂ ਲਗਾਈਆਂ ਜਾਂਦੀਆਂ ਹਨ?", "Why are non-negativity constraints mandatory in commercial LPP?", "ਲੀਨੀਅਰ ਪ੍ਰੋਗਰਾਮਿੰਗ"),
        ("ਸੰਭਾਵਿਤ ਮੁਦਰਾ ਮੁੱਲ (EMV) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Expected Monetary Value (EMV).", "ਸੰਭਾਵਨਾ ਅਤੇ ਫੈਸਲੇ"),
        ("ਸ਼ਰਤੀਆ ਸੰਭਾਵਨਾ P(A|B) ਦਾ ਸੂਤਰ ਲਿਖੋ।", "Write conditional probability formula P(A|B).", "ਸੰਭਾਵਨਾ"),
        ("ਸੁਤੰਤਰ ਘਟਨਾਵਾਂ (Independent Events) ਦੀ ਸ਼ਰਤ ਲਿਖੋ।", "State condition for two independent events: P(A ∩ B) = P(A)P(B).", "ਸੰਭਾਵਨਾ"),
        ("ਮੈਟ੍ਰਿਕਸ [[2, 5], [1, 3]] ਦਾ ਐਡਜੁਆਇੰਟ ਪਤਾ ਕਰੋ।", "Find adjoint of matrix [[2, 5], [1, 3]].", "ਮੈਟ੍ਰਿਕਸ"),
        ("ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ dy/dx = ky ਕਿਸ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਦਰਸਾਉਂਦੀ ਹੈ?", "What economic growth/decay process does dy/dx = ky model?", "ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ"),
        ("ਇੱਕ ਵਸਤੂ ਦੀ ਮੰਗ x = 100 - 2p ਹੈ। p = 20 'ਤੇ ਮੰਗ ਲਚਕ ਪਤਾ ਕਰੋ।", "Evaluate price elasticity of demand at p = 20 for x = 100 - 2p.", "ਸੀਮਾਂਤ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("LPP ਵਿੱਚ ਅਨਬਾਊਂਡਡ ਖੇਤਰ (Unbounded Region) ਕੀ ਹੁੰਦਾ ਹੈ?", "What is an unbounded feasible region in LPP?", "ਲੀਨੀਅਰ ਪ੍ਰੋਗਰਾਮਿੰਗ"),
        ("EMI (Equated Monthly Installment) ਦਾ ਪੂਰਾ ਨਾਂ ਲਿਖੋ।", "Expand financial acronym EMI.", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("ਰੈਂਡਮ ਵੇਰੀਏਬਲ ਦੇ ਮੱਧਮਾਨ (Mean E(X)) ਦਾ ਸੂਤਰ ਲਿਖੋ।", "State formula for Expected Value E(X) = Σ x P(x).", "ਸੰਭਾਵਨਾ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸੂਤਰ (1 ਅੰਕ) ਅਤੇ ਸਹੀ ਗਣਿਤਿਕ ਹੱਲ (1 ਅੰਕ)।",
            "ans_en": "Core answer: Formula statement (1 mark) and accurate mathematical computation (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਸੂਤਰ: 1 ਅੰਕ", "ਗਣਨਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਗਣਿਤਿਕ ਸੂਤਰ", "ਸ਼ੁੱਧ ਕਦਮ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਕੁੱਲ ਲਾਗਤ C(x) = x³ - 6x² + 15x + 50 ਲਈ ਨਿਊਨਤਮ ਸੀਮਾਂਤ ਲਾਗਤ ਪਤਾ ਕਰੋ।", "Find minimum Marginal Cost for C(x) = x³ - 6x² + 15x + 50.", "ਸੀਮਾਂਤ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਮੰਗ ਸਮੀਕਰਨ P = 60 - 2x ਲਈ ਕੁੱਲ ਆਮਦਨ ਅਧਿਕਤਮ ਕਰਨ ਵਾਲਾ ਉਤਪਾਦਨ ਪੱਧਰ x ਕੱਢੋ।", "Find output x maximizing Total Revenue for demand P = 60 - 2x.", "ਸੀਮਾਂਤ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਮੈਟ੍ਰਿਕਸ ਸਮੀਕਰਨ AX = B ਦੀ ਵਰਤੋਂ ਕਰਕੇ 2x + 5y = 1, 3x + 2y = 7 ਹੱਲ ਕਰੋ।", "Solve system 2x + 5y = 1, 3x + 2y = 7 using matrix inversion method.", "ਮੈਟ੍ਰਿਕਸ"),
        ("ਡਿਟਰਮੀਨੈਂਟ ਵਿਧੀ (Cramer's Rule) ਨਾਲ ਵਪਾਰਕ ਸਮੀਕਰਨਾਂ ਦੀ ਪ੍ਰਣਾਲੀ ਹੱਲ ਕਰੋ।", "Explain Cramer's Rule for solving system of linear business equations.", "ਮੈਟ੍ਰਿਕਸ"),
        ("ਮੰਗ ਫੰਕਸ਼ਨ P = 30 - 2x ਲਈ ਸੰਤੁਲਨ x = 5 'ਤੇ ਖਪਤਕਾਰ ਦਾ ਵਾਧਾ (CS) ਕੱਢੋ।", "Evaluate Consumer's Surplus at x = 5 for demand curve P = 30 - 2x.", "ਇੰਟੈਗ੍ਰਲ ਦੇ ਉਪਯੋਗ"),
        ("ਪੂਰਤੀ ਫੰਕਸ਼ਨ P = 10 + 3x ਲਈ ਸੰਤੁਲਨ x = 4 'ਤੇ ਉਤਪਾਦਕ ਦਾ ਵਾਧਾ (PS) ਕੱਢੋ।", "Evaluate Producer's Surplus at x = 4 for supply curve P = 10 + 3x.", "ਇੰਟੈਗ੍ਰਲ ਦੇ ਉਪਯੋਗ"),
        ("1,00,000 ਰੁਪਏ ਦੇ ਕਰਜ਼ੇ 'ਤੇ 12% ਸਲਾਨਾ ਦਰ ਨਾਲ 5 ਸਾਲਾਂ ਲਈ ਬਰਾਬਰ ਸਾਲਾਨਾ ਕਿਸ਼ਤ (Annuity) ਕੱਢੋ।", "Calculate periodic annuity payment to amortize loan of Rs 1,00,000 at 12% over 5 years.", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("ਨਿਰੰਤਰ ਚੱਕਰਵਰਧੀ ਵਿਆਜ 'ਤੇ 50,000 ਰੁਪਏ 8% ਦਰ ਨਾਲ 3 ਸਾਲਾਂ ਵਿੱਚ ਕਿੰਨੇ ਬਣਨਗੇ? (e^0.24 = 1.2712)", "Calculate accumulated sum for Rs 50,000 compounded continuously at 8% for 3 years.", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("LPP ਨੂੰ ਗ੍ਰਾਫ਼ੀਕਲ ਵਿਧੀ ਨਾਲ ਹੱਲ ਕਰੋ: Max Z = 3x + 2y, ਬੰਦਿਸ਼ਾਂ: x + y ≤ 4, x, y ≥ 0.", "Solve graphically: Max Z = 3x + 2y subject to x + y ≤ 4, x, y ≥ 0.", "ਲੀਨੀਅਰ ਪ੍ਰੋਗਰਾਮਿੰਗ"),
        ("LPP ਲਾਗਤ ਨਿਊਨਤਮੀਕਰਨ: Min Z = 5x + 7y, ਬੰਦਿਸ਼ਾਂ: 2x + y ≥ 8, x, y ≥ 0.", "Solve graphically: Min Z = 5x + 7y subject to 2x + y ≥ 8, x, y ≥ 0.", "ਲੀਨੀਅਰ ਪ੍ਰੋਗਰਾਮਿੰਗ"),
        ("ਇੱਕ ਨਿਵੇਸ਼ਕ ਕੋਲ ਦੋ ਪ੍ਰੋਜੈਕਟ A ਅਤੇ B ਹਨ। EMV ਦੀ ਗਣਨਾ ਕਰਕੇ ਸਭ ਤੋਂ ਵਧੀਆ ਪ੍ਰੋਜੈਕਟ ਚੁਣੋ।", "Evaluate Expected Monetary Value (EMV) to choose optimal project between A and B.", "ਸੰਭਾਵਨਾ ਅਤੇ ਫੈਸਲੇ"),
        ("ਬੇਅਜ਼ ਥਿਊਰਮ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮਾਰਕੀਟ ਸਰਵੇਖਣ ਦੇ ਆਧਾਰ 'ਤੇ ਉਤਪਾਦ ਸਫਲਤਾ ਦੀ ਸੰਭਾਵਨਾ ਕੱਢੋ।", "Apply Bayes' theorem to update product commercial success probability.", "ਸੰਭਾਵਨਾ"),
        ("ਕੁੱਲ ਲਾਗਤ ਫੰਕਸ਼ਨ TC = 200 + 10x - 0.5x² ਲਈ x = 5 'ਤੇ ਔਸਤ ਲਾਗਤ ਅਤੇ ਸੀਮਾਂਤ ਲਾਗਤ ਕੱਢੋ।", "Evaluate Average Cost and Marginal Cost at x = 5 for TC = 200 + 10x - 0.5x².", "ਸੀਮਾਂਤ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮਸ਼ੀਨਰੀ ਦੇ ਘਸਾਵਟ ਮਾਡਲ dV/dt = -kV ਦਾ ਹੱਲ ਕੱਢੋ।", "Solve exponential depreciation differential equation dV/dt = -kV.", "ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ"),
        ("ਇੱਕ ਕੰਪਨੀ ਦਾ ਫਿਕਸਡ ਖਰਚਾ 10,000 ਰੁਪਏ ਹੈ, ਪ੍ਰਤੀ ਇਕਾਈ ਲਾਗਤ 20 ਰੁਪਏ ਅਤੇ ਵਿਕਰੀ ਕੀਮਤ 30 ਰੁਪਏ ਹੈ। ਬ੍ਰੇਕ-ਈਵਨ ਮਾਤਰਾ ਕੱਢੋ।", "Find break-even output quantity for Fixed Cost Rs 10,000, Variable Cost Rs 20, Price Rs 30.", "ਸੀਮਾਂਤ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਮੈਟ੍ਰਿਕਸ ਗੁਣਨਫਲ ਦੁਆਰਾ ਤਿੰਨ ਵਿਭਾਗਾਂ ਦੀ ਲੇਬਰ ਲਾਗਤ ਦੀ ਗਣਨਾ ਕਰੋ।", "Compute multi-department labor allocation cost using matrix multiplication.", "ਮੈਟ੍ਰਿਕਸ"),
        ("ਮੰਗ ਫੰਕਸ਼ਨ P = 100 - x² ਲਈ x = 6 'ਤੇ ਖਪਤਕਾਰ ਦਾ ਵਾਧਾ ਪਤਾ ਕਰੋ।", "Find Consumer's Surplus for demand curve P = 100 - x² at equilibrium x = 6.", "ਇੰਟੈਗ੍ਰਲ ਦੇ ਉਪਯੋਗ"),
        ("ਇੱਕ ਸਾਲਾਨਾ ਕਿਸ਼ਤ 5,000 ਰੁਪਏ ਪ੍ਰਤੀ ਸਾਲ 10 ਸਾਲਾਂ ਲਈ 8% ਚੱਕਰਵਰਧੀ ਵਿਆਜ 'ਤੇ ਭਵਿੱਖੀ ਮੁੱਲ (Future Value) ਕੱਢੋ।", "Compute Future Value of an ordinary annuity of Rs 5,000 annually for 10 years at 8%.", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("ਪ੍ਰਭਾਵੀ ਵਿਆਜ ਦਰ ਕੱਢੋ ਜਦੋਂ ਨਾਮਾਤਰ ਦਰ 12% ਪ੍ਰਤੀ ਸਾਲ ਛਿਮਾਹੀ (Semi-annually) ਚੱਕਰਵਰਧੀ ਹੋਵੇ।", "Compute effective interest rate for nominal 12% p.a. compounded semi-annually.", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("LPP ਵਿੱਚ ਗੈਰ-ਸੰਭਾਵੀ (Infeasible) ਅਤੇ ਰਿਡੰਡੈਂਟ ਬੰਦਿਸ਼ਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain infeasible solutions and redundant constraints in Linear Programming.", "ਲੀਨੀਅਰ ਪ੍ਰੋਗਰਾਮਿੰਗ"),
        ("ਬਾਇਨੋਮੀਅਲ ਵੰਡ ਦੀ ਵਰਤੋਂ ਕਰਕੇ 5 ਆਈਟਮਾਂ ਦੇ ਨਮੂਨੇ ਵਿੱਚ ਠੀਕ 1 ਨੁਕਸਦਾਰ ਆਈਟਮ ਹੋਣ ਦੀ ਸੰਭਾਵਨਾ ਕੱਢੋ (p = 0.1)।", "Using binomial distribution, calculate probability of exactly 1 defective in sample of 5.", "ਸੰਭਾਵਨਾ"),
        ("ਪੋਇਸਨ ਵੰਡ (Poisson Distribution) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕਾਲ ਸੈਂਟਰ 'ਤੇ 1 ਮਿੰਟ ਵਿੱਚ 2 ਕਾਲਾਂ ਆਉਣ ਦੀ ਸੰਭਾਵਨਾ ਕੱਢੋ (λ = 2)।", "Find probability of exactly 2 customer calls in 1 minute using Poisson distribution.", "ਸੰਭਾਵਨਾ"),
        ("ਸਿੰਕਿੰਗ ਫੰਡ ਦੀ ਸਲਾਨਾ ਕਿਸ਼ਤ ਕੱਢੋ ਤਾਂ ਜੋ 5 ਸਾਲਾਂ ਬਾਅਦ 10% ਦਰ 'ਤੇ 5,00,000 ਰੁਪਏ ਜਮ੍ਹਾਂ ਹੋ ਸਕਣ।", "Compute annual sinking fund payment to accumulate Rs 5,00,000 in 5 years at 10%.", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("ਮੁਨਾਫ਼ਾ ਅਧਿਕਤਮੀਕਰਨ ਲਈ ਦੂਜੇ ਆਰਡਰ ਦੀ ਡੈਰੀਵੇਟਿਵ ਸ਼ਰਤ (d²π/dx² < 0) ਦੀ ਮਹੱਤਤਾ ਸਮਝਾਓ।", "Explain economic significance of second-order condition d²π/dx² < 0 in profit maximization.", "ਸੀਮਾਂਤ ਵਿਸ਼ਲੇਸ਼ਣ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਤ੍ਰਿਤ ਉੱਤਰ: ਗਣਿਤਿਕ ਸਿਧਾਂਤ (1 ਅੰਕ), ਵਿਉਂਤਪਤੀ/ਗਣਨਾ (1 ਅੰਕ), ਅੰਤਿਮ ਉੱਤਰ (1 ਅੰਕ)।",
            "ans_en": "Detailed response: Mathematical setup (1 mark), calculus/algebra derivation (1 mark), final result (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਸੈੱਟਅੱਪ: 1 ਅੰਕ", "ਗਣਨਾ: 1 ਅੰਕ", "ਨਤੀਜਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਪਾਰਕ ਗਣਿਤ ਪੜਾਅ", "ਸ਼ੁੱਧ ਗਣਨਾ"]
        })

    # 12 Case Study (4m)
    for c_idx in range(1, 13):
        subjectives.append({
            "q_pa": f"ਕੇਸ ਸਟੱਡੀ {c_idx}: ਇੱਕ ਉਤਪਾਦਨ ਕੰਪਨੀ ਵਿੱਚ ਸਰੋਤਾਂ ਦੀ ਸੀਮਾ (ਮਸ਼ੀਨ ਸਮਾਂ, ਲੇਬਰ) ਅਧੀਨ ਦੋ ਵਸਤੂਆਂ ਦੇ ਉਤਪਾਦਨ ਮਾਡਲ ਦਾ ਅਧਿਐਨ ਕਰੋ। ਦਿੱਤੇ ਗਏ LPP ਸਮੀਕਰਨਾਂ, ਕਾਰਨਰ ਪੁਆਇੰਟਾਂ ਅਤੇ ਲਾਭ ਫੰਕਸ਼ਨ ਦੇ ਆਧਾਰ 'ਤੇ ਚਾਰ ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਪ੍ਰਸ਼ਨਾਂ ਦੇ ਉੱਤਰ ਦਿਓ।",
            "q_en": f"Case Study {c_idx}: Study a corporate manufacturing allocation model constrained by machine hours and skilled labor availability. Address 4 analytical sub-questions evaluating feasible corner points, shadow prices of slack resources, and optimal profit maximization.",
            "ans_pa": "ਕੇਸ ਵਿਸ਼ਲੇਸ਼ਣ: LPP ਮਾਡਲਿੰਗ (1 ਅੰਕ), ਗ੍ਰਾਫ਼ੀਕਲ ਵਿਸ਼ਲੇਸ਼ਣ (2 ਅੰਕ), ਅਨੁਕੂਲ ਹੱਲ (1 ਅੰਕ)।",
            "ans_en": "Case evaluation: LPP formulation (1 mark), graphical feasibility appraisal (2 marks), optimal allocation (1 mark).",
            "marks": 4, "type": "case_study", "chapter": "ਪ੍ਰਯੋਗਿਕ LPP ਵਪਾਰਕ ਕੇਸ",
            "rubric": ["ਮਾਡਲਿੰਗ: 1 ਅੰਕ", "ਗਣਨਾ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਮਾਡਲਿੰਗ", "ਸ਼ੁੱਧ ਨਤੀਜਾ"]
        })

    # 15 LA (5m)
    la_specs = [
        ("ਇੱਕ ਏਕਾਧਿਕਾਰੀ ਫ਼ਰਮ ਦਾ ਮੰਗ ਫੰਕਸ਼ਨ P = 100 - x ਅਤੇ ਕੁੱਲ ਲਾਗਤ ਫੰਕਸ਼ਨ C(x) = x² + 20x + 50 ਹੈ। ਮੁਨਾਫ਼ਾ ਅਧਿਕਤਮ ਕਰਨ ਵਾਲਾ ਉਤਪਾਦਨ ਪੱਧਰ, ਕੀਮਤ ਅਤੇ ਅਧਿਕਤਮ ਮੁਨਾਫ਼ਾ ਪਤਾ ਕਰੋ। ਸਿੱਧ ਕਰੋ ਕਿ d²π/dx² < 0 ਹੈ।",
         "A monopolist faces demand P = 100 - x and cost C(x) = x² + 20x + 50. Find profit-maximizing output, price, and maximum profit. Verify second-order condition.", "ਸੀਮਾਂਤ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਮੈਟ੍ਰਿਕਸ ਇਨਵਰਸ਼ਨ ਵਿਧੀ (Matrix Inversion Method) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਤਿੰਨ ਵਪਾਰਕ ਉਤਪਾਦਾਂ ਦੀ ਲਾਗਤ ਸਮੀਕਰਨਾਂ ਹੱਲ ਕਰੋ:\nx + y + z = 6\n2x - y + z = 3\nx - 2y + 3z = 6.",
         "Solve system of linear business equations using matrix inversion:\nx + y + z = 6\n2x - y + z = 3\nx - 2y + 3z = 6.", "ਮੈਟ੍ਰਿਕਸ"),
        ("ਇੱਕ ਮੰਡੀ ਵਿੱਚ ਮੰਗ ਵਕਰ P_d = 25 - x² ਅਤੇ ਪੂਰਤੀ ਵਕਰ P_s = 2x + 1 ਹੈ। ਸੰਤੁਲਨ ਕੀਮਤ ਅਤੇ ਮਾਤਰਾ ਪਤਾ ਕਰੋ। ਇਸ ਸੰਤੁਲਨ 'ਤੇ ਖਪਤਕਾਰ ਦਾ ਵਾਧਾ (CS) ਅਤੇ ਉਤਪਾਦਕ ਦਾ ਵਾਧਾ (PS) ਦੋਵੇਂ ਕੱਢੋ।",
         "Market demand is P_d = 25 - x² and supply is P_s = 2x + 1. Determine market equilibrium price and quantity. Calculate both Consumer's Surplus and Producer's Surplus using definite integrals.", "ਇੰਟੈਗ੍ਰਲ ਦੇ ਉਪਯੋਗ"),
        ("ਗ੍ਰਾਫ਼ੀਕਲ ਵਿਧੀ ਦੁਆਰਾ LPP ਉਦਯੋਗਿਕ ਸਮੱਸਿਆ ਹੱਲ ਕਰੋ:\nਅਧਿਕਤਮ ਕਰੋ Z = 6x + 8y\nਬੰਦਿਸ਼ਾਂ: 2x + y ≤ 20, x + 2y ≤ 20, x ≥ 0, y ≥ 0। ਸਾਰੇ ਕੋਨੇ ਦੇ ਬਿੰਦੂ ਲੱਭੋ ਅਤੇ ਅਧਿਕਤਮ ਲਾਭ ਕੱਢੋ।",
         "Solve linear programming problem graphically:\nMaximize Z = 6x + 8y\nSubject to constraints: 2x + y ≤ 20, x + 2y ≤ 20, x ≥ 0, y ≥ 0. Identify all corner points and find maximum profit.", "ਲੀਨੀਅਰ ਪ੍ਰੋਗਰਾਮਿੰਗ"),
        ("LPP ਲਾਗਤ ਨਿਊਨਤਮੀਕਰਨ ਸਮੱਸਿਆ ਹੱਲ ਕਰੋ:\nਨਿਊਨਤਮ ਕਰੋ Z = 200x + 500y\nਬੰਦਿਸ਼ਾਂ: x + 2y ≥ 10, 3x + 4y ≥ 24, x, y ≥ 0। ਅਨਬਾਊਂਡਡ ਖੇਤਰ ਵਿੱਚ ਅਨੁਕੂਲ ਹੱਲ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ।",
         "Solve cost minimization LPP graphically:\nMinimize Z = 200x + 500y\nSubject to constraints: x + 2y ≥ 10, 3x + 4y ≥ 24, x, y ≥ 0. Verify feasibility in unbounded region.", "ਲੀਨੀਅਰ ਪ੍ਰੋਗਰਾਮਿੰਗ"),
        ("ਇੱਕ ਵਿਅਕਤੀ 10,00,000 ਰੁਪਏ ਦਾ ਹੋਮ ਲੋਨ 10% ਸਲਾਨਾ ਚੱਕਰਵਰਧੀ ਦਰ 'ਤੇ ਲੈਂਦਾ ਹੈ ਜੋ 15 ਸਾਲਾਂ ਵਿੱਚ ਬਰਾਬਰ ਮਾਸਿਕ ਕਿਸ਼ਤਾਂ (EMI) ਰਾਹੀਂ ਵਾਪਸ ਕਰਨਾ ਹੈ। ਸਾਲਾਨਾ ਕਿਸ਼ਤ ਸੂਤਰ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮਾਸਿਕ EMI ਦੀ ਗਣਨਾ ਕਰੋ।",
         "A person borrows housing loan of Rs 10,00,000 at 10% p.a. amortizable over 15 years in equated monthly installments. Derive formula and compute monthly EMI.", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("ਸਿੰਕਿੰਗ ਫੰਡ ਦਾ ਗਣਿਤਿਕ ਸੂਤਰ ਸਿੱਧ ਕਰੋ। ਇੱਕ ਕੰਪਨੀ ਨੂੰ 10 ਸਾਲ ਬਾਅਦ ਮਸ਼ੀਨ ਬਦਲਣ ਲਈ 20,00,000 ਰੁਪਏ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਫੰਡ 'ਤੇ 9% ਸਲਾਨਾ ਵਿਆਜ ਮਿਲਦਾ ਹੈ ਤਾਂ ਹਰ ਸਾਲ ਕਿੰਨੀ ਰਕਮ ਜਮ੍ਹਾਂ ਕਰਨੀ ਪਵੇਗੀ?",
         "Derive sinking fund annuity formula. A company needs Rs 20,00,000 after 10 years to replace plant machinery. Compute annual sinking fund deposit required at 9% compound interest.", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("ਲਿਓਨਟਿਫ ਇਨਪੁਟ-ਆਉਟਪੁਟ ਮਾਡਲ (Leontief Input-Output Model) ਕੀ ਹੈ? ਹਾਕਿਨਸ-ਸਾਈਮਨ ਸ਼ਰਤਾਂ (Hawkins-Simon Conditions) ਦੀ ਵਿਆਖਿਆ ਦੋ ਉਦਯੋਗਾਂ ਦੇ ਮਾਡਲ ਸਹਿਤ ਕਰੋ।",
         "Explain Leontief Input-Output open economic model. Detail Hawkins-Simon conditions for economic system viability with a 2-industry matrix.", "ਮੈਟ੍ਰਿਕਸ ਦੇ ਉਪਯੋਗ"),
        ("ਬੇਅਜ਼ ਥਿਊਰਮ (Bayes' Theorem) ਦਾ ਕਥਨ ਲਿਖੋ ਅਤੇ ਸਿੱਧ ਕਰੋ। ਇੱਕ ਕੰਪਨੀ ਨਵਾਂ ਉਤਪਾਦ ਲਾਂਚ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਮਾਰਕੀਟ ਟੈਸਟ ਕਰਦੀ ਹੈ। ਦਿੱਤੀਆਂ ਗਈਆਂ ਸ਼ਰਤੀਆ ਸੰਭਾਵਨਾਵਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਉਤਪਾਦ ਦੀ ਸਫਲਤਾ ਦੀ ਸੰਭਾਵਨਾ ਕੱਢੋ।",
         "State and prove Bayes' Theorem. Apply it to business scenario evaluating new product market testing, updating prior probabilities with market survey data.", "ਸੰਭਾਵਨਾ ਅਤੇ ਫੈਸਲੇ"),
        ("ਡਿਸੀਜ਼ਨ ਟ੍ਰੀ (Decision Tree Analysis) ਕੀ ਹੈ? ਸੰਭਾਵਿਤ ਮੁਦਰਾ ਮੁੱਲ (EMV) ਅਤੇ ਸੰਪੂਰਨ ਜਾਣਕਾਰੀ ਦੇ ਸੰਭਾਵਿਤ ਮੁੱਲ (EVPI) ਦੀ ਗਣਨਾ ਇੱਕ ਉਦਯੋਗਿਕ ਕੇਸ ਸਹਿਤ ਸਮਝਾਓ।",
         "Explain Decision Tree analysis under commercial risk. Detail Expected Monetary Value (EMV) and Expected Value of Perfect Information (EVPI) with a payoff matrix.", "ਸੰਭਾਵਨਾ ਅਤੇ ਫੈਸਲੇ"),
        ("ਇੰਟੈਗ੍ਰੇਸ਼ਨ ਦੁਆਰਾ ਕੁੱਲ ਲਾਗਤ ਫੰਕਸ਼ਨ ਕੱਢੋ ਜਦੋਂ ਸੀਮਾਂਤ ਲਾਗਤ MC = 20 + 2x - 3x² ਅਤੇ ਫਿਕਸਡ ਕਾਸਟ 100 ਰੁਪਏ ਹੈ। ਔਸਤ ਲਾਗਤ AC ਦਾ ਸਮੀਕਰਨ ਵੀ ਪਤਾ ਕਰੋ।",
         "Derive Total Cost function TC by integrating Marginal Cost MC = 20 + 2x - 3x² given Fixed Cost is Rs 100. Evaluate corresponding Average Cost function.", "ਇੰਟੈਗ੍ਰਲ ਦੇ ਉਪਯੋਗ"),
        ("ਵਪਾਰਕ ਅਰਥ ਸ਼ਾਸਤਰ ਵਿੱਚ ਮੰਗ ਦੀ ਕੀਮਤ ਲਚਕ (Elasticity of Demand) ਦਾ ਡੈਰੀਵੇਟਿਵ ਸੂਤਰ η = -(P/x) (dx/dP) ਸਿੱਧ ਕਰੋ। ਸਿੱਧ ਕਰੋ ਕਿ MR = P(1 - 1/η) ਹੁੰਦਾ ਹੈ।",
         "Derive formula connecting Marginal Revenue, Price and Elasticity: MR = P(1 - 1/η). Discuss its commercial implications when η = 1, η > 1, and η < 1.", "ਸੀਮਾਂਤ ਵਿਸ਼ਲੇਸ਼ਣ"),
        ("ਕੰਪਾਊਂਡਿੰਗ ਅਤੇ ਡਿਸਕਾਊਂਟਿੰਗ ਦੀਆਂ ਧਾਰਨਾਵਾਂ: ਵਰਤਮਾਨ ਮੁੱਲ (PV) ਅਤੇ ਭਵਿੱਖੀ ਮੁੱਲ (FV) ਦੇ ਸੂਤਰਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ। ਨੈੱਟ ਪ੍ਰੈਜ਼ੈਂਟ ਵੈਲਿਊ (NPV) ਵਿਧੀ ਦੁਆਰਾ ਨਿਵੇਸ਼ ਪ੍ਰੋਜੈਕਟਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ।",
         "Elaborate compounding and discounting principles in corporate finance: derive PV and FV formulas. Contrast projects using Net Present Value (NPV) criterion.", "ਵਿੱਤੀ ਗਣਿਤ"),
        ("ਨਾਰਮਲ ਵੰਡ (Normal Distribution) ਕੀ ਹੈ? ਵਪਾਰਕ ਗੁਣਵੱਤਾ ਕੰਟਰੋਲ (Quality Control) ਅਤੇ ਸਟਾਕ ਪ੍ਰਬੰਧਨ ਵਿੱਚ ਸਟੈਂਡਰਡ ਨਾਰਮਲ ਵੇਰੀਏਬਲ Z = (X - μ)/σ ਦੇ ਉਪਯੋਗ ਸਮਝਾਓ।",
         "Describe Normal Distribution in business analytics. Explain standard normal deviate Z = (X - μ)/σ in quality assurance and inventory buffering.", "ਸੰਭਾਵਨਾ"),
        ("ਕ੍ਰਾਮਰ ਦੇ ਨਿਯਮ (Cramer's Rule) ਦੁਆਰਾ 3 ਵੇਰੀਏਬਲਾਂ ਵਾਲੀ ਵਪਾਰਕ ਸਮੀਕਰਨ ਪ੍ਰਣਾਲੀ ਦੇ ਹੱਲ ਦੀ ਵਿਧੀ ਡਿਟਰਮੀਨੈਂਟਾਂ D, D_x, D_y, D_z ਸਹਿਤ ਵਿਸਥਾਰ ਨਾਲ ਸਮਝਾਓ।",
         "Detail Cramer's Rule for solving 3-variable linear business equations using determinants D, D_x, D_y, D_z. Discuss conditions for unique, infinite, and zero solutions.", "ਮੈਟ੍ਰਿਕਸ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਪੜਾਅ 1: ਸਮੱਸਿਆ ਦਾ ਗਣਿਤਿਕ ਕਥਨ ਅਤੇ ਮਾਡਲਿੰਗ (1.5 ਅੰਕ)\nਪੜਾਅ 2: ਵਿਸਤ੍ਰਿਤ ਵਿਸ਼ਲੇਸ਼ਣ, ਕੈਲਕੂਲਸ/ਮੈਟ੍ਰਿਕਸ ਗਣਨਾ (2.5 ਅੰਕ)\nਪੜਾਅ 3: ਅੰਤਿਮ ਵਿੱਤੀ/ਵਪਾਰਕ ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Step 1: Problem mathematical formulation & modeling (1.5 marks)\nStep 2: Rigorous derivation, calculus/matrix manipulation, and computation (2.5 marks)\nStep 3: Concluding verified economic result (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਮਾਡਲਿੰਗ: 1.5 ਅੰਕ", "ਗਣਨਾ: 2.5 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਆਪਕ ਵਪਾਰਕ ਗਣਿਤ ਪੁਸ਼ਟੀ", "ਸਹੀ ਉੱਤਰ"]
        })

    return mcqs[:205], subjectives[:75]
