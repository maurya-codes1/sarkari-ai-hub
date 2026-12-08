# -*- coding: utf-8 -*-
"""
PSEB Class 10 Mathematics (ਗਣਿਤ)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic NCERT / PSEB Class 10 syllabus.
"""

import math
import random
from helpers import shuffle_bilingual_pa_en

def get_math_c10_questions():
    rng = random.Random("pseb_c10_math_seed")
    mcqs = []
    
    # 1. Real Numbers (ਵਾਸਤਵਿਕ ਸੰਖਿਆਵਾਂ) - 20 Qs
    ch1_pa = "ਅਧਿਆਇ 1: ਵਾਸਤਵਿਕ ਸੰਖਿਆਵਾਂ (Real Numbers)"
    ch1_en = "Chapter 1: Real Numbers"
    hcf_pairs = [
        (12, 18), (15, 25), (18, 24), (20, 30), (24, 36),
        (28, 42), (32, 48), (35, 50), (40, 60), (45, 75),
        (14, 21), (16, 28), (22, 33), (27, 45), (36, 54)
    ]
    for a, b in hcf_pairs:
        g = math.gcd(a, b)
        l = (a * b) // g
        prod = a * b
        q_pa = f"ਜੇਕਰ ਦੋ ਧਨਾਤਮਕ ਪੂਰਨ ਅੰਕਾਂ {a} ਅਤੇ {b} ਦਾ ਮ.ਸ.ਵ. (HCF) = {g} ਹੈ, ਤਾਂ ਉਹਨਾਂ ਦਾ ਲ.ਸ.ਵ. (LCM) ਕੀ ਹੋਵੇਗਾ?"
        opts_pa = [f"{l}", f"{l + g}", f"{prod}", f"{max(a, b)}"]
        exp_pa = f"ਸੂਤਰ: HCF(a, b) × LCM(a, b) = a × b ⇒ {g} × LCM = {a} × {b} = {prod} ⇒ LCM = {prod}/{g} = {l}."
        
        q_en = f"If the HCF of two positive integers {a} and {b} is {g}, then what is their LCM?"
        opts_en = [f"{l}", f"{l + g}", f"{prod}", f"{max(a, b)}"]
        exp_en = f"Formula: HCF(a, b) × LCM(a, b) = a × b ⇒ {g} × LCM = {a} × {b} = {prod} ⇒ LCM = {prod}/{g} = {l}."
        
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((content, letter, corr_idx, ch1_pa, "HCF and LCM Fundamental Theorem of Arithmetic"))

    for p, sym in [(2, "√2"), (3, "√3"), (5, "√5"), (7, "√7"), (11, "√11")]:
        q_pa = f"ਹੇਠ ਲਿਖਿਆਂ ਵਿੱਚੋਂ ਕਿਹੜੀ ਸੰਖਿਆ ਇੱਕ ਅਪਰਿਮੇਯ ਸੰਖਿਆ (Irrational Number) ਹੈ?"
        opts_pa = [f"{sym}", f"√{p*p}", f"{p}/{p+1}", f"0.{p}{p}"]
        exp_pa = f"{sym} ਇੱਕ ਅਭਾਜ ਸੰਖਿਆ ਦਾ ਵਰਗਮੂਲ ਹੈ, ਇਸ ਲਈ ਇਹ ਅਪਰਿਮੇਯ ਸੰਖਿਆ ਹੈ।"
        
        q_en = f"Which of the following numbers is an irrational number?"
        opts_en = [f"{sym}", f"√{p*p}", f"{p}/{p+1}", f"0.{p}{p}"]
        exp_en = f"{sym} is the square root of a prime number, hence it is irrational."
        
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((content, letter, corr_idx, ch1_pa, "Irrational Numbers"))

    # 2. Polynomials (ਬਹੁਪਦ) - 20 Qs
    ch2_pa = "ਅਧਿਆਇ 2: ਬਹੁਪਦ (Polynomials)"
    ch2_en = "Chapter 2: Polynomials"
    roots_list = [
        (2, 3), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5), (1, 6), (2, 7), (3, 7), (4, 7),
        (-2, 5), (-3, 4), (-1, 6), (-4, 5), (-2, 7), (5, 6), (2, 9), (3, 8), (4, 9), (5, 8)
    ]
    for r1, r2 in roots_list:
        s = r1 + r2
        p = r1 * r2
        b_str = f"- {s}x" if s >= 0 else f"+ {abs(s)}x"
        c_str = f"+ {p}" if p >= 0 else f"- {abs(p)}"
        poly = f"x² {b_str} {c_str}"
        q_pa = f"ਦੋ-ਘਾਤੀ ਬਹੁਪਦ p(x) = {poly} ਦੇ ਸਿਫ਼ਰਾਂ ਦਾ ਜੋੜ (α + β) ਅਤੇ ਗੁਣਨਫਲ (αβ) ਕ੍ਰਮਵਾਰ ਕੀ ਹਨ?"
        opts_pa = [f"ਜੋੜ = {s}, ਗੁਣਨਫਲ = {p}", f"ਜੋੜ = {-s}, ਗੁਣਨਫਲ = {p}", f"ਜੋੜ = {p}, ਗੁਣਨਫਲ = {s}", f"ਜੋੜ = {s}, ਗੁਣਨਫਲ = {-p}"]
        exp_pa = f"ਬਹੁਪਦ ax² + bx + c ਵਿੱਚ ਸਿਫ਼ਰਾਂ ਦਾ ਜੋੜ α+β = -b/a = {s} ਅਤੇ ਗੁਣਨਫਲ αβ = c/a = {p}।"
        
        q_en = f"What are the sum (α + β) and product (αβ) of zeroes of the quadratic polynomial p(x) = {poly} respectively?"
        opts_en = [f"Sum = {s}, Product = {p}", f"Sum = {-s}, Product = {p}", f"Sum = {p}, Product = {s}", f"Sum = {s}, Product = {-p}"]
        exp_en = f"In polynomial ax² + bx + c, sum of zeroes α+β = -b/a = {s} and product αβ = c/a = {p}."
        
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((content, letter, corr_idx, ch2_pa, "Zeroes of Quadratic Polynomials"))

    # 3. Linear Equations (ਦੋ ਚਲਾਂ ਵਿੱਚ ਰੇਖੀ ਸਮੀਕਰਨ ਜੋੜੇ) - 20 Qs
    ch3_pa = "ਅਧਿਆਇ 3: ਦੋ ਚਲਾਂ ਵਿੱਚ ਰੇਖੀ ਸਮੀਕਰਨ ਜੋੜੇ (Linear Equations)"
    ch3_en = "Chapter 3: Pair of Linear Equations in Two Variables"
    xy_pairs = [
        (3, 2), (4, 1), (5, 2), (5, 3), (6, 2), (6, 4), (7, 3), (8, 2),
        (8, 5), (9, 4), (10, 3), (11, 4), (12, 5), (7, 5), (9, 2),
        (4, 3), (5, 4), (7, 2), (8, 3), (9, 5)
    ]
    for x, y in xy_pairs:
        s_val = x + y
        d_val = x - y
        q_pa = f"ਰੇਖੀ ਸਮੀਕਰਨ ਜੋੜੇ x + y = {s_val} ਅਤੇ x - y = {d_val} ਦਾ ਵਿਲੱਖਣ ਹੱਲ (x, y) ਕੀ ਹੈ?"
        opts_pa = [f"x = {x}, y = {y}", f"x = {y}, y = {x}", f"x = {x+1}, y = {y-1}", f"x = {s_val}, y = {d_val}"]
        exp_pa = f"ਸਮੀਕਰਨਾਂ ਨੂੰ ਜੋੜਨ 'ਤੇ: 2x = {s_val + d_val} ⇒ x = {x}, ਅਤੇ y = {s_val} - {x} = {y}।"
        
        q_en = f"What is the unique solution (x, y) for the pair of linear equations x + y = {s_val} and x - y = {d_val}?"
        opts_en = [f"x = {x}, y = {y}", f"x = {y}, y = {x}", f"x = {x+1}, y = {y-1}", f"x = {s_val}, y = {d_val}"]
        exp_en = f"Adding the two equations: 2x = {s_val + d_val} ⇒ x = {x}, and y = {s_val} - {x} = {y}."
        
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((content, letter, corr_idx, ch3_pa, "Solving Linear Systems"))

    # 4. Quadratic Equations (ਦੋ-ਘਾਤੀ ਸਮੀਕਰਣ) - 20 Qs
    ch4_pa = "ਅਧਿਆਇ 4: ਦੋ-ਘਾਤੀ ਸਮੀਕਰਣ (Quadratic Equations)"
    disc_data = [
        (1, -5, 6), (1, -6, 9), (1, 2, 5), (2, -4, 2), (1, -7, 10),
        (1, -4, 4), (2, -5, 2), (3, -5, 2), (1, -8, 16), (2, -3, 5),
        (1, -9, 20), (1, 6, 9), (1, -3, -4), (1, -10, 25), (2, 5, 2),
        (3, -6, 3), (1, -4, 5), (2, -7, 3), (1, -6, 8), (1, 4, 4)
    ]
    for a, b, c in disc_data:
        D = b*b - 4*a*c
        if D > 0:
            nature_pa = "ਦੋ ਵੱਖ-ਵੱਖ ਵਾਸਤਵਿਕ ਮੂਲ"
            nature_en = "Two distinct real roots"
        elif D == 0:
            nature_pa = "ਦੋ ਬਰਾਬਰ ਵਾਸਤਵਿਕ ਮੂਲ"
            nature_en = "Two equal real roots"
        else:
            nature_pa = "ਕੋਈ ਵਾਸਤਵਿਕ ਮੂਲ ਨਹੀਂ"
            nature_en = "No real roots"
            
        b_str = f"+ {b}x" if b >= 0 else f"- {abs(b)}x"
        c_str = f"+ {c}" if c >= 0 else f"- {abs(c)}"
        eq_str = f"{a if a > 1 else ''}x² {b_str} {c_str} = 0"
        
        q_pa = f"ਦੋ-ਘਾਤੀ ਸਮੀਕਰਣ {eq_str} ਦੇ ਡਿਸਕ੍ਰਿਮੀਨੈਂਟ (D) ਦਾ ਮੁੱਲ {D} ਹੈ। ਇਸਦੇ ਮੂਲਾਂ ਦੀ ਪ੍ਰਕਿਰਤੀ ਕੀ ਹੋਵੇਗੀ?"
        opts_pa = [nature_pa, "ਸਿਰਫ਼ ਕਾਲਪਨਿਕ ਅਤੇ ਅਸਮਾਨ ਮੂਲ", "ਅਣਗਿਣਤ ਮੂਲ", "ਤਿੰਨ ਵਾਸਤਵਿਕ ਮੂਲ"]
        exp_pa = f"D = b² - 4ac = {D}। ਜਦੋਂ D > 0 ਹੋਵੇ ਤਾਂ ਵੱਖ-ਵੱਖ ਵਾਸਤਵਿਕ ਮੂਲ, D = 0 ਹੋਵੇ ਤਾਂ ਬਰਾਬਰ ਮੂਲ, ਅਤੇ D < 0 ਹੋਵੇ ਤਾਂ ਕੋਈ ਵਾਸਤਵਿਕ ਮੂਲ ਨਹੀਂ ਹੁੰਦੇ।"
        
        q_en = f"For the quadratic equation {eq_str}, the discriminant D is {D}. What is the nature of its roots?"
        opts_en = [nature_en, "Only imaginary and unequal roots", "Infinitely many roots", "Three real roots"]
        exp_en = f"D = b² - 4ac = {D}. If D > 0, roots are real and distinct; if D = 0, real and equal; if D < 0, no real roots."
        
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((content, letter, corr_idx, ch4_pa, "Nature of Roots & Discriminant"))

    # 5. Arithmetic Progressions (ਅੰਕਗਣਿਤਕ ਲੜੀਆਂ - AP) - 20 Qs
    ch5_pa = "ਅਧਿਆਇ 5: ਅੰਕਗਣਿਤਕ ਲੜੀਆਂ (Arithmetic Progressions)"
    ap_data = [
        (2, 3, 10), (3, 4, 12), (5, 5, 10), (7, 3, 15), (10, 5, 8),
        (1, 2, 20), (4, 3, 11), (6, 4, 10), (8, 2, 14), (12, 6, 7),
        (5, 2, 16), (3, 5, 9), (7, 4, 12), (9, 3, 10), (2, 7, 8),
        (4, 5, 12), (1, 3, 15), (6, 3, 11), (10, 2, 12), (15, 5, 6)
    ]
    for a, d, n in ap_data:
        an = a + (n - 1) * d
        q_pa = f"ਇੱਕ A.P. ਦਾ ਪਹਿਲਾ ਪਦ a = {a} ਅਤੇ ਸਾਂਝਾ ਅੰਤਰ d = {d} ਹੈ। ਇਸ ਲੜੀ ਦਾ {n}ਵਾਂ ਪਦ (a_{n}) ਕੀ ਹੋਵੇਗਾ?"
        opts_pa = [f"{an}", f"{an + d}", f"{an - d}", f"{a * n}"]
        exp_pa = f"ਸੂਤਰ: a_n = a + (n - 1)d = {a} + ({n} - 1)×{d} = {a} + {n-1}×{d} = {an}।"
        
        q_en = f"In an A.P., first term a = {a} and common difference d = {d}. What is its {n}th term (a_{n})?"
        opts_en = [f"{an}", f"{an + d}", f"{an - d}", f"{a * n}"]
        exp_en = f"Formula: a_n = a + (n - 1)d = {a} + ({n} - 1)×{d} = {a} + {n-1}×{d} = {an}."
        
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((content, letter, corr_idx, ch5_pa, "nth Term of an AP"))

    # 6. Triangles (ਤ੍ਰਿਭੁਜ) - 20 Qs
    ch6_pa = "ਅਧਿਆਇ 6: ਤ੍ਰਿਭੁਜ (Triangles)"
    tri_ratios = [
        (2, 3), (3, 4), (4, 5), (1, 2), (3, 5), (5, 6), (2, 5), (3, 7), (4, 7), (5, 8),
        (2, 7), (1, 3), (3, 8), (4, 9), (5, 7), (6, 7), (1, 4), (2, 9), (7, 8), (7, 9)
    ]
    for s1, s2 in tri_ratios:
        a_ratio = f"{s1*s1}:{s2*s2}"
        q_pa = f"ਜੇਕਰ ਦੋ ਸਮਰੂਪ ਤ੍ਰਿਭੁਜਾਂ ਦੀਆਂ ਸੰਗਤ ਭੁਜਾਵਾਂ ਦਾ ਅਨੁਪਾਤ {s1}:{s2} ਹੈ, ਤਾਂ ਉਹਨਾਂ ਦੇ ਖੇਤਰਫਲਾਂ ਦਾ ਅਨੁਪਾਤ ਕੀ ਹੋਵੇਗਾ?"
        opts_pa = [f"{a_ratio}", f"{s1}:{s2}", f"{s1*2}:{s2*2}", f"{s1*s1*s1}:{s2*s2*s2}"]
        exp_pa = f"ਨਿਯਮ: ਸਮਰੂਪ ਤ੍ਰਿਭੁਜਾਂ ਦੇ ਖੇਤਰਫਲਾਂ ਦਾ ਅਨੁਪਾਤ ਸੰਗਤ ਭੁਜਾਵਾਂ ਦੇ ਵਰਗਾਂ ਦੇ ਅਨੁਪਾਤ ਦੇ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ ({s1}²:{s2}² = {a_ratio})।"
        
        q_en = f"If the ratio of corresponding sides of two similar triangles is {s1}:{s2}, what is the ratio of their areas?"
        opts_en = [f"{a_ratio}", f"{s1}:{s2}", f"{s1*2}:{s2*2}", f"{s1*s1*s1}:{s2*s2*s2}"]
        exp_en = f"Theorem: The ratio of the areas of two similar triangles is equal to the ratio of the squares of their corresponding sides ({s1}²:{s2}² = {a_ratio})."
        
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((content, letter, corr_idx, ch6_pa, "Areas of Similar Triangles Theorem"))

    # 7. Coordinate Geometry (ਨਿਰਦੇਸ਼ ਅੰਕ ਜਿਓਮੈਟਰੀ) - 20 Qs
    ch7_pa = "ਅਧਿਆਇ 7: ਨਿਰਦੇਸ਼ ਅੰਕ ਜਿਓਮੈਟਰੀ (Coordinate Geometry)"
    dist_pairs = [
        (0, 0, 3, 4, 5), (0, 0, 6, 8, 10), (1, 2, 4, 6, 5), (2, 3, 5, 7, 5),
        (0, 0, 5, 12, 13), (1, 1, 4, 5, 5), (2, 1, 8, 9, 10), (0, 0, 8, 15, 17),
        (3, 4, 6, 8, 5), (1, 3, 4, 7, 5), (2, 4, 5, 8, 5), (0, 0, 7, 24, 25),
        (4, 2, 7, 6, 5), (2, 2, 5, 6, 5), (1, 5, 4, 9, 5), (0, 0, 9, 12, 15),
        (3, 1, 6, 5, 5), (5, 2, 8, 6, 5), (1, 4, 4, 8, 5), (0, 0, 12, 16, 20)
    ]
    for x1, y1, x2, y2, d in dist_pairs:
        q_pa = f"ਬਿੰਦੂਆਂ ({x1}, {y1}) ਅਤੇ ({x2}, {y2}) ਵਿਚਕਾਰ ਦੂਰੀ ਕਿੰਨੀ ਹੈ?"
        opts_pa = [f"{d} ਇਕਾਈਆਂ", f"{d+2} ਇਕਾਈਆਂ", f"{d-1} ਇਕਾਈਆਂ", f"{d*2} ਇਕਾਈਆਂ"]
        exp_pa = f"ਦੂਰੀ ਸੂਤਰ: d = √[(x₂ - x₁)² + (y₂ - y₁)²] = √[({x2} - {x1})² + ({y2} - {y1})²] = {d} ਇਕਾਈਆਂ।"
        
        q_en = f"What is the distance between the points ({x1}, {y1}) and ({x2}, {y2})?"
        opts_en = [f"{d} units", f"{d+2} units", f"{d-1} units", f"{d*2} units"]
        exp_en = f"Distance formula: d = √[(x₂ - x₁)² + (y₂ - y₁)²] = √[({x2} - {x1})² + ({y2} - {y1})²] = {d} units."
        
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((content, letter, corr_idx, ch7_pa, "Distance Formula"))

    # 8. Introduction to Trigonometry (ਤ੍ਰਿਕੋਣਮਿਤੀ) - 20 Qs
    ch8_pa = "ਅਧਿਆਇ 8: ਤ੍ਰਿਕੋਣਮਿਤੀ ਦੀ ਜਾਣ-ਪਛਾਣ (Introduction to Trigonometry)"
    trig_values = [
        ("sin 30°", "1/2", ["1/2", "√3/2", "1/√2", "1"]),
        ("cos 60°", "1/2", ["1/2", "√3/2", "0", "1/√2"]),
        ("tan 45°", "1", ["1", "0", "√3", "1/√3"]),
        ("sin 60°", "√3/2", ["√3/2", "1/2", "1/√2", "√3"]),
        ("cos 30°", "√3/2", ["√3/2", "1/2", "1", "1/√3"]),
        ("tan 30°", "1/√3", ["1/√3", "√3", "1", "1/2"]),
        ("tan 60°", "√3", ["√3", "1/√3", "1", "2"]),
        ("sin 45°", "1/√2", ["1/√2", "1/2", "√3/2", "1"]),
        ("cos 45°", "1/√2", ["1/√2", "1/2", "√3/2", "0"]),
        ("sin² θ + cos² θ", "1", ["1", "0", "2", "tan² θ"]),
        ("1 + tan² θ", "sec² θ", ["sec² θ", "cosec² θ", "cot² θ", "cos² θ"]),
        ("1 + cot² θ", "cosec² θ", ["cosec² θ", "sec² θ", "tan² θ", "sin² θ"]),
        ("sec² θ - tan² θ", "1", ["1", "0", "-1", "2"]),
        ("cosec² θ - cot² θ", "1", ["1", "0", "-1", "2"]),
        ("sin 90°", "1", ["1", "0", "1/2", "ਅਨੰਤ"]),
        ("cos 0°", "1", ["1", "0", "1/2", "-1"]),
        ("tan 0°", "0", ["0", "1", "1/√3", "ਅਣਪਰਿਭਾਸ਼ਿਤ"]),
        ("cos 90°", "0", ["0", "1", "1/2", "ਅਣਪਰਿਭਾਸ਼ਿਤ"]),
        ("sin 0°", "0", ["0", "1", "1/2", "-1"]),
        ("sin θ / cos θ", "tan θ", ["tan θ", "cot θ", "sec θ", "cosec θ"])
    ]
    for expr, ans_val, opts in trig_values:
        q_pa = f"ਤ੍ਰਿਕੋਣਮਿਤੀ ਅਨੁਪਾਤ {expr} ਦਾ ਮੁੱਲ ਕੀ ਹੈ?"
        exp_pa = f"ਮਿਆਰੀ ਤ੍ਰਿਕੋਣਮਿਤੀ ਸਾਰਣੀ ਅਤੇ ਤਤਸਮਕ ਅਨੁਸਾਰ: {expr} = {ans_val}।"
        
        q_en = f"What is the value of trigonometric expression {expr}?"
        exp_en = f"According to standard trigonometric ratios and identities: {expr} = {ans_val}."
        
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts, exp_pa, q_en, opts, exp_en, 0)
        mcqs.append((content, letter, corr_idx, ch8_pa, "Trigonometric Ratios & Identities"))

    # 9. Circles & Areas (ਚੱਕਰ ਅਤੇ ਚੱਕਰਾਂ ਨਾਲ ਸੰਬੰਧਿਤ ਖੇਤਰਫਲ) - 25 Qs
    ch9_pa = "ਅਧਿਆਇ 9: ਚੱਕਰ ਅਤੇ ਖੇਤਰਫਲ (Circles & Areas Related to Circles)"
    r_list = [7, 14, 21, 28, 35, 7, 14, 21, 28, 35, 7, 14, 21, 28, 35, 7, 14, 21, 28, 35, 7, 14, 21, 28, 35]
    for idx, r in enumerate(r_list):
        if idx % 2 == 0:
            c = 2 * (22 // 7) * r
            q_pa = f"ਇੱਕ ਚੱਕਰ ਦਾ ਅਰਧ-ਵਿਆਸ r = {r} cm ਹੈ। ਇਸਦਾ ਘੇਰਾ (Circumference) ਕੀ ਹੋਵੇਗਾ? (π = 22/7 ਲਵੋ)"
            opts_pa = [f"{c} cm", f"{c + 14} cm", f"{c * 2} cm", f"{c // 2} cm"]
            exp_pa = f"ਘੇਰਾ C = 2πr = 2 × (22/7) × {r} = {c} cm।"
            
            q_en = f"The radius of a circle is r = {r} cm. What is its circumference? (Take π = 22/7)"
            opts_en = [f"{c} cm", f"{c + 14} cm", f"{c * 2} cm", f"{c // 2} cm"]
            exp_en = f"Circumference C = 2πr = 2 × (22/7) × {r} = {c} cm."
        else:
            area = (22 * r * r) // 7
            q_pa = f"ਇੱਕ ਚੱਕਰ ਦਾ ਅਰਧ-ਵਿਆਸ r = {r} cm ਹੈ। ਇਸਦਾ ਖੇਤਰਫਲ ਕੀ ਹੋਵੇਗਾ? (π = 22/7 ਲਵੋ)"
            opts_pa = [f"{area} cm²", f"{area + 44} cm²", f"{area * 2} cm²", f"{area // 2} cm²"]
            exp_pa = f"ਖੇਤਰਫਲ A = πr² = (22/7) × {r}² = {area} cm²।"
            
            q_en = f"The radius of a circle is r = {r} cm. What is its area? (Take π = 22/7)"
            opts_en = [f"{area} cm²", f"{area + 44} cm²", f"{area * 2} cm²", f"{area // 2} cm²"]
            exp_en = f"Area A = πr² = (22/7) × {r}² = {area} cm²."
            
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((content, letter, corr_idx, ch9_pa, "Circumference and Area of Circles"))

    # 10. Surface Areas and Volumes (ਸਤ੍ਹਾ ਦਾ ਖੇਤਰਫਲ ਅਤੇ ਆਇਤਨ) - 20 Qs
    ch10_pa = "ਅਧਿਆਇ 10: ਸਤ੍ਹਾ ਦਾ ਖੇਤਰਫਲ ਅਤੇ ਆਇਤਨ (Surface Areas and Volumes)"
    cube_sides = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12]
    for s in cube_sides:
        vol = s ** 3
        sa = 6 * (s ** 2)
        q_pa = f"ਇੱਕ ਘਣ (Cube) ਦੀ ਹਰੇਕ ਭੁਜਾ a = {s} cm ਹੈ। ਇਸਦਾ ਆਇਤਨ (Volume) ਅਤੇ ਕੁੱਲ ਸਤ੍ਹਾ ਦਾ ਖੇਤਰਫਲ (Total Surface Area) ਕ੍ਰਮਵਾਰ ਕੀ ਹਨ?"
        opts_pa = [f"{vol} cm³, {sa} cm²", f"{sa} cm³, {vol} cm²", f"{vol*2} cm³, {sa} cm²", f"{vol} cm³, {sa*2} cm²"]
        exp_pa = f"ਘਣ ਦਾ ਆਇਤਨ V = a³ = {s}³ = {vol} cm³ ਅਤੇ ਕੁੱਲ ਸਤ੍ਹਾ ਦਾ ਖੇਤਰਫਲ TSA = 6a² = 6×{s}² = {sa} cm²।"
        
        q_en = f"Each side of a cube is a = {s} cm. What are its volume and total surface area respectively?"
        opts_en = [f"{vol} cm³, {sa} cm²", f"{sa} cm³, {vol} cm²", f"{vol*2} cm³, {sa} cm²", f"{vol} cm³, {sa*2} cm²"]
        exp_en = f"Volume V = a³ = {s}³ = {vol} cm³ and TSA = 6a² = 6×{s}² = {sa} cm²."
        
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((content, letter, corr_idx, ch10_pa, "Volume and Surface Area of Solids"))

    # 11. Statistics & Probability (ਅੰਕੜਾ ਵਿਗਿਆਨ ਅਤੇ ਸੰਭਾਵਨਾ) - 20 Qs (Total = 205 MCQs)
    ch11_pa = "ਅਧਿਆਇ 11: ਅੰਕੜਾ ਵਿਗਿਆਨ ਅਤੇ ਸੰਭਾਵਨਾ (Statistics & Probability)"
    prob_cases = [
        ("ਇੱਕ ਪਾਸਾ (Dice) ਸੁੱਟਣ 'ਤੇ ਇੱਕ ਜਿਸਤ ਸੰਖਿਆ (Even number)", "1/2", ["1/2", "1/6", "1/3", "2/3"]),
        ("ਇੱਕ ਪਾਸਾ ਸੁੱਟਣ 'ਤੇ ਇੱਕ ਅਭਾਜ ਸੰਖਿਆ (Prime number)", "1/2", ["1/2", "1/3", "1/6", "5/6"]),
        ("ਇੱਕ ਪਾਸਾ ਸੁੱਟਣ 'ਤੇ 4 ਤੋਂ ਵੱਡੀ ਸੰਖਿਆ", "1/3", ["1/3", "1/2", "1/6", "2/3"]),
        ("ਇੱਕ ਸਿੱਕਾ ਉਛਾਲਣ 'ਤੇ ਚਿੱਤ (Head) ਆਉਣ ਦੀ ਸੰਭਾਵਨਾ", "1/2", ["1/2", "1/4", "1", "0"]),
        ("ਇੱਕ ਸਿੱਕਾ ਉਛਾਲਣ 'ਤੇ ਪੱਟ (Tail) ਆਉਣ ਦੀ ਸੰਭਾਵਨਾ", "1/2", ["1/2", "1/4", "1", "0"]),
        ("ਤਾਸ਼ ਦੇ 52 ਪੱਤਿਆਂ ਵਿੱਚੋਂ ਇੱਕ ਹੁਕਮ ਦਾ ਪੱਤਾ (Spade)", "1/4", ["1/4", "1/13", "1/2", "1/52"]),
        ("ਤਾਸ਼ ਦੇ 52 ਪੱਤਿਆਂ ਵਿੱਚੋਂ ਇੱਕ ਯੱਕਾ (Ace)", "1/13", ["1/13", "1/4", "1/52", "4/13"]),
        ("ਤਾਸ਼ ਦੇ 52 ਪੱਤਿਆਂ ਵਿੱਚੋਂ ਇੱਕ ਲਾਲ ਰੰਗ ਦਾ ਪੱਤਾ", "1/2", ["1/2", "1/4", "1/13", "26/52"]),
        ("ਇੱਕ ਨਿਸ਼ਚਿਤ ਘਟਨਾ (Sure Event) ਦੀ ਸੰਭਾਵਨਾ", "1", ["1", "0", "0.5", "ਅਣਪਰਿਭਾਸ਼ਿਤ"]),
        ("ਇੱਕ ਅਸੰਭਵ ਘਟਨਾ (Impossible Event) ਦੀ ਸੰਭਾਵਨਾ", "0", ["0", "1", "0.5", "-1"]),
        ("ਜੇਕਰ P(E) = 0.05 ਹੈ, ਤਾਂ P(not E) ਕੀ ਹੋਵੇਗਾ?", "0.95", ["0.95", "0.05", "1.05", "0.5"]),
        ("ਜੇਕਰ P(E) = 0.65 ਹੈ, ਤਾਂ P(not E) ਕੀ ਹੋਵੇਗਾ?", "0.35", ["0.35", "0.65", "0.5", "1"]),
        ("ਜੇਕਰ P(E) = 0.20 ਹੈ, ਤਾਂ P(not E) ਕੀ ਹੋਵੇਗਾ?", "0.80", ["0.80", "0.20", "0.5", "1.2"]),
        ("ਕਿਸੇ ਘਟਨਾ ਦੀ ਸੰਭਾਵਨਾ ਹਮੇਸ਼ਾ ਕਿਸ ਦੇ ਵਿਚਕਾਰ ਹੁੰਦੀ ਹੈ?", "0 ਅਤੇ 1 ਦੇ ਵਿਚਕਾਰ", ["0 ਅਤੇ 1 ਦੇ ਵਿਚਕਾਰ", "-1 ਅਤੇ 1 ਦੇ ਵਿਚਕਾਰ", "1 ਅਤੇ 100 ਦੇ ਵਿਚਕਾਰ", "ਕੋਈ ਸੀਮਾ ਨਹੀਂ"]),
        ("ਇੱਕ ਪਾਸਾ ਸੁੱਟਣ 'ਤੇ 7 ਆਉਣ ਦੀ ਸੰਭਾਵਨਾ ਕੀ ਹੈ?", "0", ["0", "1/6", "1", "7/6"]),
        ("ਇੱਕ ਥੈਲੇ ਵਿੱਚ 3 ਲਾਲ ਅਤੇ 5 ਕਾਲੀਆਂ ਗੇਂਦਾਂ ਹਨ। ਲਾਲ ਗੇਂਦ ਨਿਕਲਣ ਦੀ ਸੰਭਾਵਨਾ", "3/8", ["3/8", "5/8", "3/5", "1/8"]),
        ("ਇੱਕ ਥੈਲੇ ਵਿੱਚ 4 ਚਿੱਟੀਆਂ ਅਤੇ 6 ਨੀਲੀਆਂ ਗੇਂਦਾਂ ਹਨ। ਨੀਲੀ ਗੇਂਦ ਨਿਕਲਣ ਦੀ ਸੰਭਾਵਨਾ", "3/5", ["3/5", "2/5", "4/10", "1/2"]),
        ("ਬਹੁਲਕ (Mode), ਮੱਧਮਾਨ (Mean) ਅਤੇ ਮੱਧਕਾ (Median) ਵਿੱਚ ਅਨੁਭਵੀ ਸੰਬੰਧ", "Mode = 3 Median - 2 Mean", ["Mode = 3 Median - 2 Mean", "Mode = 2 Median - 3 Mean", "Mean = 3 Median - 2 Mode", "Median = 3 Mode - 2 Mean"]),
        ("ਵਰਗੀਕ੍ਰਿਤ ਅੰਕੜਿਆਂ ਦਾ ਮੱਧਮਾਨ ਕੱਢਣ ਦਾ ਸੂਤਰ", "x̄ = Σfᵢxᵢ / Σfᵢ", ["x̄ = Σfᵢxᵢ / Σfᵢ", "x̄ = Σfᵢ / Σxᵢ", "x̄ = Σxᵢ / N", "x̄ = Σfᵢxᵢ² / Σfᵢ"]),
        ("ਪਹਿਲੀਆਂ 5 ਕੁਦਰਤੀ ਸੰਖਿਆਵਾਂ ਦਾ ਮੱਧਮਾਨ", "3", ["3", "2.5", "4", "5"])
    ]
    for q_stmt, ans_val, opts in prob_cases:
        q_pa = f"ਪ੍ਰਸ਼ਨ: {q_stmt} ਕੀ ਹੋਵੇਗੀ?"
        exp_pa = f"ਸੰਭਾਵਨਾ ਸੂਤਰ ਅਨੁਸਾਰ: P(E) = ਅਨੁਕੂਲ ਨਤੀਜਿਆਂ ਦੀ ਗਿਣਤੀ / ਕੁੱਲ ਸੰਭਵ ਨਤੀਜੇ = {ans_val}।"
        
        q_en = f"Question: What is the value/probability of {q_stmt}?"
        exp_en = f"According to probability definition: P(E) = Number of favourable outcomes / Total outcomes = {ans_val}."
        
        content, corr_idx, letter = shuffle_bilingual_pa_en(rng, q_pa, opts, exp_pa, q_en, opts, exp_en, 0)
        mcqs.append((content, letter, corr_idx, ch11_pa, "Probability & Empirical Formula"))

    # Subjectives (75 Qs)
    # 24 VSA (2 marks), 24 SA (3 marks), 12 Case (4 marks), 15 LA (5 marks)
    subjectives = []
    
    # 24 VSA (2 marks)
    vsa_specs = [
        ("ਅੰਕਗਣਿਤ ਦੀ ਮੂਲ ਪ੍ਰਮੇਯ (Fundamental Theorem of Arithmetic) ਦਾ ਕਥਨ ਲਿਖੋ।", "State the Fundamental Theorem of Arithmetic.", ch1_pa),
        ("ਸਿੱਧ ਕਰੋ ਕਿ 3 + 2√5 ਇੱਕ ਅਪਰਿਮੇਯ ਸੰਖਿਆ ਹੈ।", "Prove that 3 + 2√5 is an irrational number.", ch1_pa),
        ("ਇੱਕ ਦੋ-ਘਾਤੀ ਬਹੁਪਦ ਪਤਾ ਕਰੋ ਜਿਸਦੇ ਸਿਫ਼ਰਾਂ ਦਾ ਜੋੜ 4 ਅਤੇ ਗੁਣਨਫਲ 1 ਹੋਵੇ।", "Find a quadratic polynomial whose sum and product of zeroes are 4 and 1 respectively.", ch2_pa),
        ("ਬਹੁਪਦ p(x) = x² - 3 ਦੇ ਸਿਫ਼ਰ ਪਤਾ ਕਰੋ।", "Find the zeroes of the polynomial p(x) = x² - 3.", ch2_pa),
        ("ਜਾਂਚ ਕਰੋ ਕਿ ਕੀ x(x + 1) + 8 = (x + 2)(x - 2) ਇੱਕ ਦੋ-ਘਾਤੀ ਸਮੀਕਰਣ ਹੈ।", "Check whether x(x + 1) + 8 = (x + 2)(x - 2) is a quadratic equation.", ch4_pa),
        ("ਦੋ-ਘਾਤੀ ਸਮੀਕਰਣ 2x² - 4x + 3 = 0 ਦਾ ਡਿਸਕ੍ਰਿਮੀਨੈਂਟ ਪਤਾ ਕਰੋ।", "Find the discriminant of the quadratic equation 2x² - 4x + 3 = 0.", ch4_pa),
        ("A.P. 2, 7, 12, ... ਦਾ 10ਵਾਂ ਪਦ ਪਤਾ ਕਰੋ।", "Find the 10th term of the A.P. 2, 7, 12, ...", ch5_pa),
        ("A.P. 21, 18, 15, ... ਦਾ ਕਿਹੜਾ ਪਦ -81 ਹੈ?", "Which term of the A.P. 21, 18, 15, ... is -81?", ch5_pa),
        ("ਬੇਸਿਕ ਪ੍ਰਪੋਰਸ਼ਨੈਲਿਟੀ ਪ੍ਰਮੇਯ (ਥੇਲਜ਼ ਪ੍ਰਮੇਯ) ਦਾ ਕਥਨ ਲਿਖੋ।", "State Basic Proportionality Theorem (Thales Theorem).", ch6_pa),
        ("ਦੋ ਸਮਰੂਪ ਤ੍ਰਿਭੁਜਾਂ ਦੀ ਸਮਰੂਪਤਾ ਦੀ ਕਸੌਟੀ AAA ਸਪੱਸ਼ਟ ਕਰੋ।", "Explain AAA similarity criterion for two similar triangles.", ch6_pa),
        ("ਬਿੰਦੂਆਂ (2, 3) ਅਤੇ (4, 1) ਵਿਚਕਾਰਲੀ ਦੂਰੀ ਪਤਾ ਕਰੋ।", "Find the distance between points (2, 3) and (4, 1).", ch7_pa),
        ("ਬਿੰਦੂਆਂ (4, -3) ਅਤੇ (8, 5) ਨੂੰ ਮਿਲਾਉਣ ਵਾਲੇ ਰੇਖਾਖੰਡ ਦੇ ਮੱਧ-ਬਿੰਦੂ ਦੇ ਨਿਰਦੇਸ਼ ਅੰਕ ਪਤਾ ਕਰੋ।", "Find the midpoint of the line segment joining (4, -3) and (8, 5).", ch7_pa),
        ("ਮੁੱਲ ਪਤਾ ਕਰੋ: 2 tan² 45° + cos² 30° - sin² 60°।", "Evaluate: 2 tan² 45° + cos² 30° - sin² 60°.", ch8_pa),
        ("ਜੇਕਰ sin A = 3/4 ਹੈ, ਤਾਂ cos A ਅਤੇ tan A ਦਾ ਮੁੱਲ ਪਤਾ ਕਰੋ।", "If sin A = 3/4, calculate cos A and tan A.", ch8_pa),
        ("ਸਿੱਧ ਕਰੋ ਕਿ sec A (1 - sin A)(sec A + tan A) = 1।", "Prove that sec A (1 - sin A)(sec A + tan A) = 1.", ch8_pa),
        ("ਇੱਕ ਬਿੰਦੂ Q ਤੋਂ ਇੱਕ ਚੱਕਰ 'ਤੇ ਸਪਰਸ਼ ਰੇਖਾ ਦੀ ਲੰਬਾਈ 24 cm ਅਤੇ Q ਦੀ ਕੇਂਦਰ ਤੋਂ ਦੂਰੀ 25 cm ਹੈ। ਅਰਧ-ਵਿਆਸ ਪਤਾ ਕਰੋ।", "The length of tangent from point Q to circle is 24 cm and distance from centre is 25 cm. Find radius.", ch9_pa),
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਚੱਕਰ ਦੇ ਕਿਸੇ ਬਿੰਦੂ 'ਤੇ ਸਪਰਸ਼ ਰੇਖਾ ਸਪਰਸ਼ ਬਿੰਦੂ ਤੋਂ ਜਾਣ ਵਾਲੇ ਅਰਧ-ਵਿਆਸ 'ਤੇ ਲੰਬ ਹੁੰਦੀ ਹੈ।", "Prove that the tangent at any point of a circle is perpendicular to the radius through the point of contact.", ch9_pa),
        ("6 cm ਅਰਧ-ਵਿਆਸ ਵਾਲੇ ਇੱਕ ਚੱਕਰ ਦੇ ਇੱਕ ਅਰਧ-ਵਿਆਸੀ ਖੰਡ (Sector) ਦਾ ਖੇਤਰਫਲ ਪਤਾ ਕਰੋ, ਜਿਸਦਾ ਕੋਣ 60° ਹੈ।", "Find the area of a sector of a circle with radius 6 cm if angle of sector is 60°.", ch9_pa),
        ("ਇੱਕ ਚੱਕਰ ਦੇ ਚੌਥਾਈ ਹਿੱਸੇ (Quadrant) ਦਾ ਖੇਤਰਫਲ ਪਤਾ ਕਰੋ ਜਿਸਦਾ ਘੇਰਾ 22 cm ਹੈ।", "Find the area of a quadrant of a circle whose circumference is 22 cm.", ch9_pa),
        ("ਦੋ ਘਣ ਜਿਨ੍ਹਾਂ ਵਿੱਚੋਂ ਹਰੇਕ ਦਾ ਆਇਤਨ 64 cm³ ਹੈ, ਦੇ ਸਿਰਿਆਂ ਨੂੰ ਮਿਲਾ ਕੇ ਇੱਕ ਘਣਾਵ ਬਣਾਇਆ ਗਿਆ ਹੈ। ਇਸਦਾ ਸਤ੍ਹਾ ਖੇਤਰਫਲ ਪਤਾ ਕਰੋ।", "Two cubes each of volume 64 cm³ are joined end to end. Find surface area of resulting cuboid.", ch10_pa),
        ("ਜੇਕਰ P(E) = 0.05 ਹੈ, ਤਾਂ 'E ਨਹੀਂ' ਦੀ ਸੰਭਾਵਨਾ ਕੀ ਹੈ?", "If P(E) = 0.05, what is the probability of 'not E'?", ch11_pa),
        ("ਇੱਕ ਚੰਗੀ ਤਰ੍ਹਾਂ ਫੈਂਟੀ ਗਈ 52 ਪੱਤਿਆਂ ਦੀ ਤਾਸ਼ ਵਿੱਚੋਂ ਇੱਕ ਪੱਤਾ ਕੱਢਿਆ ਜਾਂਦਾ ਹੈ। ਇੱਕ ਬਾਦਸ਼ਾਹ ਮਿਲਣ ਦੀ ਸੰਭਾਵਨਾ ਪਤਾ ਕਰੋ।", "One card is drawn from a well-shuffled deck of 52 cards. Find the probability of getting a king.", ch11_pa),
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਕਿਸੇ ਪ੍ਰਯੋਗ ਦੀਆਂ ਸਾਰੀਆਂ ਮੁੱਢਲੀਆਂ ਘਟਨਾਵਾਂ ਦੀਆਂ ਸੰਭਾਵਨਾਵਾਂ ਦਾ ਜੋੜ 1 ਹੁੰਦਾ ਹੈ।", "Prove that the sum of the probabilities of all the elementary events of an experiment is 1.", ch11_pa),
        ("ਇੱਕ ਥੈਲੇ ਵਿੱਚ 3 ਲਾਲ ਅਤੇ 5 ਕਾਲੀਆਂ ਗੇਂਦਾਂ ਹਨ। ਇੱਕ ਗੇਂਦ ਅਚਾਨਕ ਕੱਢੀ ਜਾਂਦੀ ਹੈ। ਇਸਦੇ ਲਾਲ ਹੋਣ ਦੀ ਸੰਭਾਵਨਾ ਕੀ ਹੈ?", "A bag contains 3 red and 5 black balls. A ball is drawn at random. What is the probability that it is red?", ch11_pa)
    ]
    for q_pa, q_en, ch in vsa_specs:
        ans_pa = f"ਪੜਾਅ 1: ਸੰਬੰਧਿਤ ਸੂਤਰ ਜਾਂ ਪ੍ਰਮੇਯ ਦਾ ਕਥਨ (1 ਅੰਕ)\nਪੜਾਅ 2: ਗਣਿਤਿਕ ਗਣਨਾ ਅਤੇ ਸਹੀ ਉੱਤਰ (1 ਅੰਕ)।"
        ans_en = f"Step 1: Statement of formula / theorem (1 mark)\nStep 2: Mathematical computation and correct answer (1 mark)."
        rubric = ["ਸਿਧਾਂਤ / ਸੂਤਰ: 1 ਅੰਕ", "ਸਹੀ ਹੱਲ ਅਤੇ ਇਕਾਈ: 1 ਅੰਕ"]
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": ans_pa, "ans_en": ans_en,
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": rubric, "keyPoints": ["ਸਹੀ ਸੂਤਰ ਦੀ ਵਰਤੋਂ", "ਪੜਾਅਵਾਰ ਗਣਨਾ"]
        })

    # 24 SA (3 marks)
    sa_specs = [
        ("ਸਿੱਧ ਕਰੋ ਕਿ √5 ਇੱਕ ਅਪਰਿਮੇਯ ਸੰਖਿਆ ਹੈ।", "Prove that √5 is an irrational number.", ch1_pa),
        ("ਯੂਕਲਿਡ ਵੰਡ ਐਲਗੋਰਿਦਮ ਦੀ ਵਰਤੋਂ ਕਰਕੇ 135 ਅਤੇ 225 ਦਾ HCF ਪਤਾ ਕਰੋ।", "Use Euclid's division algorithm to find HCF of 135 and 225.", ch1_pa),
        ("ਬਹੁਪਦ 2x² - 8x + 6 ਦੇ ਸਿਫ਼ਰ ਪਤਾ ਕਰੋ ਅਤੇ ਸਿਫ਼ਰਾਂ ਤੇ ਗੁਣਾਕਾਂ ਵਿਚਕਾਰ ਸੰਬੰਧ ਦੀ ਸੱਚਾਈ ਦੀ ਜਾਂਚ ਕਰੋ।", "Find zeroes of 2x² - 8x + 6 and verify relation between zeroes and coefficients.", ch2_pa),
        ("ਬਹੁਪਦ x³ - 3x² + x + 2 ਨੂੰ ਇੱਕ ਬਹੁਪਦ g(x) ਨਾਲ ਭਾਗ ਕਰਨ 'ਤੇ ਭਾਗਫਲ x - 2 ਅਤੇ ਬਾਕੀ -2x + 4 ਬਚਦਾ ਹੈ। g(x) ਪਤਾ ਕਰੋ।", "On dividing x³ - 3x² + x + 2 by g(x), quotient is x - 2 and remainder is -2x + 4. Find g(x).", ch2_pa),
        ("ਹੱਲ ਕਰੋ: 2x + 3y = 11 ਅਤੇ 2x - 4y = -24 ਅਤੇ m ਦਾ ਉਹ ਮੁੱਲ ਪਤਾ ਕਰੋ ਜਿਸ ਲਈ y = mx + 3 ਹੋਵੇ।", "Solve 2x + 3y = 11 and 2x - 4y = -24 and hence find m for which y = mx + 3.", ch3_pa),
        ("ਦੋ ਸੰਖਿਆਵਾਂ ਦਾ ਅੰਤਰ 26 ਹੈ ਅਤੇ ਇੱਕ ਸੰਖਿਆ ਦੂਜੀ ਸੰਖਿਆ ਤੋਂ ਤਿੰਨ ਗੁਣਾ ਹੈ। ਉਹ ਸੰਖਿਆਵਾਂ ਪਤਾ ਕਰੋ।", "The difference between two numbers is 26 and one number is three times the other. Find them.", ch3_pa),
        ("ਗੁਣਨਖੰਡ ਵਿਧੀ ਰਾਹੀਂ ਸਮੀਕਰਣ √2x² + 7x + 5√2 = 0 ਦੇ ਮੂਲ ਪਤਾ ਕਰੋ।", "Find the roots of √2x² + 7x + 5√2 = 0 by factorisation method.", ch4_pa),
        ("ਇੱਕ ਆਇਤਾਕਾਰ ਖੇਤ ਦਾ ਵਿਕਰਨ ਉਸਦੀ ਛੋਟੀ ਭੁਜਾ ਤੋਂ 60 ਮੀਟਰ ਵੱਧ ਲੰਬਾ ਹੈ। ਜੇਕਰ ਵੱਡੀ ਭੁਜਾ ਛੋਟੀ ਭੁਜਾ ਤੋਂ 30 ਮੀਟਰ ਵੱਧ ਹੋਵੇ, ਤਾਂ ਭੁਜਾਵਾਂ ਪਤਾ ਕਰੋ।", "Diagonal of a rectangular field is 60m more than shorter side. If longer side is 30m more than shorter side, find sides.", ch4_pa),
        ("A.P. 2, 7, 12, ... ਦੇ ਪਹਿਲੇ 10 ਪਦਾਂ ਦਾ ਜੋੜਫਲ ਪਤਾ ਕਰੋ।", "Find the sum of first 10 terms of A.P. 2, 7, 12, ...", ch5_pa),
        ("ਕਿਸੇ A.P. ਦਾ ਤੀਜਾ ਪਦ 5 ਅਤੇ ਸੱਤਵਾਂ ਪਦ 9 ਹੈ। A.P. ਪਤਾ ਕਰੋ।", "Determine the A.P. whose 3rd term is 5 and 7th term is 9.", ch5_pa),
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਜੇਕਰ ਕਿਸੇ ਤ੍ਰਿਭੁਜ ਦੀ ਇੱਕ ਭੁਜਾ ਦੇ ਸਮਾਂਤਰ ਬਾਕੀ ਦੋ ਭੁਜਾਵਾਂ ਨੂੰ ਭਿੰਨ-ਭਿੰਨ ਬਿੰਦੂਆਂ 'ਤੇ ਕੱਟਦੀ ਹੋਈ ਇੱਕ ਰੇਖਾ ਖਿੱਚੀ ਜਾਵੇ, ਤਾਂ ਇਹ ਬਾਕੀ ਦੋ ਭੁਜਾਵਾਂ ਨੂੰ ਇੱਕੋ ਅਨੁਪਾਤ ਵਿੱਚ ਵੰਡਦੀ ਹੈ।", "Prove that if a line is drawn parallel to one side of a triangle intersecting other two sides, it divides them in same ratio.", ch6_pa),
        ("ਤ੍ਰਿਭੁਜ ABC ਵਿੱਚ, DE || BC ਹੈ। ਜੇਕਰ AD = 1.5 cm, DB = 3 cm, AE = 1 cm ਹੋਵੇ, ਤਾਂ EC ਪਤਾ ਕਰੋ।", "In triangle ABC, DE || BC. If AD = 1.5 cm, DB = 3 cm, AE = 1 cm, find EC.", ch6_pa),
        ("x-ਧੁਰੇ 'ਤੇ ਉਹ ਬਿੰਦੂ ਪਤਾ ਕਰੋ ਜੋ (2, -5) ਅਤੇ (-2, 9) ਤੋਂ ਸਮਾਨ ਦੂਰੀ 'ਤੇ ਹੋਵੇ।", "Find the point on x-axis which is equidistant from (2, -5) and (-2, 9).", ch7_pa),
        ("ਉਸ ਬਿੰਦੂ ਦੇ ਨਿਰਦੇਸ਼ ਅੰਕ ਪਤਾ ਕਰੋ ਜੋ ਬਿੰਦੂਆਂ (-1, 7) ਅਤੇ (4, -3) ਨੂੰ ਮਿਲਾਉਣ ਵਾਲੇ ਰੇਖਾਖੰਡ ਨੂੰ 2:3 ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ ਵੰਡਦਾ ਹੈ।", "Find coordinates of point dividing line joining (-1, 7) and (4, -3) in ratio 2:3.", ch7_pa),
        ("ਸਿੱਧ ਕਰੋ ਕਿ: (sin A + cosec A)² + (cos A + sec A)² = 7 + tan² A + cot² A।", "Prove that: (sin A + cosec A)² + (cos A + sec A)² = 7 + tan² A + cot² A.", ch8_pa),
        ("ਸਿੱਧ ਕਰੋ ਕਿ: (cos A / (1 + sin A)) + ((1 + sin A) / cos A) = 2 sec A।", "Prove that: (cos A / (1 + sin A)) + ((1 + sin A) / cos A) = 2 sec A.", ch8_pa),
        ("ਧਰਤੀ 'ਤੇ ਇੱਕ ਬਿੰਦੂ ਤੋਂ ਜੋ ਮੀਨਾਰ ਦੇ ਆਧਾਰ ਤੋਂ 30 ਮੀਟਰ ਦੀ ਦੂਰੀ 'ਤੇ ਹੈ, ਮੀਨਾਰ ਦੇ ਸਿਖਰ ਦਾ ਉੱਚਾਣ ਕੋਣ 30° ਹੈ। ਮੀਨਾਰ ਦੀ ਉਚਾਈ ਪਤਾ ਕਰੋ।", "The angle of elevation of top of tower from a point on ground 30m away from foot of tower is 30°. Find height.", ch8_pa),
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਬਾਹਰੀ ਬਿੰਦੂ ਤੋਂ ਚੱਕਰ 'ਤੇ ਖਿੱਚੀਆਂ ਗਈਆਂ ਸਪਰਸ਼ ਰੇਖਾਵਾਂ ਦੀਆਂ ਲੰਬਾਈਆਂ ਬਰਾਬਰ ਹੁੰਦੀਆਂ ਹਨ।", "Prove that the lengths of tangents drawn from an external point to a circle are equal.", ch9_pa),
        ("ਇੱਕ ਚੱਕਰ ਦੇ ਘੇਰੇ ਅੰਦਰ ਬਣੇ ਚਤੁਰਭੁਜ ABCD ਦੀਆਂ ਆਹਮੋ-ਸਾਹਮਣੀਆਂ ਭੁਜਾਵਾਂ ਦਾ ਜੋੜ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ (AB + CD = AD + BC), ਸਿੱਧ ਕਰੋ।", "A quadrilateral ABCD is drawn to circumscribe a circle. Prove that AB + CD = AD + BC.", ch9_pa),
        ("ਇੱਕ ਛਤਰੀ ਵਿੱਚ 8 ਤਾਰਾਂ ਹਨ ਜੋ ਬਰਾਬਰ ਦੂਰੀ 'ਤੇ ਲੱਗੀਆਂ ਹਨ। ਛਤਰੀ ਨੂੰ 45 cm ਅਰਧ-ਵਿਆਸ ਵਾਲਾ ਇੱਕ ਸਮਤਲ ਚੱਕਰ ਮੰਨਦੇ ਹੋਏ, ਦੋ ਲਗਾਤਾਰ ਤਾਰਾਂ ਵਿਚਕਾਰ ਖੇਤਰਫਲ ਪਤਾ ਕਰੋ।", "An umbrella has 8 ribs equally spaced. Assuming it to be flat circle of radius 45cm, find area between two consecutive ribs.", ch9_pa),
        ("ਵਿਆਸ 7 m ਵਾਲਾ 20 m ਡੂੰਘਾ ਇੱਕ ਖੂਹ ਪੁੱਟਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਪੁੱਟਣ ਨਾਲ ਨਿਕਲੀ ਮਿੱਟੀ ਨੂੰ ਬਰਾਬਰ ਫੈਲਾ ਕੇ 22m x 14m ਵਾਲਾ ਇੱਕ ਚਬੂਤਰਾ ਬਣਾਇਆ ਗਿਆ ਹੈ। ਚਬੂਤਰੇ ਦੀ ਉਚਾਈ ਪਤਾ ਕਰੋ।", "A 20m deep well with diameter 7m is dug and earth from digging is spread to form platform 22m x 14m. Find height of platform.", ch10_pa),
        ("ਹੇਠ ਲਿਖੀ ਸਾਰਣੀ ਦਾ ਮੱਧਮਾਨ ਪਤਾ ਕਰੋ (ਵਰਗ ਅੰਤਰਾਲ: 0-10, 10-20, 20-30, 30-40, 40-50; ਬਾਰੰਬਾਰਤਾ: 5, 8, 12, 10, 5)।", "Find the mean of given frequency distribution (Class intervals: 0-10, 10-20, 20-30, 30-40, 40-50; Frequency: 5, 8, 12, 10, 5).", ch11_pa),
        ("ਹੇਠ ਦਿੱਤੀ ਸਾਰਣੀ ਤੋਂ ਬਹੁਲਕ (Mode) ਪਤਾ ਕਰੋ (ਵਰਗ ਅੰਤਰਾਲ: 1-3, 3-5, 5-7, 7-9, 9-11; ਪਰਿਵਾਰਾਂ ਦੀ ਸੰਖਿਆ: 7, 8, 2, 2, 1)।", "Find the mode of the given data (Class intervals: 1-3, 3-5, 5-7, 7-9, 9-11; Number of families: 7, 8, 2, 2, 1).", ch11_pa),
        ("ਦੋ ਪਾਸੇ ਇਕੱਠੇ ਸੁੱਟੇ ਜਾਂਦੇ ਹਨ। ਦੋਵਾਂ ਪਾਸਿਆਂ 'ਤੇ ਆਉਣ ਵਾਲੀਆਂ ਸੰਖਿਆਵਾਂ ਦਾ ਜੋੜ 8 ਹੋਣ ਦੀ ਸੰਭਾਵਨਾ ਪਤਾ ਕਰੋ।", "Two dice are thrown at the same time. Find the probability that the sum of the two numbers appearing is 8.", ch11_pa)
    ]
    for q_pa, q_en, ch in sa_specs:
        ans_pa = f"ਪੜਾਅ 1: ਸਮੱਸਿਆ ਦਾ ਗਣਿਤਿਕ ਨਿਰੂਪਣ ਅਤੇ ਸੂਤਰ (1 ਅੰਕ)\nਪੜਾਅ 2: ਪੜਾਅਵਾਰ ਗਣਨਾ / ਵਿਉਂਤਪਤੀ (1.5 ਅੰਕ)\nਪੜਾਅ 3: ਅੰਤਿਮ ਉੱਤਰ ਅਤੇ ਸ਼ੁੱਧ ਇਕਾਈ (0.5 ਅੰਕ)।"
        ans_en = f"Step 1: Mathematical formulation and formula (1 mark)\nStep 2: Step-by-step derivation / calculation (1.5 marks)\nStep 3: Final answer with correct units (0.5 mark)."
        rubric = ["ਸੂਤਰ ਅਤੇ ਚਿੱਤਰ: 1 ਅੰਕ", "ਗਣਨਾ: 1.5 ਅੰਕ", "ਅੰਤਿਮ ਉੱਤਰ: 0.5 ਅੰਕ"]
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": ans_pa, "ans_en": ans_en,
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": rubric, "keyPoints": ["ਵਿਸਤ੍ਰਿਤ ਪੜਾਅ", "ਸ਼ੁੱਧ ਗਣਨਾ", "ਇਕਾਈਆਂ"]
        })

    # 12 Case Study (4 marks)
    case_specs = [
        ("ਕੇਸ ਸਟੱਡੀ 1: ਖੇਡ ਦਿਵਸ ਦੇ ਮੌਕੇ 'ਤੇ ਸਕੂਲ ਦੇ ਮੈਦਾਨ ਵਿੱਚ ਚੂਨੇ ਨਾਲ 1 ਮੀਟਰ ਦੀ ਦੂਰੀ 'ਤੇ ਸਮਾਂਤਰ ਰੇਖਾਵਾਂ ਖਿੱਚੀਆਂ ਗਈਆਂ ਹਨ। ਨਿਹਾਰਿਕਾ ਦੂਜੀ ਲਾਈਨ ਵਿੱਚ AD ਦਾ 1/4 ਹਿੱਸਾ ਦੌੜਦੀ ਹੈ ਅਤੇ ਪ੍ਰੀਤ ਅੱਠਵੀਂ ਲਾਈਨ ਵਿੱਚ 1/5 ਹਿੱਸਾ ਦੌੜਦੀ ਹੈ। ਦੋਵਾਂ ਵਿਚਕਾਰਲੀ ਦੂਰੀ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਮਿਲਾਉਣ ਵਾਲੇ ਰੇਖਾਖੰਡ ਦਾ ਮੱਧ-ਬਿੰਦੂ ਪਤਾ ਕਰੋ।",
         "Case Study 1: On sports day, parallel lines are drawn at 1m distance on school ground. Niharika runs 1/4th of AD in 2nd line and Preet runs 1/5th in 8th line. Find distance between them and coordinates of midpoint.", ch7_pa),
        ("ਕੇਸ ਸਟੱਡੀ 2: ਇੱਕ ਸਰਕਸ ਦਾ ਕਲਾਕਾਰ 20 ਮੀਟਰ ਲੰਬੀ ਰੱਸੀ 'ਤੇ ਚੜ੍ਹ ਰਿਹਾ ਹੈ ਜੋ ਚੰਗੀ ਤਰ੍ਹਾਂ ਤਣੀ ਹੋਈ ਹੈ ਅਤੇ ਜ਼ਮੀਨ 'ਤੇ ਇੱਕ ਸਿੱਧੇ ਖੰਭੇ ਦੇ ਸਿਖਰ ਨਾਲ ਬੱਝੀ ਹੋਈ ਹੈ। ਜੇਕਰ ਰੱਸੀ ਦਾ ਜ਼ਮੀਨ ਨਾਲ ਕੋਣ 30° ਹੋਵੇ, ਤਾਂ ਖੰਭੇ ਦੀ ਉਚਾਈ ਅਤੇ ਜ਼ਮੀਨ 'ਤੇ ਦੂਰੀ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।",
         "Case Study 2: A circus artist is climbing a 20m long rope tightly stretched and tied from top of vertical pole to ground. If angle made by rope with ground is 30°, evaluate pole height and ground distance.", ch8_pa),
        ("ਕੇਸ ਸਟੱਡੀ 3: ਇੱਕ ਗੋਲਾਕਾਰ ਗਲਾਸ ਦੇ ਭਾਂਡੇ ਦੀ ਗਰਦਨ ਵੇਲਣਾਕਾਰ ਹੈ ਜਿਸਦੀ ਲੰਬਾਈ 8 cm ਅਤੇ ਵਿਆਸ 2 cm ਹੈ; ਜਦੋਂ ਕਿ ਗੋਲਾਕਾਰ ਹਿੱਸੇ ਦਾ ਵਿਆਸ 8.5 cm ਹੈ। ਇਸ ਭਾਂਡੇ ਵਿੱਚ ਭਰੇ ਜਾਣ ਵਾਲੇ ਪਾਣੀ ਦਾ ਆਇਤਨ ਪਤਾ ਕਰੋ ਅਤੇ ਜਾਂਚ ਕਰੋ ਕਿ ਕੀ ਇਹ 345 cm³ ਤੋਂ ਵੱਧ ਹੈ।",
         "Case Study 3: A spherical glass vessel has a cylindrical neck 8cm long, 2cm in diameter; the diameter of spherical part is 8.5cm. Determine volume of water it can hold and verify if it exceeds 345 cm³.", ch10_pa),
        ("ਕੇਸ ਸਟੱਡੀ 4: ਇੱਕ ਕੰਪਨੀ ਵੱਲੋਂ ਬਣਾਈਆਂ ਗਈਆਂ ਕਾਰਾਂ ਦੀ ਬਾਲਣ ਕੁਸ਼ਲਤਾ (Fuel Efficiency) ਦਾ ਅਧਿਐਨ ਕੀਤਾ ਗਿਆ। ਹੇਠ ਦਿੱਤੇ ਅੰਕੜਿਆਂ ਤੋਂ ਮੱਧਕਾ (Median) ਵਰਗ ਅਤੇ ਬਹੁਲਕ (Mode) ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ ਅਤੇ ਫ਼ੈਸਲਾ ਲਓ ਕਿ ਕਿਹੜਾ ਮਾਪਕ ਔਸਤ ਕੁਸ਼ਲਤਾ ਨੂੰ ਬਿਹਤਰ ਦਰਸਾਉਂਦਾ ਹੈ।",
         "Case Study 4: A study on fuel efficiency of cars manufactured by a company was conducted. From given frequency distribution, analyze median class and mode, and interpret which measure best represents average.", ch11_pa),
        ("ਕੇਸ ਸਟੱਡੀ 5: ਇੱਕ ਪਿੰਡ ਵਿੱਚ ਸਿੰਜਾਈ ਲਈ ਨਹਿਰ ਵਿੱਚੋਂ ਪਾਣੀ 6m ਚੌੜੀ ਅਤੇ 1.5m ਡੂੰਘੀ ਨਹਿਰ ਵਿੱਚ 10 km/h ਦੀ ਚਾਲ ਨਾਲ ਵਹਿ ਰਿਹਾ ਹੈ। 30 ਮਿੰਟਾਂ ਵਿੱਚ ਇਹ ਨਹਿਰ ਕਿੰਨੇ ਖੇਤਰਫਲ ਦੀ ਸਿੰਜਾਈ ਕਰੇਗੀ ਜੇਕਰ ਸਿੰਜਾਈ ਲਈ 8 cm ਖੜ੍ਹੇ ਪਾਣੀ ਦੀ ਲੋੜ ਹੋਵੇ?",
         "Case Study 5: Water in a canal 6m wide and 1.5m deep is flowing with speed of 10 km/h. How much area will it irrigate in 30 minutes if 8cm of standing water is needed for irrigation?", ch10_pa),
        ("ਕੇਸ ਸਟੱਡੀ 6: ਇੱਕ ਬਿਲਡਿੰਗ ਦੇ ਸਿਖਰ ਤੋਂ ਇੱਕ ਬਹੁ-ਮੰਜ਼ਿਲਾ ਇਮਾਰਤ ਦੇ ਸਿਖਰ ਅਤੇ ਆਧਾਰ ਦੇ ਨਿਵਾਣ ਕੋਣ ਕ੍ਰਮਵਾਰ 30° ਅਤੇ 45° ਹਨ। ਦੋਵਾਂ ਇਮਾਰਤਾਂ ਵਿਚਕਾਰਲੀ ਦੂਰੀ ਅਤੇ ਬਹੁ-ਮੰਜ਼ਿਲਾ ਇਮਾਰਤ ਦੀ ਉਚਾਈ ਦੀ ਗਣਨਾ ਕਰੋ।",
         "Case Study 6: From top of a building, angles of depression of top and bottom of multi-storeyed building are 30° and 45° respectively. Calculate distance between buildings and height of multi-storeyed building.", ch8_pa),
        ("ਕੇਸ ਸਟੱਡੀ 7: ਇੱਕ ਪਾਰਕ ਵਿੱਚ ਤ੍ਰਿਭੁਜਾਕਾਰ ਘਾਹ ਦਾ ਮੈਦਾਨ ABC ਹੈ ਜਿਸਦੇ ਕੋਨੇ A(1, 1), B(7, 1) ਅਤੇ C(4, 5) ਹਨ। ਇਸ ਤ੍ਰਿਭੁਜ ਦਾ ਖੇਤਰਫਲ ਪਤਾ ਕਰੋ ਅਤੇ ਸਿੱਧ ਕਰੋ ਕਿ ਇਹ ਸਮਦੋਭੁਜੀ ਤ੍ਰਿਭੁਜ ਹੈ।",
         "Case Study 7: A triangular grassy plot ABC in a park has vertices A(1, 1), B(7, 1) and C(4, 5). Find area of triangle and prove whether it is an isosceles triangle.", ch7_pa),
        ("ਕੇਸ ਸਟੱਡੀ 8: ਇੱਕ ਫੈਕਟਰੀ ਵਿੱਚ 50 ਮਜ਼ਦੂਰਾਂ ਦੀ ਰੋਜ਼ਾਨਾ ਆਮਦਨ ਦਰਸਾਈ ਗਈ ਹੈ। ਇਸ ਡੇਟਾ ਦਾ 'ਤੋਂ ਘੱਟ ਕਿਸਮ' ਦਾ ਓਜਾਈਵ (Ogive) ਖਿੱਚਣ ਲਈ ਸੰਚਵੀ ਬਾਰੰਬਾਰਤਾ ਸਾਰਣੀ ਤਿਆਰ ਕਰੋ ਅਤੇ ਮੱਧਕਾ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਓ।",
         "Case Study 8: Daily wages of 50 workers in a factory are recorded. Formulate less-than cumulative frequency table to construct ogive and estimate median wage.", ch11_pa),
        ("ਕੇਸ ਸਟੱਡੀ 9: ਇੱਕ ਸੋਲਰ ਪੈਨਲ ਢਾਂਚੇ ਵਿੱਚ ਲੋਹੇ ਦੀਆਂ ਪਾਈਪਾਂ A.P. ਦੇ ਰੂਪ ਵਿੱਚ ਲਗਾਈਆਂ ਗਈਆਂ ਹਨ। ਸਭ ਤੋਂ ਹੇਠਲੀ ਪਾਈਪ ਦੀ ਲੰਬਾਈ 100 cm ਹੈ ਅਤੇ ਹਰੇਕ ਉੱਪਰਲੀ ਪਾਈਪ 2 cm ਛੋਟੀ ਹੈ। ਜੇਕਰ ਕੁੱਲ 25 ਪਾਈਪਾਂ ਹੋਣ, ਤਾਂ ਸਭ ਤੋਂ ਉੱਪਰਲੀ ਪਾਈਪ ਦੀ ਲੰਬਾਈ ਅਤੇ ਕੁੱਲ ਲੋੜੀਂਦੀ ਪਾਈਪ ਦੀ ਲੰਬਾਈ ਪਤਾ ਕਰੋ।",
         "Case Study 9: In a solar panel frame, iron pipes are arranged in A.P. Lowest pipe is 100cm long and each successive pipe is 2cm shorter. If there are 25 pipes, find length of topmost pipe and total pipe length.", ch5_pa),
        ("ਕੇਸ ਸਟੱਡੀ 10: ਇੱਕ ਖਿਡੌਣਾ ਇੱਕ ਅਰਧ-ਗੋਲੇ 'ਤੇ ਟਿਕੇ ਇੱਕ ਸ਼ੰਕੂ ਦੇ ਆਕਾਰ ਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਦੋਵਾਂ ਦਾ ਅਰਧ-ਵਿਆਸ 3.5 cm ਹੈ। ਖਿਡੌਣੇ ਦੀ ਕੁੱਲ ਉਚਾਈ 15.5 cm ਹੈ। ਖਿਡੌਣੇ ਦੀ ਤਿਰਛੀ ਉਚਾਈ (Slant height) ਅਤੇ ਕੁੱਲ ਸਤ੍ਹਾ ਦਾ ਖੇਤਰਫਲ ਪਤਾ ਕਰੋ।",
         "Case Study 10: A toy is in the form of a cone mounted on a hemisphere with common radius 3.5cm. Total height of toy is 15.5cm. Find slant height of cone and total surface area of toy.", ch10_pa),
        ("ਕੇਸ ਸਟੱਡੀ 11: ਇੱਕ ਹਸਪਤਾਲ ਵਿੱਚ 400 ਮਰੀਜ਼ਾਂ ਦੇ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ ਦਾ ਸਰਵੇਖਣ ਕੀਤਾ ਗਿਆ। ਡੇਟਾ ਤੋਂ ਸੰਭਾਵਨਾ ਦੀ ਗਣਨਾ ਕਰੋ ਕਿ ਚੁਣਿਆ ਗਿਆ ਮਰੀਜ਼ ਹਾਈਪਰਟੈਂਸ਼ਨ (ਹਾਈ ਬੀ.ਪੀ.) ਜਾਂ ਸਾਧਾਰਨ ਬੀ.ਪੀ. ਵਾਲਾ ਹੋਵੇਗਾ।",
         "Case Study 11: A hospital surveyed blood pressure of 400 patients. Calculate empirical probability of a randomly selected patient having hypertension versus normal blood pressure.", ch11_pa),
        ("ਕੇਸ ਸਟੱਡੀ 12: ਇੱਕ ਨਹਿਰ ਦੇ ਕਿਨਾਰੇ ਇੱਕ ਟੀ.ਵੀ. ਟਾਵਰ ਖੜ੍ਹਾ ਹੈ। ਟਾਵਰ ਦੇ ਸਿੱਧੇ ਸਾਹਮਣੇ ਦੂਜੇ ਕਿਨਾਰੇ ਤੋਂ ਸਿਖਰ ਦਾ ਉੱਚਾਣ ਕੋਣ 60° ਹੈ। ਇਸੇ ਬਿੰਦੂ ਤੋਂ 20 ਮੀਟਰ ਦੂਰ ਹਟਣ 'ਤੇ ਉੱਚਾਣ ਕੋਣ 30° ਹੋ ਜਾਂਦਾ ਹੈ। ਟਾਵਰ ਦੀ ਉਚਾਈ ਅਤੇ ਨਹਿਰ ਦੀ ਚੌੜਾਈ ਪਤਾ ਕਰੋ।",
         "Case Study 12: A TV tower stands vertically on bank of canal. From point on other bank, angle of elevation of top is 60°. From another point 20m away, angle of elevation is 30°. Find height of tower and width of canal.", ch8_pa)
    ]
    for q_pa, q_en, ch in case_specs:
        ans_pa = f"ਪੜਾਅ 1: ਕੇਸ ਪ੍ਰਸੰਗ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਅਤੇ ਚਿੱਤਰ/ਮਾਡਲ (1 ਅੰਕ)\nਪੜਾਅ 2: ਭਾਗ (ੳ) ਦਾ ਹੱਲ (1.5 ਅੰਕ)\nਪੜਾਅ 3: ਭਾਗ (ਅ) ਦਾ ਹੱਲ ਅਤੇ ਸਿੱਟਾ (1.5 ਅੰਕ)।"
        ans_en = f"Step 1: Case context analysis and schematic diagram (1 mark)\nStep 2: Sub-problem (a) execution (1.5 marks)\nStep 3: Sub-problem (b) execution and conclusion (1.5 marks)."
        rubric = ["ਪ੍ਰਸੰਗ ਵਿਆਖਿਆ: 1 ਅੰਕ", "ਹਿੱਸਾ (ੳ): 1.5 ਅੰਕ", "ਹਿੱਸਾ (ਅ): 1.5 ਅੰਕ"]
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": ans_pa, "ans_en": ans_en,
            "marks": 4, "type": "case_study", "chapter": ch,
            "rubric": rubric, "keyPoints": ["ਵਿਹਾਰਕ ਉਪਯੋਗ", "ਬਹੁ-ਪੜਾਵੀ ਸਮੱਸਿਆ ਹੱਲ", "ਸਹੀ ਸਿੱਟਾ"]
        })

    # 15 LA (5 marks)
    la_specs = [
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਜੇਕਰ ਕਿਸੇ ਤ੍ਰਿਭੁਜ ਦੀ ਇੱਕ ਭੁਜਾ ਦੇ ਸਮਾਂਤਰ ਬਾਕੀ ਦੋ ਭੁਜਾਵਾਂ ਨੂੰ ਕੱਟਦੀ ਰੇਖਾ ਖਿੱਚੀ ਜਾਵੇ ਤਾਂ ਉਹ ਬਾਕੀ ਦੋ ਭੁਜਾਵਾਂ ਨੂੰ ਇੱਕੋ ਅਨੁਪਾਤ ਵਿੱਚ ਵੰਡਦੀ ਹੈ (ਥੇਲਜ਼ ਪ੍ਰਮੇਯ)। ਇਸਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸਿੱਧ ਕਰੋ ਕਿ ਸਮਲੰਬ ਚਤੁਰਭੁਜ ਦੇ ਵਿਕਰਨ ਇੱਕ-ਦੂਜੇ ਨੂੰ ਸਮਾਨ ਅਨੁਪਾਤ ਵਿੱਚ ਵੰਡਦੇ ਹਨ।",
         "State and prove Basic Proportionality Theorem (Thales Theorem). Using it, prove that diagonals of a trapezium divide each other proportionally.", ch6_pa),
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਇੱਕ ਸਮਕੋਣ ਤ੍ਰਿਭੁਜ ਵਿੱਚ ਕਰਣ ਦਾ ਵਰਗ ਬਾਕੀ ਦੋ ਭੁਜਾਵਾਂ ਦੇ ਵਰਗਾਂ ਦੇ ਜੋੜ ਦੇ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ (ਪਾਈਥਾਗੋਰਸ ਪ੍ਰਮੇਯ)।",
         "State and prove Pythagoras Theorem: in a right triangle, square of hypotenuse is equal to sum of squares of other two sides.", ch6_pa),
        ("ਗ੍ਰਾਫ਼ ਵਿਧੀ ਰਾਹੀਂ ਰੇਖੀ ਸਮੀਕਰਣ ਜੋੜੇ 2x + y = 6 ਅਤੇ 2x - y + 2 = 0 ਦਾ ਹੱਲ ਪਤਾ ਕਰੋ ਅਤੇ ਇਹਨਾਂ ਰੇਖਾਵਾਂ ਅਤੇ x-ਧੁਰੇ ਦੁਆਰਾ ਬਣੇ ਤ੍ਰਿਭੁਜ ਦੇ ਸਿਖਰਾਂ ਦੇ ਨਿਰਦੇਸ਼ ਅੰਕ ਲਿਖੋ ਅਤੇ ਤ੍ਰਿਭੁਜਾਕਾਰ ਖੇਤਰ ਨੂੰ ਰੰਗੋ।",
         "Solve graphically: 2x + y = 6 and 2x - y + 2 = 0. Determine coordinates of vertices of triangle formed by lines and x-axis, and shade triangular region.", ch3_pa),
        ("ਇੱਕ ਮੋਟਰ ਬੋਟ ਜਿਸਦੀ ਸ਼ਾਂਤ ਪਾਣੀ ਵਿੱਚ ਚਾਲ 18 km/h ਹੈ, 24 km ਧਾਰਾ ਦੇ ਉਲਟ ਜਾਣ ਵਿੱਚ, ਉਸੇ ਦੂਰੀ ਨੂੰ ਧਾਰਾ ਦੀ ਦਿਸ਼ਾ ਵਿੱਚ ਜਾਣ ਨਾਲੋਂ 1 ਘੰਟਾ ਵੱਧ ਲੈਂਦੀ ਹੈ। ਧਾਰਾ ਦੀ ਚਾਲ ਪਤਾ ਕਰੋ।",
         "A motor boat whose speed is 18 km/h in still water takes 1 hour more to go 24 km upstream than downstream to same spot. Find speed of stream.", ch4_pa),
        ("ਦੋ ਪਾਣੀ ਦੀਆਂ ਟੂਟੀਆਂ ਇਕੱਠੀਆਂ ਇੱਕ ਹੌਜ਼ ਨੂੰ 9 3/8 ਘੰਟਿਆਂ ਵਿੱਚ ਭਰ ਸਕਦੀਆਂ ਹਨ। ਵੱਡੇ ਵਿਆਸ ਵਾਲੀ ਟੂਟੀ ਹੌਜ਼ ਨੂੰ ਭਰਨ ਲਈ ਛੋਟੇ ਵਿਆਸ ਵਾਲੀ ਟੂਟੀ ਨਾਲੋਂ 10 ਘੰਟੇ ਘੱਟ ਲੈਂਦੀ ਹੈ। ਹਰੇਕ ਟੂਟੀ ਦੁਆਰਾ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਹੌਜ਼ ਨੂੰ ਭਰਨ ਦਾ ਸਮਾਂ ਪਤਾ ਕਰੋ।",
         "Two water taps together can fill a tank in 9 3/8 hours. Tap of larger diameter takes 10 hours less than smaller one to fill tank separately. Find time for each tap.", ch4_pa),
        ("ਜੇਕਰ ਕਿਸੇ A.P. ਦੇ ਪਹਿਲੇ 7 ਪਦਾਂ ਦਾ ਜੋੜ 49 ਹੈ ਅਤੇ ਪਹਿਲੇ 17 ਪਦਾਂ ਦਾ ਜੋੜ 289 ਹੈ, ਤਾਂ ਇਸਦੇ ਪਹਿਲੇ n ਪਦਾਂ ਦਾ ਜੋੜਫਲ ਪਤਾ ਕਰੋ।",
         "If the sum of first 7 terms of an A.P. is 49 and that of 17 terms is 289, find the sum of first n terms.", ch5_pa),
        ("ਸਿੱਧ ਕਰੋ ਕਿ: (sin θ - 2 sin³ θ) / (2 cos³ θ - cos θ) = tan θ, ਅਤੇ 1 + (cot² A / (1 + cosec A)) = cosec A।",
         "Prove the trigonometric identities: (sin θ - 2 sin³ θ) / (2 cos³ θ - cos θ) = tan θ, and 1 + (cot² A / (1 + cosec A)) = cosec A.", ch8_pa),
        ("7 ਮੀਟਰ ਉੱਚੀ ਇਮਾਰਤ ਦੇ ਸਿਖਰ ਤੋਂ ਇੱਕ ਕੇਬਲ ਟਾਵਰ ਦੇ ਸਿਖਰ ਦਾ ਉੱਚਾਣ ਕੋਣ 60° ਹੈ ਅਤੇ ਇਸਦੇ ਪੈਰ ਦਾ ਨਿਵਾਣ ਕੋਣ 45° ਹੈ। ਟਾਵਰ ਦੀ ਉਚਾਈ ਪਤਾ ਕਰੋ।",
         "From top of 7m high building, angle of elevation of top of cable tower is 60° and angle of depression of its foot is 45°. Determine height of tower.", ch8_pa),
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਚੱਕਰ ਦੇ ਬਾਹਰੀ ਬਿੰਦੂ ਤੋਂ ਖਿੱਚੀਆਂ ਗਈਆਂ ਸਪਰਸ਼ ਰੇਖਾਵਾਂ ਕੇਂਦਰ 'ਤੇ ਸਮਾਨ ਕੋਣ ਬਣਾਉਂਦੀਆਂ ਹਨ ਅਤੇ ਉਹਨਾਂ ਦੀ ਲੰਬਾਈ ਬਰਾਬਰ ਹੁੰਦੀ ਹੈ। ਪੂਰਾ ਚਿੱਤਰ ਅਤੇ ਸਬੂਤ ਦਿਓ।",
         "Prove that tangents drawn from an external point to a circle subtend equal angles at centre and are equal in length. Provide complete proof and diagram.", ch9_pa),
        ("ਇੱਕ ਧਾਤੂ ਦੀ ਬਾਲਟੀ ਇੱਕ ਸ਼ੰਕੂ ਦੇ ਛਿੰਨਕ (Frustum of a cone) ਦੇ ਆਕਾਰ ਦੀ ਹੈ ਜਿਸਦੇ ਸਿਰਿਆਂ ਦੇ ਅਰਧ-ਵਿਆਸ 28 cm ਅਤੇ 7 cm ਹਨ ਅਤੇ ਉਚਾਈ 45 cm ਹੈ। ਬਾਲਟੀ ਦਾ ਆਇਤਨ ਅਤੇ ਇਸਨੂੰ ਬਣਾਉਣ ਲਈ ਲੋੜੀਂਦੀ ਧਾਤ ਦੀ ਚਾਦਰ ਦਾ ਖੇਤਰਫਲ ਪਤਾ ਕਰੋ।",
         "A metal bucket is in form of frustum of cone with radii of ends 28cm and 7cm and vertical height 45cm. Find volume of bucket and area of metal sheet required.", ch10_pa),
        ("ਹੇਠ ਦਿੱਤੀ ਸਾਰਣੀ ਤੋਂ ਮੱਧਕਾ (Median) ਪਤਾ ਕਰੋ ਜੇਕਰ ਕੁੱਲ ਬਾਰੰਬਾਰਤਾ 60 ਹੈ ਅਤੇ x ਤੇ y ਦੇ ਮੁੱਲ ਅਗਿਆਤ ਹਨ (ਵਰਗ ਅੰਤਰਾਲ: 0-10, 10-20, 20-30, 30-40, 40-50, 50-60; ਬਾਰੰਬਾਰਤਾ: 5, x, 20, 15, y, 5, ਅਤੇ ਮੱਧਕਾ 28.5 ਹੈ)।",
         "If the median of distribution is 28.5, find values of x and y when total frequency is 60 (Classes: 0-10 to 50-60; Frequencies: 5, x, 20, 15, y, 5).", ch11_pa),
        ("ਇੱਕ ਠੋਸ ਖਿਡੌਣਾ ਇੱਕ ਅਰਧ-ਗੋਲੇ 'ਤੇ ਖੜ੍ਹੇ ਸਮਕੋਣੀ ਸ਼ੰਕੂ ਦੇ ਰੂਪ ਵਿੱਚ ਹੈ ਜਿਸਦਾ ਅਰਧ-ਵਿਆਸ 2 cm ਅਤੇ ਸ਼ੰਕੂ ਦੀ ਉਚਾਈ 2 cm ਹੈ। ਇਸ ਖਿਡੌਣੇ ਨੂੰ ਘੇਰਨ ਵਾਲੇ ਇੱਕ ਵੇਲਣ ਦਾ ਆਇਤਨ ਪਤਾ ਕਰੋ ਅਤੇ ਵੇਲਣ ਤੇ ਖਿਡੌਣੇ ਦੇ ਆਇਤਨ ਵਿੱਚ ਅੰਤਰ ਪਤਾ ਕਰੋ।",
         "A solid toy is in form of hemisphere surmounted by right circular cone of radius 2cm and cone height 2cm. Find volume of cylinder circumscribing toy and difference in volumes.", ch10_pa),
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਜੇਕਰ ਦੋ ਸਮਰੂਪ ਤ੍ਰਿਭੁਜਾਂ ਦੇ ਖੇਤਰਫਲ ਬਰਾਬਰ ਹੋਣ, ਤਾਂ ਉਹ ਤ੍ਰਿਭੁਜ ਸਰਬੰਗਸਮ (Congruent) ਹੁੰਦੇ ਹਨ।",
         "Prove that if the areas of two similar triangles are equal, then they are congruent.", ch6_pa),
        ("ਬਿੰਦੂ A(-5, 7), B(-4, -5), C(-1, -6) ਅਤੇ D(4, 5) ਇੱਕ ਚਤੁਰਭੁਜ ਦੇ ਸਿਖਰ ਹਨ। ਇਸ ਚਤੁਰਭੁਜ ਦਾ ਖੇਤਰਫਲ ਪਤਾ ਕਰੋ।",
         "Find the area of quadrilateral whose vertices taken in order are A(-5, 7), B(-4, -5), C(-1, -6) and D(4, 5).", ch7_pa),
        ("ਇੱਕ ਪੈੱਨ ਸਟੈਂਡ ਲੱਕੜ ਦਾ ਬਣਿਆ ਹੈ ਜੋ ਘਣਾਵ ਦੇ ਆਕਾਰ ਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਪੈੱਨ ਰੱਖਣ ਲਈ ਚਾਰ ਸ਼ੰਕੂਆਕਾਰ ਟੋਏ ਬਣੇ ਹਨ। ਘਣਾਵ ਦੇ ਮਾਪ 15cm x 10cm x 3.5cm ਹਨ ਅਤੇ ਹਰੇਕ ਟੋਏ ਦਾ ਅਰਧ-ਵਿਆਸ 0.5cm ਅਤੇ ਡੂੰਘਾਈ 1.4cm ਹੈ। ਸਟੈਂਡ ਵਿੱਚ ਲੱਕੜ ਦਾ ਆਇਤਨ ਪਤਾ ਕਰੋ।",
         "A pen stand made of wood is in shape of cuboid with four conical depressions to hold pens. Dimensions of cuboid are 15cm x 10cm x 3.5cm. Radius of each depression is 0.5cm and depth is 1.4cm. Find volume of wood in entire stand.", ch10_pa)
    ]
    for q_pa, q_en, ch in la_specs:
        ans_pa = f"ਪੜਾਅ 1: ਕਥਨ, ਚਿੱਤਰ ਅਤੇ ਦਿੱਤਾ ਹੈ/ਸਿੱਧ ਕਰਨਾ ਹੈ (1.5 ਅੰਕ)\nਪੜਾਅ 2: ਰਚਨਾ ਅਤੇ ਮੁੱਖ ਉਪਪਤੀ/ਵਿਉਂਤਪਤੀ (2.5 ਅੰਕ)\nਪੜਾਅ 3: ਅੰਤਿਮ ਸਿੱਟਾ ਅਤੇ ਨਤੀਜਾ (1 ਅੰਕ)।"
        ans_en = f"Step 1: Statement, diagram, and Given/To Prove (1.5 marks)\nStep 2: Construction and main proof / derivation steps (2.5 marks)\nStep 3: Final conclusion and result (1 mark)."
        rubric = ["ਚਿੱਤਰ ਅਤੇ ਕਥਨ: 1.5 ਅੰਕ", "ਉਪਪਤੀ/ਗਣਨਾ: 2.5 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"]
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": ans_pa, "ans_en": ans_en,
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": rubric, "keyPoints": ["ਵਿਆਪਕ ਪ੍ਰਮੇਯ ਉਪਪਤੀ", "ਨਾਮਜ਼ਦ ਚਿੱਤਰ", "ਸ਼ੁੱਧ ਗਣਿਤਿਕ ਕਦਮ"]
        })

    return mcqs[:205], subjectives[:75]
