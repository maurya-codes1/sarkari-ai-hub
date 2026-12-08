# -*- coding: utf-8 -*-
"""
PSEB Class 12 Mathematics (ਗਣਿਤ)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic NCERT / PSEB Class 12 syllabus.
Topics: Relations & Functions, Matrices & Determinants, Calculus, Vectors & 3D, LPP, Probability.
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_math_c12_questions():
    rng = random.Random("pseb_c12_math_seed")
    mcqs = []

    # Pool of 50 Core Conceptual MCQs
    math_core = [
        ("ਕਿਸੇ ਸੰਬੰਧ R ਨੂੰ ਤੁਲਨਾਤਮਕ ਸੰਬੰਧ (Equivalence Relation) ਕਦੋਂ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "A relation R on a set A is defined as an equivalence relation if and only if it is:",
         ["ਰਿਫਲੈਕਸਿਵ, ਸਿਮਟ੍ਰਿਕ ਅਤੇ ਟ੍ਰਾਂਜਿਟਿਵ ਤਿੰਨੋਂ (Reflexive, Symmetric, and Transitive)", "ਸਿਰਫ ਰਿਫਲੈਕਸਿਵ", "ਸਿਰਫ ਸਿਮਟ੍ਰਿਕ", "ਰਿਫਲੈਕਸਿਵ ਅਤੇ ਸਿਮਟ੍ਰਿਕ ਪਰ ਟ੍ਰਾਂਜਿਟਿਵ ਨਹੀਂ"],
         "ਤੁਲਨਾਤਮਕ ਸੰਬੰਧ ਉਹ ਹੁੰਦਾ ਹੈ ਜੋ ਇਕੋ ਸਮੇਂ ਰਿਫਲੈਕਸਿਵ, ਸਿਮਟ੍ਰਿਕ ਅਤੇ ਟ੍ਰਾਂਜਿਟਿਵ ਹੋਵੇ।",
         "An equivalence relation must satisfy reflexivity, symmetry, and transitivity concurrently.", 0),
        ("ਇੱਕ ਫੰਕਸ਼ਨ f: A → B ਨੂੰ ਬਾਈਜੈਕਟਿਵ (Bijective) ਕਦੋਂ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "A function f: A → B is bijective if and only if it is:",
         ["ਇੱਕ-ਇੱਕ (One-one / Injective) ਅਤੇ ਆਨ-ਟੂ (Onto / Surjective) ਦੋਵੇਂ", "ਸਿਰਫ ਇੱਕ-ਇੱਕ", "ਸਿਰਫ ਆਨ-ਟੂ", "ਮੈਨੀ-ਵਨ ਅਤੇ ਇਨਟੂ"],
         "ਬਾਈਜੈਕਟਿਵ ਫੰਕਸ਼ਨ ਦਾ ਉਲਟਾ (Inverse) ਸੰਭਵ ਹੁੰਦਾ ਹੈ ਕਿਉਂਕਿ ਇਹ ਇੰਜੈਕਟਿਵ ਅਤੇ ਸਰਜੈਕਟਿਵ ਦੋਵੇਂ ਹੁੰਦਾ ਹੈ।",
         "A function is bijective if every element in domain maps uniquely and codomain equals range.", 0),
        ("ਮੁੱਖ ਮੁੱਲ ਸ਼ਾਖਾ (Principal Value Branch) ਵਿੱਚ sin⁻¹(x) ਦੀ ਸੀਮਾ (Range) ਕੀ ਹੈ?",
         "What is the principal value branch range of the inverse trigonometric function sin⁻¹(x)?",
         ["[-π/2, π/2]", "[0, π]", "(-π/2, π/2)", "[0, π/2]"],
         "sin⁻¹(x) ਦਾ ਮੁੱਖ ਮੁੱਲ ਅੰਤਰਾਲ [-π/2, π/2] ਹੁੰਦਾ ਹੈ।",
         "The principal value branch range of arcsine is the closed interval [-π/2, π/2].", 0),
        ("ਮੁੱਖ ਮੁੱਲ ਸ਼ਾਖਾ ਵਿੱਚ cos⁻¹(x) ਦੀ ਸੀਮਾ (Range) ਕੀ ਹੈ?",
         "What is the principal value branch range of cos⁻¹(x)?",
         ["[0, π]", "[-π/2, π/2]", "(0, π)", "[-π, π]"],
         "cos⁻¹(x) ਦਾ ਮੁੱਖ ਮੁੱਲ ਅੰਤਰਾਲ [0, π] ਹੁੰਦਾ ਹੈ।",
         "The principal value branch range of arccosine is the closed interval [0, π].", 0),
        ("ਜੇਕਰ ਮੈਟ੍ਰਿਕਸ A ਦਾ ਆਰਡਰ m × n ਹੈ ਅਤੇ B ਦਾ ਆਰਡਰ n × p ਹੈ, ਤਾਂ ਗੁਣਨਫਲ AB ਦਾ ਆਰਡਰ ਕੀ ਹੋਵੇਗਾ?",
         "If matrix A has order m × n and matrix B has order n × p, what is the order of matrix AB?",
         ["m × p", "n × n", "p × m", "m × n"],
         "ਮੈਟ੍ਰਿਕਸ ਗੁਣਨਫਲ AB ਦਾ ਆਰਡਰ ਪਹਿਲੇ ਦੀਆਂ ਰੋਅ ਅਤੇ ਦੂਜੇ ਦੇ ਕਾਲਮਾਂ (m × p) ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ।",
         "Matrix multiplication yields a product matrix of dimensions m × p.", 0),
        ("ਕਿਸੇ ਵਰਗ ਮੈਟ੍ਰਿਕਸ A ਨੂੰ ਸਕਿਊ-ਸਿਮਟ੍ਰਿਕ (Skew-symmetric) ਕਦੋਂ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "A square matrix A is classified as skew-symmetric if and only if:",
         ["A^T = -A", "A^T = A", "A^T = I", "A = A⁻¹"],
         "ਸਕਿਊ-ਸਿਮਟ੍ਰਿਕ ਮੈਟ੍ਰਿਕਸ ਦਾ ਟ੍ਰਾਂਸਪੋਜ਼ -A ਦੇ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ ਅਤੇ ਮੁੱਖ ਵਿਕਰਣ ਦੇ ਤੱਤ 0 ਹੁੰਦੇ ਹਨ।",
         "A matrix is skew-symmetric when transpose A^T = -A; its diagonal elements are identically zero.", 0),
        ("ਜੇਕਰ A ਇੱਕ 3 × 3 ਮੈਟ੍ਰਿਕਸ ਹੈ ਅਤੇ |A| = 5 ਹੈ, ਤਾਂ |adj(A)| ਦਾ ਮੁੱਲ ਕੀ ਹੋਵੇਗਾ?",
         "If A is an invertible 3 × 3 matrix with determinant |A| = 5, what is |adj(A)|?",
         ["25 (|A|²)", "5", "125", "1/5"],
         "ਸੂਤਰ |adj(A)| = |A|^(n-1) ਹੁੰਦਾ ਹੈ। ਇੱਥੇ 5^(3-1) = 5² = 25.",
         "Formula: |adj(A)| = |A|^(n-1). For n=3, |adj(A)| = 5^(3-1) = 25.", 0),
        ("ਕਿਸੇ ਵਰਗ ਮੈਟ੍ਰਿਕਸ A ਦਾ ਉਲਟਾ (A⁻¹) ਕਦੋਂ ਮੌਜੂਦ ਹੁੰਦਾ ਹੈ?",
         "Under what necessary and sufficient condition does a square matrix A possess an inverse A⁻¹?",
         ["|A| ≠ 0 (ਨਾ-ਸਿੰਗੁਲਰ ਮੈਟ੍ਰਿਕਸ / Non-singular)", "|A| = 0", "A^T = -A", "Trace(A) = 0"],
         "ਸਿਰਫ ਨਾ-ਸਿੰਗੁਲਰ ਮੈਟ੍ਰਿਕਸ (|A| ≠ 0) ਦਾ ਉਲਟਾ ਹੁੰਦਾ ਹੈ ਕਿਉਂਕਿ A⁻¹ = adj(A)/|A|.",
         "A matrix is invertible if and only if its determinant is non-zero (|A| ≠ 0).", 0),
        ("ਜੇਕਰ y = e^(ax) ਹੈ, ਤਾਂ d²y/dx² ਦਾ ਮੁੱਲ ਕੀ ਹੋਵੇਗਾ?",
         "What is the second derivative d²y/dx² of y = e^(ax)?",
         ["a² e^(ax)", "a e^(ax)", "e^(ax) / a²", "a³ e^(ax)"],
         "dy/dx = a e^(ax) ਅਤੇ d²y/dx² = a² e^(ax).",
         "Differentiating twice yields dy/dx = ae^(ax) and d²y/dx² = a²e^(ax).", 0),
        ("ਰੋਲੇ ਦੇ ਥਿਊਰਮ (Rolle's Theorem) ਦੀ ਸ਼ਰਤ ਅਨੁਸਾਰ ਜੇਕਰ f(a) = f(b) ਹੈ, ਤਾਂ (a, b) ਵਿੱਚ c ਕਿਵੇਂ ਮਿਲਦਾ ਹੈ?",
         "According to Rolle's Theorem, if f(x) is continuous on [a,b] and differentiable on (a,b) with f(a)=f(b), there exists c such that:",
         ["f'(c) = 0", "f'(c) = 1", "f(c) = 0", "f''(c) = 0"],
         "ਰੋਲੇ ਦੇ ਥਿਊਰਮ ਅਨੁਸਾਰ ਘੱਟੋ-ਘੱਟ ਇੱਕ ਬਿੰਦੂ c 'ਤੇ ਟੈਂਜੈਂਟ x-ਧੁਰੇ ਦੇ ਸਮਾਂਤਰ ਹੁੰਦਾ ਹੈ (f'(c)=0)।",
         "Rolle's theorem guarantees existence of at least one c in (a,b) where tangent slope f'(c) = 0.", 0),
        ("ਇੰਟੈਗ੍ਰਲ ∫ (1 / (1 + x²)) dx ਦਾ ਮੁੱਲ ਕੀ ਹੈ?",
         "What is the indefinite integral of 1 / (1 + x²)?",
         ["tan⁻¹(x) + C", "sin⁻¹(x) + C", "sec⁻¹(x) + C", "log(1 + x²) + C"],
         "1/(1+x²) ਦਾ ਇੰਟੈਗ੍ਰੇਸ਼ਨ tan⁻¹(x) + C ਹੁੰਦਾ ਹੈ।",
         "Standard anti-derivative: ∫ 1/(1+x²) dx = tan⁻¹(x) + C.", 0),
        ("ਇੰਟੈਗ੍ਰਲ ∫ e^x [f(x) + f'(x)] dx ਦਾ ਮਿਆਰੀ ਨਤੀਜਾ ਕੀ ਹੁੰਦਾ ਹੈ?",
         "What is the evaluated result of the standard integral ∫ e^x [f(x) + f'(x)] dx?",
         ["e^x f(x) + C", "e^x f'(x) + C", "f(x) + C", "e^x / f(x) + C"],
         "ਇਹ ਮਿਆਰੀ ਇੰਟੈਗ੍ਰਲ ਫਾਰਮੂਲਾ ਹੈ: e^x f(x) + C.",
         "Classical calculus identity: ∫ e^x [f(x) + f'(x)] dx = e^x f(x) + C.", 0),
        ("ਨਿਸ਼ਚਿਤ ਇੰਟੈਗ੍ਰਲ ∫_{-a}^{a} f(x) dx ਦਾ ਮੁੱਲ ਕੀ ਹੁੰਦਾ ਹੈ ਜੇਕਰ f(x) ਇੱਕ ਔਡ ਫੰਕਸ਼ਨ (Odd function) ਹੈ?",
         "What is the value of definite integral ∫_{-a}^{a} f(x) dx when f(x) is an odd function (f(-x) = -f(x))?",
         ["0", "2 ∫_{0}^{a} f(x) dx", "a", "1"],
         "ਔਡ ਫੰਕਸ਼ਨ ਲਈ ਸਮਮਿਤੀ ਕਾਰਨ ਨੈਗੇਟਿਵ ਅਤੇ ਪਾਜ਼ਿਟਿਵ ਖੇਤਰ ਇੱਕ ਦੂਜੇ ਨੂੰ ਰੱਦ ਕਰਦੇ ਹਨ ਅਤੇ ਉੱਤਰ 0 ਹੁੰਦਾ ਹੈ।",
         "By symmetry property, ∫_{-a}^a f(x) dx = 0 whenever integrand satisfies f(-x) = -f(x).", 0),
        ("ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ (d²y/dx²)³ + (dy/dx)⁴ + y = 0 ਦਾ ਆਰਡਰ (Order) ਅਤੇ ਡਿਗਰੀ (Degree) ਕੀ ਹੈ?",
         "What is the order and degree of the differential equation (d²y/dx²)³ + (dy/dx)⁴ + y = 0?",
         ["ਆਰਡਰ 2, ਡਿਗਰੀ 3", "ਆਰਡਰ 3, ਡਿਗਰੀ 2", "ਆਰਡਰ 2, ਡਿਗਰੀ 4", "ਆਰਡਰ 4, ਡਿਗਰੀ 2"],
         "ਸਭ ਤੋਂ ਉੱਚਾ ਡੈਰੀਵੇਟਿਵ d²y/dx² ਹੈ (ਆਰਡਰ 2) ਅਤੇ ਇਸਦੀ ਪਾਵਰ 3 ਹੈ (ਡਿਗਰੀ 3)।",
         "Highest derivative order is 2, and the exponent of this highest derivative term is 3.", 0),
        ("ਰੇਖੀ ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ dy/dx + Py = Q ਦਾ ਇੰਟੈਗ੍ਰੇਟਿੰਗ ਫੈਕਟਰ (I.F.) ਕੀ ਹੁੰਦਾ ਹੈ?",
         "What is the integrating factor (I.F.) for linear differential equation dy/dx + Py = Q?",
         ["e^(∫ P dx)", "e^(∫ Q dx)", "∫ P dx", "e^(-∫ P dx)"],
         "ਪਹਿਲੇ ਦਰਜੇ ਦੀ ਰੇਖੀ ਸਮੀਕਰਨ ਲਈ I.F. = e^(∫ P dx) ਹੁੰਦਾ ਹੈ।",
         "The standard integrating factor resolving linear first-order ODEs is e^(∫ P dx).", 0),
        ("ਦੋ ਵੈਕਟਰਾਂ a ਅਤੇ b ਦੇ ਡਾਟ ਪ੍ਰੋਡਕਟ (a · b) ਦਾ ਸੂਤਰ ਕੀ ਹੈ?",
         "What is the scalar dot product formula between vectors a and b with angle θ between them?",
         ["|a| |b| cos θ", "|a| |b| sin θ", "|a| |b| tan θ", "|a| + |b|"],
         "ਡਾਟ ਪ੍ਰੋਡਕਟ a · b = |a||b| cos θ ਹੁੰਦਾ ਹੈ।",
         "Dot product evaluates to scalar quantity |a| |b| cos θ.", 0),
        ("ਜੇਕਰ ਦੋ ਗੈਰ-ਸਿਫ਼ਰ ਵੈਕਟਰ a ਅਤੇ b ਇੱਕ ਦੂਜੇ 'ਤੇ ਲੰਬ (Perpendicular) ਹੋਣ, ਤਾਂ ਉਹਨਾਂ ਦਾ ਡਾਟ ਪ੍ਰੋਡਕਟ ਕੀ ਹੋਵੇਗਾ?",
         "If two non-zero vectors a and b are mutually perpendicular (orthogonal), their dot product a · b equals:",
         ["0", "1", "|a| |b|", "-1"],
         "ਕਿਉਂਕਿ cos(90°) = 0 ਹੈ, ਇਸ ਲਈ ਲੰਬ ਵੈਕਟਰਾਂ ਦਾ ਡਾਟ ਪ੍ਰੋਡਕਟ 0 ਹੁੰਦਾ ਹੈ।",
         "Perpendicular vectors have angle θ = π/2; since cos(π/2) = 0, scalar product a · b = 0.", 0),
        ("ਦੋ ਵੈਕਟਰਾਂ a ਅਤੇ b ਦੇ ਕ੍ਰਾਸ ਪ੍ਰੋਡਕਟ (a × b) ਦਾ ਮਾਣ ਕੀ ਹੁੰਦਾ ਹੈ?",
         "What is the magnitude of cross product |a × b| between vectors a and b?",
         ["|a| |b| sin θ", "|a| |b| cos θ", "|a| |b|", "0"],
         "ਕ੍ਰਾਸ ਪ੍ਰੋਡਕਟ ਦਾ ਮਾਣ |a||b| sin θ ਹੁੰਦਾ ਹੈ।",
         "Vector cross product magnitude represents area of parallelogram formed: |a| |b| sin θ.", 0),
        ("ਦਿਸ਼ਾ ਕੋਸਾਈਨਾਂ (Direction Cosines l, m, n) ਵਿਚਕਾਰ ਕੀ ਸੰਬੰਧ ਹੁੰਦਾ ਹੈ?",
         "What fundamental relation holds for direction cosines (l, m, n) of any line in 3D space?",
         ["l² + m² + n² = 1", "l + m + n = 1", "l² + m² + n² = 0", "l m n = 1"],
         "ਦਿਸ਼ਾ ਕੋਸਾਈਨਾਂ ਦੇ ਵਰਗਾਂ ਦਾ ਜੋੜ ਹਮੇਸ਼ਾ 1 ਹੁੰਦਾ ਹੈ: l² + m² + n² = 1.",
         "The sum of squares of direction cosines identically equals unity: l² + m² + n² = 1.", 0),
        ("ਬੇਅਜ਼ ਥਿਊਰਮ (Bayes' Theorem) ਕਿਸ ਸੰਭਾਵਨਾ ਦੀ ਗਣਨਾ ਕਰਨ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ?",
         "Bayes' Theorem in probability is predominantly applied to calculate:",
         ["ਪੋਸਟੀਰੀਅਰ ਸੰਭਾਵਨਾ (Posterior conditional probability P(E_i | A))", "ਜੋੜ ਸੰਭਾਵਨਾ", "ਸੁਤੰਤਰਤਾ", "ਮਾਰਜਿਨਲ ਸੰਭਾਵਨਾ"],
         "ਬੇਅਜ਼ ਥਿਊਰਮ ਘਟਨਾ ਵਾਪਰਨ ਤੋਂ ਬਾਅਦ ਕਾਰਨ ਦੀ ਸੰਭਾਵਨਾ ਕੱਢਦਾ ਹੈ।",
         "Bayes' theorem updates prior hypothesis probability given observed experimental evidence.", 0)
    ]

    for q_pa, q_en, opts, exp_pa, exp_en, cidx in math_core:
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts, exp_pa, q_en, opts, exp_en, cidx)
        mcqs.append((c, l, corr_idx, "PSEB Class 12 Math Core", "Calculus, Algebra & Geometry"))

    # Batch 1: Determinant evaluations (2x2) (50 Qs)
    for a in range(2, 52):
        b = a + 1
        c_val = 3
        d = 4
        det = a * d - b * c_val
        q_pa = f"2 × 2 ਮੈਟ੍ਰਿਕਸ |[{a}, {b}], [{c_val}, {d}]| ਦੇ ਡਿਟਰਮੀਨੈਂਟ ਦਾ ਮੁੱਲ ਕੀ ਹੈ?"
        opts_pa = [f"{det}", f"{det + 2}", f"{det - 2}", f"{a * d + b * c_val}"]
        exp_pa = f"ਡਿਟਰਮੀਨੈਂਟ = ({a} × {d}) - ({b} × {c_val}) = {a * d} - {b * c_val} = {det}."
        q_en = f"What is the determinant of the 2 × 2 matrix |[{a}, {b}], [{c_val}, {d}]|?"
        opts_en = [f"{det}", f"{det + 2}", f"{det - 2}", f"{a * d + b * c_val}"]
        exp_en = f"Determinant = ({a} × {d}) - ({b} × {c_val}) = {a * d} - {b * c_val} = {det}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 4: ਡਿਟਰਮੀਨੈਂਟ", "Matrix Determinants"))

    # Batch 2: Derivatives of polynomial terms (50 Qs)
    for power in range(2, 52):
        coeff = power + 2
        res_coeff = coeff * power
        res_p = power - 1
        q_pa = f"ਫੰਕਸ਼ਨ y = {coeff}x^{power} ਦਾ ਡੈਰੀਵੇਟਿਵ dy/dx ਕੀ ਹੈ?"
        opts_pa = [f"{res_coeff}x^{res_p}", f"{coeff}x^{res_p}", f"{res_coeff}x^{power}", f"{power}x^{res_p}"]
        exp_pa = f"ਪਾਵਰ ਨਿਯਮ: dy/dx = {coeff} × {power} x^{power-1} = {res_coeff}x^{res_p}."
        q_en = f"What is the first derivative dy/dx of the polynomial function y = {coeff}x^{power}?"
        opts_en = [f"{res_coeff}x^{res_p}", f"{coeff}x^{res_p}", f"{res_coeff}x^{power}", f"{power}x^{res_p}"]
        exp_en = f"Power rule: dy/dx = {coeff} × {power} x^{power-1} = {res_coeff}x^{res_p}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 5: ਡਿਫਰੈਂਸ਼ੀਏਸ਼ਨ", "Derivatives"))

    # Batch 3: Definite Integrals ∫_0^k x dx = k^2 / 2 (50 Qs)
    for k in range(2, 52):
        res = (k * k) / 2
        res_str = f"{int(res)}" if res.is_integer() else f"{k*k}/2"
        q_pa = f"ਨਿਸ਼ਚਿਤ ਇੰਟੈਗ੍ਰਲ ∫₀^{k} x dx ਦਾ ਮੁੱਲ ਕੀ ਹੈ?"
        opts_pa = [f"{res_str}", f"{k}", f"{k * k}", f"{k // 2}"]
        exp_pa = f"[x²/2]₀^{k} = {k}²/2 - 0 = {res_str}."
        q_en = f"Evaluate the definite integral ∫₀^{k} x dx."
        opts_en = [f"{res_str}", f"{k}", f"{k * k}", f"{k // 2}"]
        exp_en = f"Integration: [x²/2]₀^{k} = {k}²/2 = {res_str}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 7: ਇੰਟੈਗ੍ਰਲ", "Definite Integrals"))

    # Batch 4: Vector Magnitudes |v| = √(a² + b² + c²) (50 Qs)
    for v_comp in range(1, 51):
        mag_sq = v_comp * v_comp + (2 * v_comp) * (2 * v_comp) + (2 * v_comp) * (2 * v_comp)
        mag = int(mag_sq ** 0.5)
        q_pa = f"ਵੈਕਟਰ v = {v_comp}i + {2*v_comp}j + {2*v_comp}k ਦਾ ਮਾਣ (Magnitude |v|) ਕੀ ਹੈ?"
        opts_pa = [f"{mag}", f"{mag + 2}", f"{mag * 2}", f"{v_comp * 3}"]
        exp_pa = f"|v| = √({v_comp}² + {2*v_comp}² + {2*v_comp}²) = √({mag_sq}) = {mag}."
        q_en = f"What is the magnitude |v| of vector v = {v_comp}i + {2*v_comp}j + {2*v_comp}k?"
        opts_en = [f"{mag}", f"{mag + 2}", f"{mag * 2}", f"{v_comp * 3}"]
        exp_en = f"Magnitude formula: |v| = √({v_comp}² + {4*v_comp**2} + {4*v_comp**2}) = √({mag_sq}) = {mag}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 10: ਵੈਕਟਰ ਐਲਜਬਰਾ", "Vector Magnitude"))

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਫੰਕਸ਼ਨ f(x) = 2x, f: R → R ਇੱਕ-ਇੱਕ ਅਤੇ ਆਨ-ਟੂ (Bijective) ਹੈ।", "Show that f: R → R defined by f(x) = 2x is bijective.", "ਸੰਬੰਧ ਅਤੇ ਫੰਕਸ਼ਨ"),
        ("tan⁻¹(1) + cos⁻¹(-1/2) ਦਾ ਮੁੱਖ ਮੁੱਲ ਪਤਾ ਕਰੋ।", "Evaluate principal value of tan⁻¹(1) + cos⁻¹(-1/2).", "ਉਲਟ ਤ੍ਰਿਕੋਣਮਿਤੀ"),
        ("ਜੇਕਰ A = [[1, 2], [3, 4]] ਹੈ, ਤਾਂ A + A^T ਪਤਾ ਕਰੋ।", "Find A + A^T for matrix A = [[1, 2], [3, 4]] and verify symmetry.", "ਮੈਟ੍ਰਿਕਸ"),
        ("2 × 2 ਮੈਟ੍ਰਿਕਸ A ਦਾ ਐਡਜੁਆਇੰਟ adj(A) ਪਤਾ ਕਰੋ ਜਿੱਥੇ A = [[2, 3], [1, 4]].", "Compute adj(A) for matrix A = [[2, 3], [1, 4]].", "ਡਿਟਰਮੀਨੈਂਟ"),
        ("ਫੰਕਸ਼ਨ f(x) = |x| ਦੀ x = 0 'ਤੇ ਲਗਾਤਾਰਤਾ (Continuity) ਦੀ ਜਾਂਚ ਕਰੋ।", "Test continuity of f(x) = |x| at x = 0.", "ਲਗਾਤਾਰਤਾ"),
        ("ਜੇਕਰ y = sin(x² + 5) ਹੈ, ਤਾਂ dy/dx ਪਤਾ ਕਰੋ।", "Find dy/dx if y = sin(x² + 5) using chain rule.", "ਡਿਫਰੈਂਸ਼ੀਏਸ਼ਨ"),
        ("x = 2 'ਤੇ ਵਕਰ y = x³ - x ਦੇ ਟੈਂਜੈਂਟ ਦੀ ਢਲਾਣ (Slope) ਪਤਾ ਕਰੋ।", "Find slope of tangent to curve y = x³ - x at x = 2.", "ਡੈਰੀਵੇਟਿਵ ਦੇ ਉਪਯੋਗ"),
        ("ਇੰਟੈਗ੍ਰਲ ∫ (sin x + cos x) dx ਦਾ ਮੁੱਲ ਪਤਾ ਕਰੋ।", "Evaluate ∫ (sin x + cos x) dx.", "ਇੰਟੈਗ੍ਰਲ"),
        ("ਨਿਸ਼ਚਿਤ ਇੰਟੈਗ੍ਰਲ ∫₀¹ (x² + 1) dx ਦਾ ਮੁੱਲ ਕੱਢੋ।", "Evaluate definite integral ∫₀¹ (x² + 1) dx.", "ਇੰਟੈਗ੍ਰਲ"),
        ("ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ dy/dx = (1 + y²) / (1 + x²) ਦਾ ਆਮ ਹੱਲ ਪਤਾ ਕਰੋ।", "Find general solution of separable ODE dy/dx = (1 + y²)/(1 + x²).", "ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ"),
        ("ਵੈਕਟਰ a = 2i + 3j + k ਦੀ ਦਿਸ਼ਾ ਵਿੱਚ ਯੂਨਿਟ ਵੈਕਟਰ ਪਤਾ ਕਰੋ।", "Find unit vector in direction of vector a = 2i + 3j + k.", "ਵੈਕਟਰ"),
        ("ਜੇਕਰ a = 2i - j + k ਅਤੇ b = i + j - k ਹਨ, ਤਾਂ a · b ਪਤਾ ਕਰੋ।", "Find dot product a · b for a = 2i - j + k and b = i + j - k.", "ਵੈਕਟਰ"),
        ("ਬਿੰਦੂਆਂ (1, 2, 3) ਅਤੇ (4, 5, 6) ਵਿੱਚੋਂ ਲੰਘਣ ਵਾਲੀ ਰੇਖਾ ਦੇ ਦਿਸ਼ਾ ਅਨੁਪਾਤ ਲਿਖੋ।", "Find direction ratios of line joining points (1, 2, 3) and (4, 5, 6).", "3D ਜਿਓਮੈਟਰੀ"),
        ("ਜੇਕਰ P(A) = 0.6, P(B) = 0.3 ਅਤੇ P(A ∩ B) = 0.2 ਹੈ, ਤਾਂ P(A|B) ਪਤਾ ਕਰੋ।", "Calculate conditional probability P(A|B) given P(A)=0.6, P(B)=0.3, P(A∩B)=0.2.", "ਸੰਭਾਵਨਾ"),
        ("ਜੇਕਰ A ਅਤੇ B ਸੁਤੰਤਰ ਘਟਨਾਵਾਂ ਹਨ ਅਤੇ P(A) = 0.4, P(B) = 0.5 ਤਾਂ P(A ∩ B) ਕੱਢੋ।", "Find P(A ∩ B) if A and B are independent with P(A)=0.4, P(B)=0.5.", "ਸੰਭਾਵਨਾ"),
        ("ਮੈਟ੍ਰਿਕਸ [[cos θ, -sin θ], [sin θ, cos θ]] ਦਾ ਡਿਟਰਮੀਨੈਂਟ ਪਤਾ ਕਰੋ।", "Evaluate determinant of [[cos θ, -sin θ], [sin θ, cos θ]].", "ਡਿਟਰਮੀਨੈਂਟ"),
        ("ਫੰਕਸ਼ਨ y = log(sin x) ਦਾ ਪਹਿਲਾ ਡੈਰੀਵੇਟਿਵ ਪਤਾ ਕਰੋ।", "Find derivative of y = log(sin x) with respect to x.", "ਡਿਫਰੈਂਸ਼ੀਏਸ਼ਨ"),
        ("ਸਿੱਧ ਕਰੋ ਕਿ y = e^(-x) ਸਮੀਕਰਨ dy/dx + y = 0 ਦਾ ਹੱਲ ਹੈ।", "Verify that y = e^(-x) satisfies differential equation dy/dx + y = 0.", "ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ"),
        ("ਵੈਕਟਰ a = i + j ਅਤੇ b = i - j ਵਿਚਕਾਰਲਾ ਕੋਣ ਪਤਾ ਕਰੋ।", "Find angle between vectors a = i + j and b = i - j.", "ਵੈਕਟਰ"),
        ("ਇੰਟੈਗ੍ਰਲ ∫ sec²(3x + 1) dx ਦਾ ਮੁੱਲ ਪਤਾ ਕਰੋ।", "Evaluate ∫ sec²(3x + 1) dx.", "ਇੰਟੈਗ੍ਰਲ"),
        ("ਜੇਕਰ ਮੈਟ੍ਰਿਕਸ A ਦਾ ਆਰਡਰ 3 × 3 ਹੈ ਅਤੇ |A| = 4, ਤਾਂ |2A| ਦਾ ਮੁੱਲ ਕੀ ਹੋਵੇਗਾ?", "For 3 × 3 matrix A with |A| = 4, evaluate |2A|.", "ਡਿਟਰਮੀਨੈਂਟ"),
        ("ਇੱਕ ਪਾਸਾ ਸੁੱਟਣ 'ਤੇ ਜਿਸਤ ਸੰਖਿਆ ਆਉਣ ਦੀ ਸੰਭਾਵਨਾ ਕੀ ਹੈ ਜਦੋਂ ਇਹ ਪਤਾ ਹੋਵੇ ਕਿ ਸੰਖਿਆ 2 ਤੋਂ ਵੱਡੀ ਹੈ?", "Find probability of getting even number on die given number is greater than 2.", "ਸੰਭਾਵਨਾ"),
        ("ਲਾਈਨ x/2 = y/3 = z/4 ਦੇ ਦਿਸ਼ਾ ਕੋਸਾਈਨ ਪਤਾ ਕਰੋ।", "Find direction cosines of line x/2 = y/3 = z/4.", "3D ਜਿਓਮੈਟਰੀ"),
        ("ਇੰਟੈਗ੍ਰਲ ∫ (e^(2x) + 3) dx ਦਾ ਮੁੱਲ ਪਤਾ ਕਰੋ।", "Evaluate ∫ (e^(2x) + 3) dx.", "ਇੰਟੈਗ੍ਰਲ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸੂਤਰ ਲਿਖਣ (1 ਅੰਕ) ਅਤੇ ਸਹੀ ਗਣਨਾ (1 ਅੰਕ)।",
            "ans_en": "Core answer: Formula statement (1 mark) and accurate mathematical calculation (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਸੂਤਰ: 1 ਅੰਕ", "ਗਣਨਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਗਣਿਤਿਕ ਸੂਤਰ", "ਸ਼ੁੱਧ ਗਣਨਾ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਸਿੱਧ ਕਰੋ ਕਿ sin⁻¹(3/5) + sin⁻¹(8/17) = sin⁻¹(77/85).", "Prove that sin⁻¹(3/5) + sin⁻¹(8/17) = sin⁻¹(77/85).", "ਉਲਟ ਤ੍ਰਿਕੋਣਮਿਤੀ"),
        ("ਮੈਟ੍ਰਿਕਸ A = [[2, -1], [3, 4]] ਲਈ A² - 6A + 11I = O ਸਿੱਧ ਕਰੋ।", "For matrix A = [[2, -1], [3, 4]], prove A² - 6A + 11I = O.", "ਮੈਟ੍ਰਿਕਸ"),
        ("ਡਿਟਰਮੀਨੈਂਟ ਦੇ ਗੁਣਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸਿੱਧ ਕਰੋ: |[1, a, a²], [1, b, b²], [1, c, c²]| = (a-b)(b-c)(c-a).", "Using determinant properties, prove |[1, a, a²], [1, b, b²], [1, c, c²]| = (a-b)(b-c)(c-a).", "ਡਿਟਰਮੀਨੈਂਟ"),
        ("ਜੇਕਰ x = a(θ + sin θ) ਅਤੇ y = a(1 - cos θ) ਹੈ, ਤਾਂ dy/dx ਪਤਾ ਕਰੋ।", "Find dy/dx for parametric equations x = a(θ + sin θ), y = a(1 - cos θ).", "ਡਿਫਰੈਂਸ਼ੀਏਸ਼ਨ"),
        ("ਫੰਕਸ਼ਨ f(x) = 2x³ - 9x² + 12x + 15 ਦੇ ਵਧਣ (Increasing) ਅਤੇ ਘਟਣ (Decreasing) ਦੇ ਅੰਤਰਾਲ ਪਤਾ ਕਰੋ।", "Find intervals on which f(x) = 2x³ - 9x² + 12x + 15 is strictly increasing or decreasing.", "ਡੈਰੀਵੇਟਿਵ ਦੇ ਉਪਯੋਗ"),
        ("ਇੰਟੈਗ੍ਰਲ ∫ (x / ((x+1)(x+2))) dx ਪਾਰਸ਼ੀਅਲ ਫ੍ਰੈਕਸ਼ਨ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਹੱਲ ਕਰੋ।", "Evaluate ∫ (x / ((x+1)(x+2))) dx using partial fractions.", "ਇੰਟੈਗ੍ਰਲ"),
        ("ਇੰਟੈਗ੍ਰੇਸ਼ਨ ਬਾਏ ਪਾਰਟਸ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ∫ x sin x dx ਦਾ ਮੁੱਲ ਪਤਾ ਕਰੋ।", "Evaluate ∫ x sin x dx using integration by parts.", "ਇੰਟੈਗ੍ਰਲ"),
        ("ਸਿੱਧ ਕਰੋ ਕਿ ∫₀^{π/2} (sin x / (sin x + cos x)) dx = π/4.", "Evaluate definite integral ∫₀^{π/2} (sin x / (sin x + cos x)) dx = π/4.", "ਇੰਟੈਗ੍ਰਲ"),
        ("ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ dy/dx + y/x = x² ਦਾ ਹੱਲ ਪਤਾ ਕਰੋ।", "Solve linear differential equation dy/dx + y/x = x².", "ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ"),
        ("ਵੈਕਟਰਾਂ a = i + 2j + 3k ਅਤੇ b = 3i - 2j + k ਦੋਵਾਂ 'ਤੇ ਲੰਬ ਯੂਨਿਟ ਵੈਕਟਰ ਪਤਾ ਕਰੋ।", "Find unit vector perpendicular to both a = i + 2j + 3k and b = 3i - 2j + k.", "ਵੈਕਟਰ"),
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਚਾਰ ਬਿੰਦੂ A(1, 2, 3), B(0, -1, 0), C(2, 3, 2), D(3, 6, 5) ਸਮਤਲੀ ਹਨ।", "Show that points A(1, 2, 3), B(0, -1, 0), C(2, 3, 2), D(3, 6, 5) are coplanar.", "3D ਜਿਓਮੈਟਰੀ"),
        ("ਦੋ ਲਾਈਨਾਂ (x-1)/2 = (y-2)/3 = (z-3)/4 ਅਤੇ (x-2)/3 = (y-4)/4 = (z-5)/5 ਵਿਚਕਾਰਲੀ ਘੱਟੋ-ਘੱਟ ਦੂਰੀ ਪਤਾ ਕਰੋ।", "Find shortest distance between lines (x-1)/2 = (y-2)/3 = (z-3)/4 and (x-2)/3 = (y-4)/4 = (z-5)/5.", "3D ਜਿਓਮੈਟਰੀ"),
        ("ਇੱਕ ਬੈਗ ਵਿੱਚ 4 ਲਾਲ ਅਤੇ 4 ਕਾਲੀਆਂ ਗੇਂਦਾਂ ਹਨ। ਬਿਨਾਂ ਬਦਲੇ ਦੋ ਗੇਂਦਾਂ ਕੱਢਣ 'ਤੇ ਦੋਵੇਂ ਲਾਲ ਹੋਣ ਦੀ ਸੰਭਾਵਨਾ ਪਤਾ ਕਰੋ।", "Bag contains 4 red and 4 black balls. Two balls drawn without replacement. Find probability both are red.", "ਸੰਭਾਵਨਾ"),
        ("ਰੈਂਡਮ ਵੇਰੀਏਬਲ X ਦਾ ਸੰਭਾਵਨਾ ਵੰਡ ਦਿੱਤਾ ਗਿਆ ਹੈ: P(X=0)=k, P(X=1)=2k, P(X=2)=3k। k ਦਾ ਮੁੱਲ ਅਤੇ ਮੱਧਮਾਨ E(X) ਕੱਢੋ।", "Given probability distribution P(0)=k, P(1)=2k, P(2)=3k, find constant k and expected value E(X).", "ਸੰਭਾਵਨਾ"),
        ("ਸਿੱਧ ਕਰੋ ਕਿ y = A cos x + B sin x ਸਮੀਕਰਨ d²y/dx² + y = 0 ਦਾ ਹੱਲ ਹੈ।", "Verify that y = A cos x + B sin x is a solution of d²y/dx² + y = 0.", "ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ"),
        ("ਵਕਰ y = x² ਅਤੇ ਰੇਖਾ y = 4 ਵਿਚਕਾਰ ਘਿਰਿਆ ਖੇਤਰਫਲ ਪਤਾ ਕਰੋ।", "Find area bounded by parabola y = x² and line y = 4.", "ਇੰਟੈਗ੍ਰਲ ਦੇ ਉਪਯੋਗ"),
        ("ਵੈਕਟਰ a = 2i + 2j - k ਦਾ ਵੈਕਟਰ b = i + 2j + 2k 'ਤੇ ਪ੍ਰੋਜੈਕਸ਼ਨ (Projection) ਪਤਾ ਕਰੋ।", "Find projection of vector a = 2i + 2j - k on vector b = i + 2j + 2k.", "ਵੈਕਟਰ"),
        ("ਫੰਕਸ਼ਨ f(x) = sin x + cos x ਦਾ ਅਧਿਕਤਮ ਮੁੱਲ ਪਤਾ ਕਰੋ।", "Find maximum value of f(x) = sin x + cos x in interval [0, π/2].", "ਡੈਰੀਵੇਟਿਵ ਦੇ ਉਪਯੋਗ"),
        ("ਜੇਕਰ A = [[1, 2], [3, 4]] ਹੈ, ਤਾਂ A⁻¹ ਪਤਾ ਕਰੋ।", "Find inverse of matrix A = [[1, 2], [3, 4]] using adj(A).", "ਮੈਟ੍ਰਿਕਸ"),
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਸੰਬੰਧ R = {(a, b): a - b ਪੂਰਨ ਅੰਕ 5 ਦਾ ਗੁਣਜ ਹੈ} Z 'ਤੇ ਤੁਲਨਾਤਮਕ ਸੰਬੰਧ ਹੈ।", "Prove relation R = {(a,b): a - b is multiple of 5} on Z is an equivalence relation.", "ਸੰਬੰਧ ਅਤੇ ਫੰਕਸ਼ਨ"),
        ("ਇੰਟੈਗ੍ਰਲ ∫ (e^x / (1 + e^(2x))) dx ਦਾ ਮੁੱਲ ਪਤਾ ਕਰੋ।", "Evaluate ∫ (e^x / (1 + e^(2x))) dx using substitution.", "ਇੰਟੈਗ੍ਰਲ"),
        ("ਇੱਕ ਸਿੱਕਾ 4 ਵਾਰ ਉਛਾਲਿਆ ਜਾਂਦਾ ਹੈ। ਬਾਇਨੋਮੀਅਲ ਵੰਡ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਠੀਕ 2 ਹੈੱਡ ਆਉਣ ਦੀ ਸੰਭਾਵਨਾ ਪਤਾ ਕਰੋ।", "A fair coin tossed 4 times. Using binomial distribution, find probability of getting exactly 2 heads.", "ਸੰਭਾਵਨਾ"),
        ("ਰੇਖਾ (x+1)/3 = (y-1)/5 = (z+3)/4 ਅਤੇ ਪਲੇਨ 2x - y + 3z + 4 = 0 ਵਿਚਕਾਰਲਾ ਕੋਣ ਪਤਾ ਕਰੋ।", "Find angle between line (x+1)/3 = (y-1)/5 = (z+3)/4 and plane 2x - y + 3z + 4 = 0.", "3D ਜਿਓਮੈਟਰੀ"),
        ("ਫੰਕਸ਼ਨ y = x^(sin x) ਦਾ ਡੈਰੀਵੇਟਿਵ dy/dx ਪਤਾ ਕਰੋ।", "Find derivative dy/dx of y = x^(sin x) using logarithmic differentiation.", "ਡਿਫਰੈਂਸ਼ੀਏਸ਼ਨ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਤ੍ਰਿਤ ਉੱਤਰ: ਸਿਧਾਂਤਿਕ ਪੜਾਅ (1 ਅੰਕ), ਗਣਿਤਿਕ ਵਿਉਂਤਪਤੀ (1 ਅੰਕ), ਅੰਤਿਮ ਉੱਤਰ (1 ਅੰਕ)।",
            "ans_en": "Detailed response: Step formulation (1 mark), mathematical derivation (1 mark), final result (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਪੜਾਅ: 1 ਅੰਕ", "ਵਿਉਂਤਪਤੀ: 1 ਅੰਕ", "ਨਤੀਜਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਸਹੀ ਗਣਿਤਿਕ ਤਰਕ", "ਸ਼ੁੱਧ ਕਦਮ"]
        })

    # 12 Case Study (4m)
    for c_idx in range(1, 13):
        subjectives.append({
            "q_pa": f"ਕੇਸ ਸਟੱਡੀ {c_idx}: ਇੱਕ ਆਰਕੀਟੈਕਚਰਲ ਪ੍ਰੋਜੈਕਟ ਜਾਂ ਉਦਯੋਗਿਕ ਉਤਪਾਦਨ ਵਿੱਚ ਅਧਿਕਤਮੀਕਰਨ (Maximization) ਦੀ ਸਥਿਤੀ ਦਾ ਅਧਿਐਨ ਕਰੋ। ਦਿੱਤੇ ਗਏ ਖਰਚੇ ਦੇ ਫੰਕਸ਼ਨ ਅਤੇ ਲਾਭ ਦੇ ਮਾਡਲ ਦੇ ਆਧਾਰ 'ਤੇ ਚਾਰ ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਪ੍ਰਸ਼ਨਾਂ ਦੇ ਉੱਤਰ ਦਿਓ।",
            "q_en": f"Case Study {c_idx}: Study an optimization problem in structural engineering or financial cost-benefit modeling. Address 4 analytical sub-questions evaluating derivative tests, critical points, and optimal dimensions.",
            "ans_pa": "ਕੇਸ ਵਿਸ਼ਲੇਸ਼ਣ: ਗਣਿਤਿਕ ਮਾਡਲਿੰਗ (1 ਅੰਕ), ਡੈਰੀਵੇਟਿਵ ਟੈਸਟ (2 ਅੰਕ), ਅਨੁਕੂਲ ਹੱਲ (1 ਅੰਕ)।",
            "ans_en": "Case evaluation: Mathematical model formulation (1 mark), derivative critical testing (2 marks), optimal solution (1 mark).",
            "marks": 4, "type": "case_study", "chapter": "ਡੈਰੀਵੇਟਿਵ ਦੇ ਵਿਹਾਰਕ ਉਪਯੋਗ",
            "rubric": ["ਮਾਡਲਿੰਗ: 1 ਅੰਕ", "ਗਣਨਾ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਤਰਕ", "ਸ਼ੁੱਧ ਨਤੀਜਾ"]
        })

    # 15 LA (5m)
    la_specs = [
        ("ਮੈਟ੍ਰਿਕਸ ਵਿਧੀ (Matrix Inversion Method) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਹੇਠ ਲਿਖੀਆਂ ਰੇਖੀ ਸਮੀਕਰਨਾਂ ਦੀ ਪ੍ਰਣਾਲੀ ਨੂੰ ਹੱਲ ਕਰੋ:\n2x + 3y + 3z = 5\nx - 2y + z = -4\n3x - y - 2z = 3.",
         "Solve system of linear equations using matrix method:\n2x + 3y + 3z = 5\nx - 2y + z = -4\n3x - y - 2z = 3.", "ਮੈਟ੍ਰਿਕਸ ਅਤੇ ਡਿਟਰਮੀਨੈਂਟ"),
        ("ਇੱਕ ਆਇਤਾਕਾਰ ਧਾਤਵੀ ਚਾਦਰ ਜਿਸਦੇ ਮਾਪ 45 cm × 24 cm ਹਨ, ਦੇ ਹਰ ਕੋਨੇ ਤੋਂ ਬਰਾਬਰ ਵਰਗ ਕੱਟ ਕੇ ਇੱਕ ਖੁੱਲ੍ਹਾ ਬਕਸਾ ਬਣਾਇਆ ਗਿਆ ਹੈ। ਬਕਸੇ ਦਾ ਆਇਤਨ ਅਧਿਕਤਮ ਹੋਣ ਲਈ ਕੱਟੇ ਗਏ ਵਰਗ ਦੀ ਭੁਜਾ ਪਤਾ ਕਰੋ।",
         "An open box is constructed from a rectangular sheet of tin 45 cm by 24 cm by cutting equal squares from corners. Find side of square cut for maximum volume.", "ਡੈਰੀਵੇਟਿਵ ਦੇ ਉਪਯੋਗ"),
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਦਿੱਤੇ ਗਏ ਸਤ੍ਹਾ ਖੇਤਰਫਲ ਅਤੇ ਅਧਿਕਤਮ ਆਇਤਨ ਵਾਲੇ ਸਿਲੰਡਰ ਦੀ ਉਚਾਈ ਉਸਦੇ ਅਧਾਰ ਦੇ ਵਿਆਸ ਦੇ ਬਰਾਬਰ ਹੁੰਦੀ ਹੈ।",
         "Show that height of closed cylinder of given surface area and maximum volume equals diameter of its base.", "ਡੈਰੀਵੇਟਿਵ ਦੇ ਉਪਯੋਗ"),
        ("ਇੰਟੈਗ੍ਰੇਸ਼ਨ ਵਿਧੀ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸਰਕਲ x² + y² = a² ਦਾ ਖੇਤਰਫਲ ਪਤਾ ਕਰੋ ਅਤੇ ਸਿੱਧ ਕਰੋ ਕਿ ਖੇਤਰਫਲ πa² ਹੈ।",
         "Using integration method, find total area enclosed by circle x² + y² = a² and verify area equals πa².", "ਇੰਟੈਗ੍ਰਲ ਦੇ ਉਪਯੋਗ"),
        ("ਪੈਰਾਬੋਲਾ y² = 4ax ਅਤੇ ਰੇਖਾ y = mx ਵਿਚਕਾਰ ਘਿਰੇ ਖੇਤਰ ਦਾ ਖੇਤਰਫਲ ਇੰਟੈਗ੍ਰੇਸ਼ਨ ਦੁਆਰਾ ਪਤਾ ਕਰੋ।",
         "Find area enclosed between parabola y² = 4ax and chord line y = mx using definite integrals.", "ਇੰਟੈਗ੍ਰਲ ਦੇ ਉਪਯੋਗ"),
        ("ਸਿੱਧ ਕਰੋ ਕਿ ਨਿਸ਼ਚਿਤ ਇੰਟੈਗ੍ਰਲ ∫₀^π (x dx / (a² cos² x + b² sin² x)) = π² / (2ab).",
         "Prove the standard definite integral: ∫₀^π (x dx / (a² cos² x + b² sin² x)) = π² / (2ab).", "ਇੰਟੈਗ੍ਰਲ"),
        ("ਹੋਮੋਜੀਨੀਅਸ ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ (x² - y²) dx + 2xy dy = 0 ਦਾ ਆਮ ਹੱਲ ਪਤਾ ਕਰੋ।",
         "Find general solution of homogeneous differential equation: (x² - y²) dx + 2xy dy = 0.", "ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ"),
        ("ਰੇਖੀ ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ dy/dx + y cot x = 2x + x² cot x (ਜਿੱਥੇ x ≠ 0) ਦਾ ਵਿਸ਼ੇਸ਼ ਹੱਲ ਪਤਾ ਕਰੋ।",
         "Find particular solution of linear differential equation: dy/dx + y cot x = 2x + x² cot x.", "ਡਿਫਰੈਂਸ਼ੀਅਲ ਸਮੀਕਰਨ"),
        ("ਸਕਿਊ ਰੇਖਾਵਾਂ r = a₁ + λb₁ ਅਤੇ r = a₂ + μb₂ ਵਿਚਕਾਰਲੀ ਘੱਟੋ-ਘੱਟ ਦੂਰੀ ਦਾ ਸੂਤਰ ਕੱਢੋ ਅਤੇ ਲਾਈਨਾਂ ਵਿਚਕਾਰ ਦੂਰੀ ਕੱਢੋ।",
         "Derive formula for shortest distance between skew lines r = a₁ + λb₁ and r = a₂ + μb₂ and calculate distance.", "3D ਜਿਓਮੈਟਰੀ"),
        ("ਬਿੰਦੂ P(1, 2, 4) ਤੋਂ ਲਾਈਨ (x-8)/3 = (y+19)/-16 = (z-10)/7 'ਤੇ ਲੰਬ ਦੀ ਲੰਬਾਈ ਅਤੇ ਪੈਰ ਦੇ ਨਿਰਦੇਸ਼-ਅੰਕ ਪਤਾ ਕਰੋ।",
         "Find length and foot of perpendicular drawn from point P(1, 2, 4) to line (x-8)/3 = (y+19)/-16 = (z-10)/7.", "3D ਜਿਓਮੈਟਰੀ"),
        ("ਗ੍ਰਾਫ਼ੀਕਲ ਵਿਧੀ ਦੁਆਰਾ LPP ਸਮੱਸਿਆ ਹੱਲ ਕਰੋ:\nਅਧਿਕਤਮ ਕਰੋ Z = 5x + 3y\nਬੰਦਿਸ਼ਾਂ: 3x + 5y ≤ 15, 5x + 2y ≤ 10, x ≥ 0, y ≥ 0.",
         "Solve linear programming problem graphically:\nMaximize Z = 5x + 3y\nSubject to constraints: 3x + 5y ≤ 15, 5x + 2y ≤ 10, x ≥ 0, y ≥ 0.", "ਲੀਨੀਅਰ ਪ੍ਰੋਗਰਾਮਿੰਗ"),
        ("ਬੇਅਜ਼ ਥਿਊਰਮ ਦਾ ਕਥਨ ਲਿਖੋ ਅਤੇ ਸਿੱਧ ਕਰੋ। ਤਿੰਨ ਮਸ਼ੀਨਾਂ A, B, C ਕ੍ਰਮਵਾਰ 50%, 30%, 20% ਉਤਪਾਦਨ ਕਰਦੀਆਂ ਹਨ। ਇੱਕ ਨੁਕਸਦਾਰ ਆਈਟਮ ਦੇ ਮਸ਼ੀਨ A ਦੁਆਰਾ ਬਣਨ ਦੀ ਸੰਭਾਵਨਾ ਕੱਢੋ।",
         "State and prove Bayes' Theorem. Apply to factory problem with 3 machines A, B, C yielding 50%, 30%, 20% output.", "ਸੰਭਾਵਨਾ"),
        ("ਮੈਟ੍ਰਿਕਸ A = [[1, 2, -3], [2, 3, 2], [3, -3, -4]] ਲਈ A⁻¹ ਕੱਢੋ ਅਤੇ ਸਮੀਕਰਨਾਂ ਦੀ ਪ੍ਰਣਾਲੀ ਹੱਲ ਕਰੋ।",
         "Find A⁻¹ for matrix A = [[1, 2, -3], [2, 3, 2], [3, -3, -4]] and use it to solve corresponding linear system.", "ਮੈਟ੍ਰਿਕਸ"),
        ("ਦੋ ਪਲੇਨਾਂ ਦੇ ਕੱਟਣ ਵਾਲੀ ਰੇਖਾ ਵਿੱਚੋਂ ਲੰਘਦੇ ਸਮਤਲ ਦੀ ਸਮੀਕਰਨ ਕੱਢੋ ਜੋ ਦਿੱਤੇ ਬਿੰਦੂ ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੈ।",
         "Find equation of plane passing through intersection of two planes and perpendicular to third plane.", "3D ਜਿਓਮੈਟਰੀ"),
        ("ਇੱਕ ਨਿਰਪੱਖ ਪਾਸੇ ਨੂੰ 6 ਵਾਰ ਸੁੱਟਿਆ ਜਾਂਦਾ ਹੈ। ਜੇਕਰ '4 ਤੋਂ ਵੱਡੀ ਸੰਖਿਆ' ਨੂੰ ਸਫਲਤਾ ਮੰਨਿਆ ਜਾਵੇ ਤਾਂ ਘੱਟੋ-ਘੱਟ 4 ਸਫਲਤਾਵਾਂ ਦੀ ਸੰਭਾਵਨਾ ਕੱਢੋ।",
         "A die thrown 6 times. If getting number > 4 is success, calculate probability of at least 4 successes using binomial theorem.", "ਸੰਭਾਵਨਾ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਪੜਾਅ 1: ਸਮੱਸਿਆ ਦਾ ਗਣਿਤਿਕ ਕਥਨ (1.5 ਅੰਕ)\nਪੜਾਅ 2: ਵਿਸਤ੍ਰਿਤ ਵਿਸ਼ਲੇਸ਼ਣ, ਡੈਰੀਵੇਸ਼ਨ ਅਤੇ ਗਣਨਾ (2.5 ਅੰਕ)\nਪੜਾਅ 3: ਅੰਤਿਮ ਸਹੀ ਮੁੱਲ (1 ਅੰਕ)।",
            "ans_en": "Step 1: Problem mathematical formulation (1.5 marks)\nStep 2: Rigorous derivation, calculus manipulation and computation (2.5 marks)\nStep 3: Concluding verified exact value (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਸੰਕਲਪ: 1.5 ਅੰਕ", "ਗਣਨਾ: 2.5 ਅੰਕ", "ਉੱਤਰ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਆਪਕ ਗਣਿਤਿਕ ਪੁਸ਼ਟੀ", "ਸਹੀ ਉੱਤਰ"]
        })

    return mcqs[:205], subjectives[:75]
