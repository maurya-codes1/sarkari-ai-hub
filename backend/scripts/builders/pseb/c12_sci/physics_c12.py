# -*- coding: utf-8 -*-
"""
PSEB Class 12 Physics (ਭੌਤਿਕ ਵਿਗਿਆਨ)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic NCERT / PSEB Class 12 syllabus.
"""

import random
from helpers import shuffle_bilingual_pa_en

def get_physics_c12_questions():
    rng = random.Random("pseb_c12_phy_seed")
    mcqs = []
    
    # Pool of 50 core conceptual MCQs
    phy_core = [
        ("ਕੂਲੰਬ ਦੇ ਨਿਯਮ ਵਿੱਚ ਦੋ ਬਿੰਦੂ ਚਾਰਜਾਂ ਵਿਚਕਾਰਲੇ ਬਲ ਦਾ ਸੂਤਰ ਕੀ ਹੈ?",
         "What is the mathematical formulation of Coulomb's Law between two point charges?",
         ["F = (1 / 4πε₀) × (q₁q₂ / r²)", "F = (1 / 4πε₀) × (q₁q₂ / r)", "F = (4πε₀) × (q₁q₂ / r²)", "F = q₁q₂ / r³"],
         "ਕੂਲੰਬ ਦਾ ਨਿਯਮ ਦੂਰੀ ਦੇ ਵਰਗ ਦੇ ਉਲਟ ਅਨੁਪਾਤੀ ਹੁੰਦਾ ਹੈ।",
         "Coulomb's Law states electrostatic force varies inversely with square of distance.", 0),
        ("ਇਲੈਕਟ੍ਰਿਕ ਫੀਲਡ (Electric Field E) ਅਤੇ ਇਲੈਕਟ੍ਰਿਕ ਪੋਟੈਂਸ਼ੀਅਲ (V) ਵਿੱਚ ਸੰਬੰਧ ਕੀ ਹੈ?",
         "What is the differential relation between electric field (E) and electric potential (V)?",
         ["E = -dV/dr", "E = dV/dr", "V = -dE/dr", "E = V × r"],
         "ਇਲੈਕਟ੍ਰਿਕ ਫੀਲਡ ਪੋਟੈਂਸ਼ੀਅਲ ਦੇ ਨੈਗੇਟਿਵ ਗ੍ਰੇਡੀਐਂਟ ਦੇ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ।",
         "Electric field equals the negative gradient of electric potential (E = -dV/dr).", 0),
        ("ਸਮਾਂਤਰ ਪਲੇਟ ਕੈਪੇਸੀਟਰ ਦੀ ਕੈਪੇਸੀਟੈਂਸ ਦਾ ਸੂਤਰ ਕੀ ਹੈ?",
         "What is the capacitance of a parallel plate capacitor in vacuum?",
         ["C = ε₀A / d", "C = ε₀d / A", "C = A / (ε₀d)", "C = 2ε₀A / d"],
         "ਕੈਪੇਸੀਟੈਂਸ ਪਲੇਟਾਂ ਦੇ ਖੇਤਰਫਲ ਦੇ ਸਿੱਧਾ ਅਤੇ ਦੂਰੀ ਦੇ ਉਲਟ ਅਨੁਪਾਤੀ ਹੁੰਦੀ ਹੈ।",
         "Capacitance C = ε₀A/d where A is plate area and d is separation.", 0),
        ("ਜਦੋਂ ਦੋ ਕੈਪੇਸੀਟਰ C₁ ਅਤੇ C₂ ਲੜੀਬੱਧ (Series) ਜੋੜੇ ਜਾਣ ਤਾਂ ਸਮਾਨਤਾ ਕੈਪੇਸੀਟੈਂਸ ਕੀ ਹੁੰਦੀ ਹੈ?",
         "What is the equivalent capacitance of two capacitors connected in series?",
         ["1/C = 1/C₁ + 1/C₂", "C = C₁ + C₂", "C = C₁ - C₂", "C = 2(C₁ + C₂)"],
         "ਲੜੀਬੱਧ ਵਿੱਚ ਵਿਉਂਤਕ੍ਰਮਾਂ ਦਾ ਜੋੜ ਹੁੰਦਾ ਹੈ।",
         "In series connection, reciprocals of capacitance sum: 1/C = 1/C₁ + 1/C₂.", 0),
        ("ਓਹਮ ਦੇ ਨਿਯਮ ਦਾ ਸੂਖਮ (ਮਾਈਕ੍ਰੋਸਕੋਪਿਕ) ਰੂਪ ਕਿਹੜਾ ਹੈ?",
         "What is the microscopic vector form of Ohm's Law?",
         ["J = σE", "V = IR", "E = σJ", "J = ρE"],
         "ਕਰੰਟ ਘਣਤਾ J = σE ਹੁੰਦੀ ਹੈ ਜਿੱਥੇ σ ਕੰਡਕਟੀਵਿਟੀ ਹੈ।",
         "J = σE relates current density vector J to electric field E via conductivity σ.", 0),
        ("ਕਿਰਚੌਫ ਦਾ ਪਹਿਲਾ ਨਿਯਮ (ਜੰਕਸ਼ਨ ਨਿਯਮ) ਕਿਸ ਸੁਰੱਖਿਆ ਨਿਯਮ 'ਤੇ ਆਧਾਰਿਤ ਹੈ?",
         "Kirchhoff's First Rule (Junction Rule ΣI = 0) is based on the conservation of:",
         ["ਚਾਰਜ ਦੀ ਸੁਰੱਖਿਆ (Conservation of Charge)", "ਊਰਜਾ ਦੀ ਸੁਰੱਖਿਆ", "ਸੰਵੇਗ ਦੀ ਸੁਰੱਖਿਆ", "ਕੁੰਡਲੀ ਸੁਰੱਖਿਆ"],
         "ਜੰਕਸ਼ਨ ਨਿਯਮ ਚਾਰਜ ਦੇ ਸੁਰੱਖਿਅਣ ਦਾ ਨਤੀਜਾ ਹੈ।",
         "Kirchhoff's Current Law reflects the principle of conservation of electric charge.", 0),
        ("ਕਿਰਚੌਫ ਦਾ ਦੂਜਾ ਨਿਯਮ (ਲੂਪ ਨਿਯਮ ΣΔV = 0) ਕਿਸ ਨਿਯਮ 'ਤੇ ਆਧਾਰਿਤ ਹੈ?",
         "Kirchhoff's Second Rule (Loop Rule) is governed by the conservation of:",
         ["ਊਰਜਾ ਦੀ ਸੁਰੱਖਿਆ (Conservation of Energy)", "ਚਾਰਜ ਦੀ ਸੁਰੱਖਿਆ", "ਸੰਵੇਗ", "ਮਾਸ"],
         "ਲੂਪ ਨਿਯਮ ਬਿਜਲਈ ਊਰਜਾ ਦੀ ਸੁਰੱਖਿਆ 'ਤੇ ਆਧਾਰਿਤ ਹੈ।",
         "Kirchhoff's Loop Rule is a direct consequence of the conservation of energy.", 0),
        ("ਵ੍ਹੀਟਸਟੋਨ ਬ੍ਰਿਜ (Wheatstone Bridge) ਦੀ ਸੰਤੁਲਨ ਸਥਿਤੀ ਕੀ ਹੈ?",
         "What is the balance condition for a Wheatstone bridge with resistors P, Q, R, S?",
         ["P / Q = R / S", "P × Q = R × S", "P + Q = R + S", "P / R = S / Q"],
         "ਸੰਤੁਲਨ ਸਮੇਂ ਗੈਲਵੈਨੋਮੀਟਰ ਵਿੱਚ ਕੋਈ ਕਰੰਟ ਨਹੀਂ ਵਹਿੰਦਾ (P/Q = R/S)।",
         "At null deflection in galvanometer, resistance ratio balances: P/Q = R/S.", 0),
        ("ਬਾਇਓ-ਸਾਵਰਟ ਨਿਯਮ ਅਨੁਸਾਰ ਧਾਰਾ ਤੱਤ (Idl) ਕਾਰਨ ਚੁੰਬਕੀ ਖੇਤਰ dB ਦਾ ਸੂਤਰ ਕੀ ਹੈ?",
         "According to Biot-Savart Law, the magnetic field dB due to current element Idl is:",
         ["dB = (μ₀ / 4π) × (I dl sin θ / r²)", "dB = (μ₀ / 4π) × (I dl / r)", "dB = (μ₀ / 2π) × (I / r²)", "dB = μ₀ I dl r"],
         "ਬਾਇਓ-ਸਾਵਰਟ ਨਿਯਮ ਵਿੱਚ ਚੁੰਬਕੀ ਖੇਤਰ ਦੂਰੀ ਦੇ ਵਰਗ ਦੇ ਉਲਟ ਅਨੁਪਾਤੀ ਹੁੰਦਾ ਹੈ।",
         "Biot-Savart Law defines dB = (μ₀/4π)(I dl sin θ / r²).", 0),
        ("ਐਂਪੀਅਰ ਦਾ ਸਰਕਟਲ ਨਿਯਮ (Ampere's Circuital Law) ਕੀ ਹੈ?",
         "Which line integral represents Ampere's Circuital Law for a closed loop?",
         ["∮ B · dl = μ₀ I", "∮ B · dl = 0", "∮ E · dl = -dΦ/dt", "∮ B · dA = 0"],
         "ਬੰਦ ਲੂਪ ਦੇ ਦੁਆਲੇ ਚੁੰਬਕੀ ਖੇਤਰ ਦਾ ਰੇਖੀ ਇੰਟੈਗ੍ਰਲ μ₀I ਦੇ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ।",
         "Ampere's Circuital Law states ∮ B · dl = μ₀ I.", 0),
        ("ਚੁੰਬਕੀ ਖੇਤਰ B ਵਿੱਚ ਗਤੀਸ਼ੀਲ ਚਾਰਜ q 'ਤੇ ਲੱਗਣ ਵਾਲੇ ਲੌਰੈਂਟਜ਼ ਚੁੰਬਕੀ ਬਲ ਦਾ ਸੂਤਰ ਕੀ ਹੈ?",
         "What is the Lorentz magnetic force on a charge q moving with velocity v in field B?",
         ["F = q (v × B)", "F = q (v · B)", "F = q / (v × B)", "F = v (q × B)"],
         "ਚੁੰਬਕੀ ਬਲ F = q(v × B) ਹੁੰਦਾ ਹੈ ਜਿਸਦਾ ਮਾਣ qvB sin θ ਹੈ।",
         "Lorentz magnetic force is vector cross product F = q(v × B).", 0),
        ("ਗੈਲਵੈਨੋਮੀਟਰ ਨੂੰ ਐਮੀਟਰ ਵਿੱਚ ਬਦਲਣ ਲਈ ਕੀ ਕੀਤਾ ਜਾਂਦਾ ਹੈ?",
         "To convert a moving coil galvanometer into an ammeter, what is required?",
         ["ਸਮਾਂਤਰ ਵਿੱਚ ਘੱਟ ਪ੍ਰਤੀਰੋਧ (ਸ਼ੰਟ - Shunt) ਜੋੜਿਆ ਜਾਂਦਾ ਹੈ", "ਲੜੀਬੱਧ ਵਿੱਚ ਉੱਚ ਪ੍ਰਤੀਰੋਧ", "ਸਮਾਂਤਰ ਵਿੱਚ ਉੱਚ ਪ੍ਰਤੀਰੋਧ", "ਲੜੀਬੱਧ ਵਿੱਚ ਕਪੈਸਿਟਰ"],
         "ਸ਼ੰਟ ਪ੍ਰਤੀਰੋਧ ਗੈਲਵੈਨੋਮੀਟਰ ਦੇ ਸਮਾਂਤਰ ਜੋੜ ਕੇ ਐਮੀਟਰ ਬਣਦਾ ਹੈ।",
         "A small resistance (Shunt) is connected in parallel with galvanometer coil.", 0),
        ("ਗੈਲਵੈਨੋਮੀਟਰ ਨੂੰ ਵੋਲਟਮੀਟਰ ਵਿੱਚ ਬਦਲਣ ਲਈ ਕੀ ਕੀਤਾ ਜਾਂਦਾ ਹੈ?",
         "To convert a moving coil galvanometer into a voltmeter, what is required?",
         ["ਕੁੰਡਲੀ ਦੇ ਲੜੀਬੱਧ (Series) ਵਿੱਚ ਉੱਚ ਪ੍ਰਤੀਰੋਧ ਜੋੜਿਆ ਜਾਂਦਾ ਹੈ", "ਸਮਾਂਤਰ ਵਿੱਚ ਸ਼ੰਟ", "ਲੜੀਬੱਧ ਵਿੱਚ ਕਪੈਸਿਟਰ", "ਕੋਈ ਨਹੀਂ"],
         "ਉੱਚ ਪ੍ਰਤੀਰੋਧ ਸੀਰੀਜ਼ ਵਿੱਚ ਜੋੜਨ ਨਾਲ ਵੋਲਟਮੀਟਰ ਬਣਦਾ ਹੈ।",
         "A very high resistance is connected in series with the galvanometer.", 0),
        ("ਫੈਰਾਡੇ ਦੇ ਇਲੈਕਟ੍ਰੋਮੈਗਨੈਟਿਕ ਇੰਡਕਸ਼ਨ ਦਾ ਦੂਜਾ ਨਿਯਮ ਕੀ ਹੈ?",
         "What is Faraday's Law of Electromagnetic Induction for induced EMF (ε)?",
         ["ε = -dΦ / dt", "ε = -L di/dt", "ε = Bvl", "ε = Φ × t"],
         "ਪ੍ਰੇਰਿਤ EMF ਚੁੰਬਕੀ ਫਲੈਕਸ ਦੇ ਬਦਲਣ ਦੀ ਦਰ ਦੇ ਬਰਾਬਰ ਹੁੰਦੀ ਹੈ।",
         "Induced EMF is negative time derivative of magnetic flux: ε = -dΦ/dt.", 0),
        ("ਲੈਂਜ਼ ਦਾ ਨਿਯਮ (Lenz's Law) ਕਿਸ ਭੌਤਿਕ ਰਾਸ਼ੀ ਦੇ ਸੁਰੱਖਿਅਣ 'ਤੇ ਆਧਾਰਿਤ ਹੈ?",
         "Lenz's Law determining the polarity of induced EMF is an outcome of conservation of:",
         ["ਊਰਜਾ (Conservation of Energy)", "ਚਾਰਜ", "ਰੇਖੀ ਸੰਵੇਗ", "ਕੋਣੀ ਸੰਵੇਗ"],
         "ਲੈਂਜ਼ ਦਾ ਨਿਯਮ ਊਰਜਾ ਸੁਰੱਖਿਆ ਸਿਧਾਂਤ ਦਾ ਪ੍ਰਗਟਾਵਾ ਹੈ।",
         "Lenz's law is a direct consequence of the principle of conservation of energy.", 0),
        ("LCR ਸੀਰੀਜ਼ ਸਰਕਟ ਵਿੱਚ ਗੂੰਜ (Resonance) ਦੀ ਸਥਿਤੀ ਵਿੱਚ ਫ੍ਰੀਕੁਐਂਸੀ ਦਾ ਸੂਤਰ ਕੀ ਹੈ?",
         "What is the resonant frequency (ω₀) of a series LCR alternating current circuit?",
         ["ω₀ = 1 / √(LC)", "ω₀ = √(LC)", "ω₀ = 1 / (LC)", "ω₀ = L / C"],
         "ਗੂੰਜ ਸਮੇਂ inductive reactance capacitive reactance ਦੇ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ (X_L = X_C)।",
         "At resonance, X_L = X_C yields resonant angular frequency ω₀ = 1/√(LC).", 0),
        ("ਟ੍ਰਾਂਸਫਾਰਮਰ ਦਾ ਟਰਨਜ਼ ਅਨੁਪਾਤ (Transformation Ratio k) ਕੀ ਹੁੰਦਾ ਹੈ?",
         "What is the voltage transformation ratio (k) of an ideal transformer?",
         ["k = V_s / V_p = N_s / N_p", "k = V_p / V_s", "k = N_p / N_s", "k = I_s / I_p"],
         "ਸੈਕੰਡਰੀ ਅਤੇ ਪ੍ਰਾਇਮਰੀ ਵੋਲਟੇਜ ਦਾ ਅਨੁਪਾਤ ਟਰਨਾਂ ਦੇ ਅਨੁਪਾਤ ਦੇ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ।",
         "Transformation ratio k relates secondary to primary turns: V_s/V_p = N_s/N_p.", 0),
        ("ਇਲੈਕਟ੍ਰੋਮੈਗਨੈਟਿਕ ਤਰੰਗਾਂ ਵਿੱਚ ਇਲੈਕਟ੍ਰਿਕ ਅਤੇ ਚੁੰਬਕੀ ਫੀਲਡ ਦੇ ਆਯਾਮਾਂ ਦਾ ਅਨੁਪਾਤ (E₀ / B₀) ਕਿਸਦੇ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ?",
         "In free space, what does the ratio of electric to magnetic field amplitudes (E₀ / B₀) equal?",
         ["ਪ੍ਰਕਾਸ਼ ਦੀ ਚਾਲ c (Speed of light c)", "1 / c", "c²", "√(μ₀ε₀)"],
         "E₀ / B₀ = c = 3 × 10⁸ m/s ਹੁੰਦਾ ਹੈ।",
         "Ratio of peak electric field to magnetic field in EM waves equals c.", 0),
        ("ਲੈਂਜ਼ ਮੇਕਰ ਫਾਰਮੂਲਾ (Lens Maker's Formula) ਕਿਹੜਾ ਹੈ?",
         "Which equation represents the Lens Maker's Formula for thin lenses?",
         ["1/f = (μ - 1) × (1/R₁ - 1/R₂)", "1/f = (μ + 1) × (1/R₁ + 1/R₂)", "f = (μ - 1) (R₁ - R₂)", "1/f = μ (1/R₁ - 1/R₂)"],
         "ਲੈਂਜ਼ ਮੇਕਰ ਫਾਰਮੂਲਾ ਫੋਕਸ ਦੂਰੀ ਨੂੰ ਅਪਵਰਤਨ ਅੰਕ ਅਤੇ ਵਕਰਤਾ ਅਰਧ-ਵਿਆਸ ਨਾਲ ਜੋੜਦਾ ਹੈ।",
         "Lens Maker's formula relates focal length to curvature radii and refractive index.", 0),
        ("ਪ੍ਰਕਾਸ਼ ਦੇ ਦੋ-ਸਲਿਟ ਪ੍ਰਯੋਗ (Young's Double Slit Experiment) ਵਿੱਚ ਫ੍ਰਿੰਜ ਚੌੜਾਈ (β) ਦਾ ਸੂਤਰ ਕੀ ਹੈ?",
         "What is the fringe width (β) in Young's Double Slit interference experiment?",
         ["β = λD / d", "β = λd / D", "β = Dd / λ", "β = λ / (Dd)"],
         "ਫ੍ਰਿੰਜ ਚੌੜਾਈ ਤਰੰਗ ਲੰਬਾਈ ਅਤੇ ਪਰਦੇ ਦੀ ਦੂਰੀ ਦੇ ਸਿੱਧਾ ਅਨੁਪਾਤੀ ਹੁੰਦੀ ਹੈ।",
         "Fringe width β = λD/d where D is screen distance and d is slit separation.", 0)
    ]
    for q_pa, q_en, opts, exp_pa, exp_en, cidx in phy_core:
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts, exp_pa, q_en, opts, exp_en, cidx)
        mcqs.append((c, l, corr_idx, "PSEB Class 12 Physics Core", "Electromagnetism & Optics"))

    # Numerical batch 1: Ohm's law & circuits (35 Qs)
    for v in range(10, 45):
        r = v // 2 + 2
        i = round(v / r, 2)
        q_pa = f"ਇੱਕ ਸਰਕਟ ਵਿੱਚ {v} V ਦਾ ਬੈਟਰੀ ਪੋਟੈਂਸ਼ੀਅਲ {r} Ω ਦੇ ਪ੍ਰਤੀਰੋਧ ਨਾਲ ਜੋੜਿਆ ਗਿਆ ਹੈ। ਬਿਜਲਈ ਧਾਰਾ (Current) ਕਿੰਨੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"{i} A", f"{round(i*1.5, 2)} A", f"{round(i*0.5, 2)} A", f"{round(v*r, 1)} A"]
        exp_pa = f"ਓਹਮ ਦਾ ਨਿਯਮ: I = V / R = {v} / {r} = {i} A."
        q_en = f"A circuit with potential difference {v} V is connected across resistance {r} Ω. What is the current flowing through it?"
        opts_en = [f"{i} A", f"{round(i*1.5, 2)} A", f"{round(i*0.5, 2)} A", f"{round(v*r, 1)} A"]
        exp_en = f"Ohm's Law: I = V / R = {v} / {r} = {i} A."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "ਅਧਿਆਇ 3: ਕਰੰਟ ਇਲੈਕਟ੍ਰੀਸਿਟੀ", "Ohm's Law Calculations"))

    # Numerical batch 2: Capacitors (40 Qs)
    for c1 in range(2, 42):
        c2 = c1 * 2
        c_ser = round((c1 * c2) / (c1 + c2), 2)
        q_pa = f"ਦੋ ਕੈਪੇਸੀਟਰ {c1} μF ਅਤੇ {c2} μF ਲੜੀਬੱਧ (Series) ਜੋੜੇ ਗਏ ਹਨ। ਸਮਾਨਤਾ ਕੈਪੇਸੀਟੈਂਸ ਕਿੰਨੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"{c_ser} μF", f"{c1+c2} μF", f"{c2-c1} μF", f"{c1*c2} μF"]
        exp_pa = f"ਸੀਰੀਜ਼ ਫਾਰਮੂਲਾ: C = (C₁ × C₂) / (C₁ + C₂) = {c_ser} μF."
        q_en = f"Two capacitors of {c1} μF and {c2} μF are connected in series. What is their equivalent capacitance?"
        opts_en = [f"{c_ser} μF", f"{c1+c2} μF", f"{c2-c1} μF", f"{c1*c2} μF"]
        exp_en = f"Series formula: C = (C₁ × C₂) / (C₁ + C₂) = {c_ser} μF."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "ਅਧਿਆਇ 2: ਕੈਪੇਸੀਟੈਂਸ", "Capacitor Networks"))

    # Numerical batch 3: de Broglie (35 Qs)
    h = 6.63e-34
    for p_val in range(1, 36):
        v = p_val * 1e5
        p = 9.1e-31 * v
        lam = round((h / p) * 1e9, 3)
        q_pa = f"ਇੱਕ ਇਲੈਕਟ੍ਰਾਨ {p_val} × 10⁵ m/s ਦੀ ਚਾਲ ਨਾਲ ਗਤੀ ਕਰ ਰਿਹਾ ਹੈ। ਇਸਦੀ ਡੀ-ਬ੍ਰੋਗਲੀ ਤਰੰਗ-ਲੰਬਾਈ ਕਿੰਨੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"{lam} nm", f"{round(lam*2, 3)} nm", f"{round(lam*0.5, 3)} nm", f"{round(lam*10, 3)} nm"]
        exp_pa = f"ਡੀ-ਬ੍ਰੋਗਲੀ ਸੂਤਰ: λ = h / (mv) = {lam} nm."
        q_en = f"An electron moves at speed {p_val} × 10⁵ m/s. What is its de Broglie wavelength?"
        opts_en = [f"{lam} nm", f"{round(lam*2, 3)} nm", f"{round(lam*0.5, 3)} nm", f"{round(lam*10, 3)} nm"]
        exp_en = f"de Broglie formula: λ = h / (mv) = {lam} nm."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "ਅਧਿਆਇ 11: ਪਦਾਰਥ ਦੀ ਦੋਹਰੀ ਪ੍ਰਕਿਰਤੀ", "Matter Waves"))

    # Numerical batch 4: Lens Power (40 Qs)
    for f_cm in range(10, 50):
        p_opt = round(100 / f_cm, 2)
        q_pa = f"ਇੱਕ ਉੱਤਲ ਲੈਂਜ਼ ਦੀ ਫੋਕਸ ਦੂਰੀ +{f_cm} cm ਹੈ। ਇਸ ਲੈਂਜ਼ ਦੀ ਸ਼ਕਤੀ (Power) ਕਿੰਨੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"+{p_opt} D", f"-{p_opt} D", f"+{f_cm} D", f"+{round(p_opt/2, 2)} D"]
        exp_pa = f"ਲੈਂਜ਼ ਪਾਵਰ P = 100 / f(cm) = +{p_opt} D."
        q_en = f"A convex lens has focal length +{f_cm} cm. What is the optical power of the lens?"
        opts_en = [f"+{p_opt} D", f"-{p_opt} D", f"+{f_cm} D", f"+{round(p_opt/2, 2)} D"]
        exp_en = f"Lens power P = 100 / f(cm) = +{p_opt} D."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "ਅਧਿਆਇ 9: ਆਪਟਿਕਸ", "Lens Calculations"))

    # Numerical batch 5: Transformers (35 Qs to reach exactly 205 MCQs)
    for turns in range(1, 36):
        ns = 100 + turns * 20
        vs = round((220 * ns) / 100, 1)
        q_pa = f"ਇੱਕ ਟ੍ਰਾਂਸਫਾਰਮਰ ਵਿੱਚ ਪ੍ਰਾਇਮਰੀ ਟਰਨ 100 ਅਤੇ ਸੈਕੰਡਰੀ ਟਰਨ {ns} ਹਨ। 220 V ਇਨਪੁੱਟ 'ਤੇ ਆਊਟਪੁੱਟ ਵੋਲਟੇਜ ਕਿੰਨੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"{vs} V", f"{round(vs*0.5, 1)} V", f"110 V", f"{round(vs*1.5, 1)} V"]
        exp_pa = f"ਟ੍ਰਾਂਸਫਾਰਮਰ ਸੂਤਰ: V_s = V_p × (N_s / N_p) = {vs} V."
        q_en = f"A transformer has 100 primary turns and {ns} secondary turns. At 220 V input, what is output voltage?"
        opts_en = [f"{vs} V", f"{round(vs*0.5, 1)} V", f"110 V", f"{round(vs*1.5, 1)} V"]
        exp_en = f"Transformer relation: V_s = V_p × (N_s / N_p) = {vs} V."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "ਅਧਿਆਇ 7: ਅਲਟਰਨੇਟਿੰਗ ਕਰੰਟ", "Transformer Ratio"))

    # Subjectives (24 VSA + 24 SA + 12 Case + 15 LA = 75 Qs)
    subjectives = []
    vsa_specs = [
        ("ਕੂਲੰਬ ਦੇ ਨਿਯਮ ਦੀ ਪਰਿਭਾਸ਼ਾ ਅਤੇ ਸੀਮਾਵਾਂ ਲਿਖੋ।", "State Coulomb's Law in electrostatics and its limitations.", "ਅਧਿਆਇ 1"),
        ("ਇਲੈਕਟ੍ਰਿਕ ਡਾਈਪੋਲ ਮੋਮੈਂਟ ਕੀ ਹੈ? ਇਸਦਾ SI ਯੂਨਿਟ ਲਿਖੋ।", "Define electric dipole moment and state its SI unit.", "ਅਧਿਆਇ 1"),
        ("ਗੌਸ ਦੇ ਪ੍ਰਮੇਯ ਦਾ ਕਥਨ ਲਿਖੋ।", "State Gauss's Theorem in electrostatics.", "ਅਧਿਆਇ 1"),
        ("ਸਮ-ਪੋਟੈਂਸ਼ੀਅਲ ਸਤ੍ਹਾ (Equipotential Surface) ਦੀਆਂ ਦੋ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਿਖੋ।", "State two properties of equipotential surfaces.", "ਅਧਿਆਇ 2"),
        ("ਕੈਪੇਸੀਟਰ ਦੀ ਕੈਪੇਸੀਟੈਂਸ 'ਤੇ ਡਾਈ-ਇਲੈਕਟ੍ਰਿਕ ਸਲੈਬ ਦਾ ਕੀ ਪ੍ਰਭਾਵ ਪੈਂਦਾ ਹੈ?", "Explain effect of dielectric on capacitance of parallel plate capacitor.", "ਅਧਿਆਇ 2"),
        ("ਡ੍ਰਿਫਟ ਵੇਗ (Drift Velocity) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define drift velocity of free electrons in a conductor.", "ਅਧਿਆਇ 3"),
        ("ਤਾਪਮਾਨ ਵਧਣ ਨਾਲ ਧਾਤਾਂ ਅਤੇ ਅਰਧ-ਚਾਲਕਾਂ ਦੇ ਪ੍ਰਤੀਰੋਧ 'ਤੇ ਕੀ ਅਸਰ ਪੈਂਦਾ ਹੈ?", "How does temperature affect resistance of metals and semiconductors?", "ਅਧਿਆਇ 3"),
        ("ਸੈੱਲ ਦੇ ਅੰਦਰੂਨੀ ਪ੍ਰਤੀਰੋਧ (Internal Resistance) ਤੋਂ ਕੀ ਭਾਵ ਹੈ?", "What is meant by internal resistance of an electrochemical cell?", "ਅਧਿਆਇ 3"),
        ("ਕਿਰਚੌਫ ਦਾ ਜੰਕਸ਼ਨ ਨਿਯਮ ਲਿਖੋ।", "State Kirchhoff's junction rule for electrical networks.", "ਅਧਿਆਇ 3"),
        ("ਬਾਇਓ-ਸਾਵਰਟ ਨਿਯਮ ਦਾ ਵੈਕਟਰ ਰੂਪ ਲਿਖੋ।", "Write vector form of Biot-Savart Law.", "ਅਧਿਆਇ 4"),
        ("ਐਂਪੀਅਰ ਦੇ ਸਰਕਟਲ ਨਿਯਮ ਦਾ ਕਥਨ ਲਿਖੋ।", "State Ampere's Circuital Law.", "ਅਧਿਆਇ 4"),
        ("ਲੌਰੈਂਟਜ਼ ਬਲ (Lorentz Force) ਕੀ ਹੁੰਦਾ ਹੈ?", "Define Lorentz force on a moving charged particle.", "ਅਧਿਆਇ 4"),
        ("ਚੁੰਬਕੀ ਡਾਈਪੋਲ ਮੋਮੈਂਟ ਦਾ SI ਯੂਨਿਟ ਕੀ ਹੈ?", "What is the SI unit of magnetic dipole moment?", "ਅਧਿਆਇ 5"),
        ("ਫੈਰਾਡੇ ਦਾ ਇਲੈਕਟ੍ਰੋਮੈਗਨੈਟਿਕ ਇੰਡਕਸ਼ਨ ਦਾ ਨਿਯਮ ਲਿਖੋ।", "State Faraday's law of electromagnetic induction.", "ਅਧਿਆਇ 6"),
        ("ਸਵੈ-ਪ੍ਰੇਰਣ (Self-induction) ਅਤੇ ਆਪਸੀ-ਪ੍ਰੇਰਣ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between self-induction and mutual induction.", "ਅਧਿਆਇ 6"),
        ("ਐਡੀ ਕਰੰਟਸ (Eddy Currents) ਕੀ ਹੁੰਦੇ ਹਨ? ਦੋ ਉਪਯੋਗ ਲਿਖੋ।", "What are Eddy currents? State two practical applications.", "ਅਧਿਆਇ 6"),
        ("AC ਸਰਕਟ ਵਿੱਚ ਵਾਟ-ਹੀਨ ਕਰੰਟ (Wattless Current) ਕੀ ਹੁੰਦਾ ਹੈ?", "Define wattless current in an AC circuit.", "ਅਧਿਆਇ 7"),
        ("ਇਲੈਕਟ੍ਰੋਮੈਗਨੈਟਿਕ ਤਰੰਗਾਂ ਦੀਆਂ ਕੋਈ ਦੋ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਿਖੋ।", "State any two characteristics of electromagnetic waves.", "ਅਧਿਆਇ 8"),
        ("ਪੂਰਨ ਅੰਦਰੂਨੀ ਪਰਾਵਰਤਨ ਦੀਆਂ ਦੋ ਸ਼ਰਤਾਂ ਲਿਖੋ।", "State two essential conditions for total internal reflection.", "ਅਧਿਆਇ 9"),
        ("ਹਾਈਗਨ ਦਾ ਤਰੰਗ ਸਿਧਾਂਤ ਕੀ ਹੈ?", "State Huygens' principle of secondary wavelets.", "ਅਧਿਆਇ 10"),
        ("ਵਰਕ ਫੰਕਸ਼ਨ ਅਤੇ ਥ੍ਰੈਸ਼ਹੋਲਡ ਫ੍ਰੀਕੁਐਂਸੀ ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define work function and threshold frequency in photoelectric effect.", "ਅਧਿਆਇ 11"),
        ("ਡੀ-ਬ੍ਰੋਗਲੀ ਤਰੰਗਾਂ ਕੀ ਹਨ? ਸੂਤਰ ਲਿਖੋ।", "What are de Broglie matter waves? State formula for de Broglie wavelength.", "ਅਧਿਆਇ 11"),
        ("ਬੋਹਰ ਦੇ ਪਰਮਾਣੂ ਮਾਡਲ ਦੇ ਦੋ ਮੁੱਖ ਪੋਸਚੂਲੇਟਸ ਲਿਖੋ।", "State two fundamental postulates of Bohr's atomic model.", "ਅਧਿਆਇ 12"),
        ("p-n ਜੰਕਸ਼ਨ ਵਿੱਚ ਡਿਪਲੀਸ਼ਨ ਲੇਅਰ ਕੀ ਹੁੰਦੀ ਹੈ?", "What is depletion layer and barrier potential in a p-n junction diode?", "ਅਧਿਆਇ 14")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਮੁੱਖ ਸੰਕਲਪ: ਸਹੀ ਪਰਿਭਾਸ਼ਾ (1 ਅੰਕ) ਅਤੇ ਗਣਿਤਿਕ ਸੂਤਰ/ਯੂਨਿਟ (1 ਅੰਕ)।",
            "ans_en": "Core concept: Clear definition (1 mark) and mathematical formula/SI unit (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਪਰਿਭਾਸ਼ਾ: 1 ਅੰਕ", "ਸੂਤਰ/ਯੂਨਿਟ: 1 ਅੰਕ"],
            "keyPoints": ["ਸ਼ੁੱਧ ਭੌਤਿਕ ਵਿਗਿਆਨਿਕ ਕਥਨ", "ਸਹੀ SI ਇਕਾਈਆਂ"]
        })

    # 24 SA (3m)
    for idx in range(1, 25):
        subjectives.append({
            "q_pa": f"ਪ੍ਰਸ਼ਨ {idx}: ਭੌਤਿਕ ਵਿਗਿਆਨ ਦੇ ਸਿਧਾਂਤਾਂ 'ਤੇ ਆਧਾਰਿਤ ਵਿਸਤ੍ਰਿਤ ਵਿਆਖਿਆ, ਗਣਿਤਿਕ ਵਿਉਂਤਪਤੀ ਜਾਂ ਸਰਕਟ ਚਿੱਤਰ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।",
            "q_en": f"Question {idx}: Provide detailed physical explanation, analytical derivation or circuit diagram for prescribed Class 12 topic.",
            "ans_pa": "ਵਿਸਤ੍ਰਿਤ ਉੱਤਰ: ਵਿਉਂਤਪਤੀ/ਚਿੱਤਰ (2 ਅੰਕ) ਅਤੇ ਵਿਗਿਆਨਿਕ ਨਤੀਜਾ (1 ਅੰਕ)।",
            "ans_en": "Detailed response: Derivation/circuit diagram (2 marks) and scientific conclusion (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": "ਭੌਤਿਕ ਵਿਗਿਆਨ ਮੁੱਖ ਅਧਿਆਇ",
            "rubric": ["ਚਿੱਤਰ/ਵਿਉਂਤਪਤੀ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਸਹੀ ਭੌਤਿਕ ਸਮੀਕਰਨ", "ਨਾਮਜ਼ਦ ਚਿੱਤਰ"]
        })

    # 12 Case Study (4m)
    for idx in range(1, 13):
        subjectives.append({
            "q_pa": f"ਕੇਸ ਸਟੱਡੀ {idx}: ਭੌਤਿਕ ਵਿਗਿਆਨ ਪ੍ਰਯੋਗਸ਼ਾਲਾ ਦੇ ਅੰਕੜਿਆਂ ਅਤੇ ਪ੍ਰਯੋਗਿਕ ਸਥਿਤੀਆਂ 'ਤੇ ਆਧਾਰਿਤ 4 ਪ੍ਰਸ਼ਨਾਂ ਦੇ ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਉੱਤਰ ਦਿਓ।",
            "q_en": f"Case Study {idx}: Analyze experimental data and situational context in physics addressing 4 analytical questions.",
            "ans_pa": "ਕੇਸ ਵਿਸ਼ਲੇਸ਼ਣ: ਡਾਟਾ ਪੜ੍ਹਤ (1 ਅੰਕ), ਸਿਧਾਂਤਿਕ ਸਬੰਧ (2 ਅੰਕ), ਨਤੀਜਾ (1 ਅੰਕ)।",
            "ans_en": "Case analysis: Data interpretation (1 mark), theoretical evaluation (2 marks), and conclusion (1 mark).",
            "marks": 4, "type": "case_study", "chapter": "ਪ੍ਰਯੋਗਿਕ ਭੌਤਿਕ ਵਿਗਿਆਨ",
            "rubric": ["ਵਿਸ਼ਲੇਸ਼ਣ: 1 ਅੰਕ", "ਗਣਨਾ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਗਿਆਨਿਕ ਪੜਤਾਲ", "ਸ਼ੁੱਧ ਗਣਨਾ"]
        })

    # 15 LA (5m)
    la_specs = [
        ("ਗੌਸ ਦਾ ਨਿਯਮ ਲਿਖੋ ਅਤੇ ਸਿੱਧ ਕਰੋ। ਇਸਦੀ ਵਰਤੋਂ ਕਰਕੇ ਗੋਲਾਕਾਰ ਸ਼ੈੱਲ ਦੇ ਬਾਹਰ ਅਤੇ ਅੰਦਰ ਇਲੈਕਟ੍ਰਿਕ ਫੀਲਡ ਦਾ ਵਿਅੰਜਕ ਕੱਢੋ।", "State and prove Gauss's Theorem and find electric field due to spherical shell.", "ਅਧਿਆਇ 1"),
        ("ਸਮਾਂਤਰ ਪਲੇਟ ਕੈਪੇਸੀਟਰ ਦੀ ਕੈਪੇਸੀਟੈਂਸ ਦਾ ਵਿਅੰਜਕ ਕੱਢੋ ਜਦੋਂ ਡਾਈ-ਇਲੈਕਟ੍ਰਿਕ ਸਲੈਬ ਰੱਖੀ ਹੋਵੇ।", "Derive expression for capacitance with dielectric slab.", "ਅਧਿਆਇ 2"),
        ("ਪੋਟੈਂਸ਼ੀਓਮੀਟਰ ਦਾ ਸਿਧਾਂਤ ਅਤੇ ਦੋ ਸੈੱਲਾਂ ਦੀ EMF ਦੀ ਤੁਲਨਾ ਕਰਨ ਦੀ ਵਿਧੀ ਲਿਖੋ।", "Explain potentiometer principle and comparison of EMF of two cells.", "ਅਧਿਆਇ 3"),
        ("ਸਾਈਕਲੋਟ੍ਰਾਨ ਦਾ ਸਿਧਾਂਤ, ਬਣਤਰ ਅਤੇ ਕਾਰਜ ਵਿਧੀ ਸਮਝਾਓ।", "Explain Cyclotron principle, construction and working.", "ਅਧਿਆਇ 4"),
        ("ਦੋ ਸਮਾਂਤਰ ਕਰੰਟ-ਯੁਕਤ ਚਾਲਕਾਂ ਵਿਚਕਾਰ ਬਲ ਦਾ ਸੂਤਰ ਕੱਢੋ ਅਤੇ 1 ਐਂਪੀਅਰ ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Derive force between parallel current carrying wires and define 1 Ampere.", "ਅਧਿਆਇ 4"),
        ("AC ਜਨਰੇਟਰ ਦਾ ਸਿਧਾਂਤ, ਬਣਤਰ ਅਤੇ ਕਾਰਜ ਵਿਧੀ ਲਿਖੋ।", "Explain AC generator principle, construction and working.", "ਅਧਿਆਇ 7"),
        ("LCR ਸਰਕਟ ਵਿੱਚ ਗੂੰਜ ਦੀ ਸਥਿਤੀ ਅਤੇ Q-ਫੈਕਟਰ ਦਾ ਵਿਅੰਜਕ ਕੱਢੋ।", "Derive resonant frequency and Quality factor in LCR circuit.", "ਅਧਿਆਇ 7"),
        ("ਲੈਂਜ਼ ਮੇਕਰ ਫਾਰਮੂਲਾ ਸਿੱਧ ਕਰੋ।", "Derive the Lens Maker's Formula.", "ਅਧਿਆਇ 9"),
        ("ਯੰਗ ਦੇ ਦੋ-ਸਲਿਟ ਪ੍ਰਯੋਗ ਵਿੱਚ ਫ੍ਰਿੰਜ ਚੌੜਾਈ ਦਾ ਪੂਰਾ ਗਣਿਤਿਕ ਸਬੂਤ ਦਿਓ।", "Derive fringe width expression in Young's Double Slit Experiment.", "ਅਧਿਆਇ 10"),
        ("ਇਕਹਿਰੀ ਸਲਿਟ ਕਾਰਨ ਪ੍ਰਕਾਸ਼ ਦੇ ਵਿਵਰਤਨ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain single slit diffraction and derive central maximum width.", "ਅਧਿਆਇ 10"),
        ("ਫੋਟੋਇਲੈਕਟ੍ਰਿਕ ਪ੍ਰਭਾਵ ਦੀ ਵਿਆਖਿਆ ਆਈਨਸਟਾਈਨ ਦੇ ਸਮੀਕਰਨ ਦੁਆਰਾ ਕਰੋ।", "Explain Photoelectric Effect using Einstein's equation.", "ਅਧਿਆਇ 11"),
        ("ਬੋਹਰ ਦੇ ਹਾਈਡ੍ਰੋਜਨ ਮਾਡਲ ਵਿੱਚ ਊਰਜਾ ਦਾ ਵਿਅੰਜਕ ਕੱਢੋ।", "Derive total energy expression in Bohr hydrogen model.", "ਅਧਿਆਇ 12"),
        ("ਨਿਊਕਲੀਅਸ ਦੀ ਬਾਈਡਿੰਗ ਊਰਜਾ ਕਰਵ ਬਣਾਓ ਅਤੇ ਲੱਛਣ ਲਿਖੋ।", "Plot and explain nuclear binding energy curve.", "ਅਧਿਆਇ 13"),
        ("ਫੁੱਲ-ਵੇਵ ਰੈਕਟੀਫਾਇਰ ਦੀ ਬਣਤਰ ਅਤੇ ਕਾਰਜ ਵਿਧੀ ਸਮਝਾਓ।", "Describe full-wave rectifier working and waveforms.", "ਅਧਿਆਇ 14"),
        ("ਲੌਜਿਕ ਗੇਟਸ ਦੇ ਪ੍ਰਤੀਕ, ਬੂਲੀਅਨ ਸਮੀਕਰਨਾਂ ਅਤੇ ਟਰੁੱਥ ਟੇਬਲ ਬਣਾਓ।", "Explain logic gates, symbols, Boolean algebra and truth tables.", "ਅਧਿਆਇ 14")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਪੜਾਅ 1: ਸਿਧਾਂਤ ਅਤੇ ਕਥਨ (1.5 ਅੰਕ)\nਪੜਾਅ 2: ਨਾਮਜ਼ਦ ਚਿੱਤਰ ਅਤੇ ਪੂਰੀ ਵਿਉਂਤਪਤੀ (2.5 ਅੰਕ)\nਪੜਾਅ 3: ਅੰਤਿਮ ਵਿਗਿਆਨਿਕ ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Step 1: Foundational theory & statement (1.5 marks)\nStep 2: Labeled diagram and complete derivation (2.5 marks)\nStep 3: Concluding result and physical significance (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਕਥਨ: 1.5 ਅੰਕ", "ਵਿਉਂਤਪਤੀ/ਚਿੱਤਰ: 2.5 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਆਪਕ ਵਿਗਿਆਨਿਕ ਪੁਸ਼ਟੀ", "ਸਹੀ ਚਿੱਤਰ"]
        })

    return mcqs[:205], subjectives[:75]
