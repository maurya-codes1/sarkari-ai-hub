# -*- coding: utf-8 -*-
"""
PSEB Class 10 Science (ਵਿਗਿਆਨ)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic NCERT / PSEB Class 10 syllabus.
"""

import random
from helpers import shuffle_bilingual_pa_en

def get_science_c10_questions():
    rng = random.Random("pseb_c10_science_seed")
    mcqs = []

    # Chemical Reactions & Equations (16 Qs)
    ch1_pa = "ਅਧਿਆਇ 1: ਰਸਾਇਣਿਕ ਕਿਰਿਆਵਾਂ ਅਤੇ ਸਮੀਕਰਨਾਂ (Chemical Reactions & Equations)"
    c1_data = [
        ("ਜਦੋਂ ਮੈਗਨੀਸ਼ੀਅਮ ਰਿਬਨ ਨੂੰ ਹਵਾ ਵਿੱਚ ਜਲਾਇਆ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਚਿੱਟੇ ਰੰਗ ਦਾ ਪਾਊਡਰ ਬਣਦਾ ਹੈ, ਉਹ ਕੀ ਹੈ?", "ਮੈਗਨੀਸ਼ੀਅਮ ਆਕਸਾਈਡ (MgO)", ["ਮੈਗਨੀਸ਼ੀਅਮ ਆਕਸਾਈਡ (MgO)", "ਮੈਗਨੀਸ਼ੀਅਮ ਕਾਰਬੋਨੇਟ", "ਮੈਗਨੀਸ਼ੀਅਮ ਹਾਈਡ੍ਰੋਕਸਾਈਡ", "ਮੈਗਨੀਸ਼ੀਅਮ ਕਲੋਰਾਈਡ"],
         "When magnesium ribbon is burnt in air, a white powder is formed. What is it?", "Magnesium oxide (MgO)", ["Magnesium oxide (MgO)", "Magnesium carbonate", "Magnesium hydroxide", "Magnesium chloride"]),
        ("ਚੂਨੇ ਦੇ ਪਾਣੀ ਵਿੱਚੋਂ ਕਾਰਬਨ ਡਾਈਆਕਸਾਈਡ ਲੰਘਾਉਣ 'ਤੇ ਇਸਦਾ ਦੁਧੀਆ ਰੰਗ ਕਿਸ ਕਾਰਨ ਹੁੰਦਾ ਹੈ?", "ਕੈਲਸ਼ੀਅਮ ਕਾਰਬੋਨੇਟ (CaCO₃)", ["ਕੈਲਸ਼ੀਅਮ ਕਾਰਬੋਨੇਟ (CaCO₃)", "ਕੈਲਸ਼ੀਅਮ ਹਾਈਡ੍ਰੋਕਸਾਈਡ", "ਕੈਲਸ਼ੀਅਮ ਆਕਸਾਈਡ", "ਕੈਲਸ਼ੀਅਮ ਬਾਈਕਾਰਬੋਨੇਟ"],
         "Passing carbon dioxide through lime water turns it milky due to formation of:", "Calcium carbonate (CaCO₃)", ["Calcium carbonate (CaCO₃)", "Calcium hydroxide", "Calcium oxide", "Calcium bicarbonate"]),
        ("ਲੋਹੇ ਨੂੰ ਜੰਗ ਲੱਗਣਾ ਕਿਸ ਕਿਸਮ ਦੀ ਰਸਾਇਣਿਕ ਕਿਰਿਆ ਹੈ?", "ਆਕਸੀਕਰਨ ਅਤੇ ਖੋਰਨ ਕਿਰਿਆ", ["ਆਕਸੀਕਰਨ ਅਤੇ ਖੋਰਨ ਕਿਰਿਆ", "ਲਘੂਕਰਨ ਕਿਰਿਆ", "ਅਪਘਟਨ ਕਿਰਿਆ", "ਵਿਸਥਾਪਨ ਕਿਰਿਆ"],
         "Rusting of iron is an example of which type of chemical reaction?", "Oxidation and corrosion reaction", ["Oxidation and corrosion reaction", "Reduction reaction", "Decomposition reaction", "Displacement reaction"]),
        ("ਕੈਲਸ਼ੀਅਮ ਆਕਸਾਈਡ (ਬਿਨਾਂ ਬੁਝਿਆ ਚੂਨਾ) ਦੀ ਪਾਣੀ ਨਾਲ ਕਿਰਿਆ ਕਿਸ ਕਿਸਮ ਦੀ ਕਿਰਿਆ ਹੈ?", "ਸੰਯੋਜਨ ਅਤੇ ਤਾਪ-ਨਿਕਾਸੀ ਕਿਰਿਆ", ["ਸੰਯੋਜਨ ਅਤੇ ਤਾਪ-ਨਿਕਾਸੀ ਕਿਰਿਆ", "ਤਾਪ-ਸੋਖੀ ਕਿਰਿਆ", "ਅਪਘਟਨ ਕਿਰਿਆ", "ਦੋਹਰਾ ਵਿਸਥਾਪਨ"],
         "Reaction of calcium oxide (quicklime) with water is an example of:", "Combination and exothermic reaction", ["Combination and exothermic reaction", "Endothermic reaction", "Decomposition reaction", "Double displacement"]),
        ("ਸਾਹ ਕਿਰਿਆ (Respiration) ਕਿਸ ਕਿਸਮ ਦੀ ਪ੍ਰਕਿਰਿਆ ਹੈ?", "ਤਾਪ-ਨਿਕਾਸੀ ਕਿਰਿਆ (Exothermic)", ["ਤਾਪ-ਨਿਕਾਸੀ ਕਿਰਿਆ (Exothermic)", "ਤਾਪ-ਸੋਖੀ ਕਿਰਿਆ", "ਪ੍ਰਕਾਸ਼-ਰਸਾਇਣਿਕ", "ਅਪਘਟਨ"],
         "Respiration is considered which type of chemical process?", "Exothermic reaction", ["Exothermic reaction", "Endothermic reaction", "Photochemical reaction", "Decomposition reaction"]),
        ("ਜਦੋਂ ਲੈੱਡ ਨਾਈਟ੍ਰੇਟ ਪਾਊਡਰ ਨੂੰ ਗਰਮ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਭੂਰੇ ਰੰਗ ਦਾ ਧੂੰਆਂ ਨਿਕਲਦਾ ਹੈ, ਉਹ ਗੈਸ ਕਿਹੜੀ ਹੈ?", "ਨਾਈਟ੍ਰੋਜਨ ਡਾਈਆਕਸਾਈਡ (NO₂)", ["ਨਾਈਟ੍ਰੋਜਨ ਡਾਈਆਕਸਾਈਡ (NO₂)", "ਆਕਸੀਜਨ", "ਨਾਈਟਰੋਜਨ", "ਲੈੱਡ ਆਕਸਾਈਡ"],
         "On heating lead nitrate powder, brown fumes are emitted. The gas emitted is:", "Nitrogen dioxide (NO₂)", ["Nitrogen dioxide (NO₂)", "Oxygen", "Nitrogen", "Lead oxide"]),
        ("ਜਦੋਂ ਕਾਪਰ ਸਲਫ਼ੇਟ ਦੇ ਘੋਲ ਵਿੱਚ ਲੋਹੇ ਦੀ ਮੇਖ ਪਾਈ ਜਾਂਦੀ ਹੈ, ਤਾਂ ਘੋਲ ਦਾ ਨੀਲਾ ਰੰਗ ਕਿਸ ਵਿੱਚ ਬਦਲ ਜਾਂਦਾ ਹੈ?", "ਹਲਕਾ ਹਰਾ (FeSO₄ ਬਣਨ ਕਾਰਨ)", ["ਹਲਕਾ ਹਰਾ (FeSO₄ ਬਣਨ ਕਾਰਨ)", "ਪੀਲਾ", "ਚਿੱਟਾ", "ਲਾਲ"],
         "When an iron nail is dipped in copper sulphate solution, the blue colour changes to:", "Light green (due to FeSO₄ formation)", ["Light green (due to FeSO₄ formation)", "Yellow", "White", "Red"]),
        ("ਚਿਪਸ ਦੇ ਪੈਕੇਟਾਂ ਵਿੱਚ ਆਕਸੀਕਰਨ ਰੋਕਣ ਲਈ ਕਿਹੜੀ ਗੈਸ ਭਰੀ ਜਾਂਦੀ ਹੈ?", "ਨਾਈਟ੍ਰੋਜਨ (N₂)", ["ਨਾਈਟ੍ਰੋਜਨ (N₂)", "ਆਕਸੀਜਨ", "ਹਾਈਡ੍ਰੋਜਨ", "ਕਾਰਬਨ ਡਾਈਆਕਸਾਈਡ"],
         "Which gas is flushed into bags of potato chips to prevent rancidity/oxidation?", "Nitrogen (N₂)", ["Nitrogen (N₂)", "Oxygen", "Hydrogen", "Carbon dioxide"]),
        ("ਬੇਰੀਅਮ ਕਲੋਰਾਈਡ ਅਤੇ ਸੋਡੀਅਮ ਸਲਫ਼ੇਟ ਵਿਚਕਾਰ ਕਿਰਿਆ ਕਿਸਦਾ ਉਦਾਹਰਣ ਹੈ?", "ਦੋਹਰਾ ਵਿਸਥਾਪਨ ਅਤੇ ਅਵਖੇਪਣ ਕਿਰਿਆ", ["ਦੋਹਰਾ ਵਿਸਥਾਪਨ ਅਤੇ ਅਵਖੇਪਣ ਕਿਰਿਆ", "ਸੰਯੋਜਨ ਕਿਰਿਆ", "ਤਾਪ-ਸੋਖੀ ਕਿਰਿਆ", "ਅਪਘਟਨ ਕਿਰਿਆ"],
         "Reaction between barium chloride and sodium sulphate is an example of:", "Double displacement and precipitation reaction", ["Double displacement and precipitation reaction", "Combination reaction", "Endothermic reaction", "Decomposition reaction"]),
        ("Fe₂O₃ + 2Al → Al₂O₃ + 2Fe ਇਹ ਸਮੀਕਰਨ ਕਿਸ ਕਿਰਿਆ ਨੂੰ ਦਰਸਾਉਂਦੀ ਹੈ?", "ਵਿਸਥਾਪਨ ਕਿਰਿਆ (ਥਰਮਾਈਟ ਕਿਰਿਆ)", ["ਵਿਸਥਾਪਨ ਕਿਰਿਆ (ਥਰਮਾਈਟ ਕਿਰਿਆ)", "ਸੰਯੋਜਨ ਕਿਰਿਆ", "ਦੋਹਰਾ ਵਿਸਥਾਪਨ", "ਅਪਘਟਨ"],
         "Fe₂O₃ + 2Al → Al₂O₃ + 2Fe represents which type of reaction?", "Displacement reaction (Thermite reaction)", ["Displacement reaction (Thermite reaction)", "Combination reaction", "Double displacement", "Decomposition"]),
        ("ਸਿਲਵਰ ਕਲੋਰਾਈਡ ਨੂੰ ਧੁੱਪ ਵਿੱਚ ਰੱਖਣ 'ਤੇ ਇਸਦਾ ਰੰਗ ਸਲੇਟੀ ਹੋ ਜਾਂਦਾ ਹੈ, ਇਹ ਕਿਸਦਾ ਉਦਾਹਰਣ ਹੈ?", "ਪ੍ਰਕਾਸ਼-ਰਸਾਇਣਿਕ ਅਪਘਟਨ", ["ਪ੍ਰਕਾਸ਼-ਰਸਾਇਣਿਕ ਅਪਘਟਨ", "ਆਕਸੀਕਰਨ", "ਸੰਯੋਜਨ", "ਖੋਰਨ"],
         "Silver chloride turns grey in sunlight. This is an example of:", "Photochemical decomposition", ["Photochemical decomposition", "Oxidation", "Combination", "Corrosion"]),
        ("ਸੰਤੁਲਿਤ ਰਸਾਇਣਿਕ ਸਮੀਕਰਨ ਕਿਸ ਨਿਯਮ ਦੀ ਪਾਲਣਾ ਕਰਦੀ ਹੈ?", "ਪੁੰਜ ਦੀ ਸੁਰੱਖਿਆ ਦਾ ਨਿਯਮ", ["ਪੁੰਜ ਦੀ ਸੁਰੱਖਿਆ ਦਾ ਨਿਯਮ", "ਊਰਜਾ ਦੀ ਸੁਰੱਖਿਆ ਦਾ ਨਿਯਮ", "ਨਿਸ਼ਚਿਤ ਅਨੁਪਾਤ ਦਾ ਨਿਯਮ", "ਡਾਲਟਨ ਦਾ ਸਿਧਾਂਤ"],
         "A balanced chemical equation complies with which law?", "Law of Conservation of Mass", ["Law of Conservation of Mass", "Law of Conservation of Energy", "Law of Definite Proportions", "Dalton's atomic theory"]),
        ("ਚਰਬੀ ਅਤੇ ਤੇਲ ਯੁਕਤ ਭੋਜਨ ਦਾ ਖਰਾਬ ਹੋਣਾ ਅਤੇ ਬਦਬੂਦਾਰ ਹੋਣਾ ਕੀ ਅਖਵਾਉਂਦਾ ਹੈ?", "ਦੁਰਗੰਧਤਾ (Rancidity)", ["ਦੁਰਗੰਧਤਾ (Rancidity)", "ਖੋਰਨ", "ਅਵਖੇਪਣ", "ਗਲਨਾ"],
         "Spoilage of fat and oil-containing food giving unpleasant smell and taste is called:", "Rancidity", ["Rancidity", "Corrosion", "Precipitation", "Neutralisation"]),
        ("ਪਾਣੀ ਦੇ ਬਿਜਲਈ ਅਪਘਟਨ ਵਿੱਚ ਕੈਥੋਡ 'ਤੇ ਕਿਹੜੀ ਗੈਸ ਇਕੱਠੀ ਹੁੰਦੀ ਹੈ?", "ਹਾਈਡ੍ਰੋਜਨ (H₂)", ["ਹਾਈਡ੍ਰੋਜਨ (H₂)", "ਆਕਸੀਜਨ (O₂)", "ਨਾਈਟ੍ਰੋਜਨ", "ਕਲੋਰੀਨ"],
         "During electrolysis of water, which gas is collected at the cathode?", "Hydrogen (H₂)", ["Hydrogen (H₂)", "Oxygen (O₂)", "Nitrogen", "Chlorine"]),
        ("ਪਾਣੀ ਦੇ ਬਿਜਲਈ ਅਪਘਟਨ ਵਿੱਚ ਹਾਈਡ੍ਰੋਜਨ ਅਤੇ ਆਕਸੀਜਨ ਦੇ ਆਇਤਨਾਂ ਦਾ ਅਨੁਪਾਤ ਕੀ ਹੁੰਦਾ ਹੈ?", "2:1", ["2:1", "1:2", "1:1", "8:1"],
         "In electrolysis of water, the ratio of volumes of hydrogen and oxygen gas collected is:", "2:1", ["2:1", "1:2", "1:1", "8:1"]),
        ("ਕਲੀ (Slaked lime) ਦਾ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?", "Ca(OH)₂", ["Ca(OH)₂", "CaO", "CaCO₃", "CaCl₂"],
         "What is the chemical formula of slaked lime?", "Ca(OH)₂", ["Ca(OH)₂", "CaO", "CaCO₃", "CaCl₂"])
    ]
    for q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en in c1_data:
        exp_pa = f"ਅਧਿਕਾਰਤ PSEB ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to official PSEB Class 10 Science syllabus: {ans_en} is the correct answer."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch1_pa, "Chemical Reactions and Balancing"))

    # Acids, Bases and Salts (16 Qs)
    ch2_pa = "ਅਧਿਆਇ 2: ਤੇਜ਼ਾਬ, ਖਾਰ ਅਤੇ ਲੂਣ (Acids, Bases and Salts)"
    c2_data = [
        ("ਖੱਟੇ ਦੁੱਧ (ਦਹੀਂ) ਵਿੱਚ ਕਿਹੜਾ ਤੇਜ਼ਾਬ ਮੌਜੂਦ ਹੁੰਦਾ ਹੈ?", "ਲੈਕਟਿਕ ਤੇਜ਼ਾਬ (Lactic acid)", ["ਲੈਕਟਿਕ ਤੇਜ਼ਾਬ (Lactic acid)", "ਸਿਟਰਿਕ ਤੇਜ਼ਾਬ", "ਆਕਸੈਲਿਕ ਤੇਜ਼ਾਬ", "ਟਾਰਟਰਿਕ ਤੇਜ਼ਾਬ"],
         "Which acid is present in sour milk or curd?", "Lactic acid", ["Lactic acid", "Citric acid", "Oxalic acid", "Tartaric acid"]),
        ("ਕੀੜੀ ਦੇ ਡੰਗ ਵਿੱਚ ਕਿਹੜਾ ਤੇਜ਼ਾਬ ਹੁੰਦਾ ਹੈ ਜੋ ਜਲਣ ਪੈਦਾ ਕਰਦਾ ਹੈ?", "ਮੈਥੇਨੋਇਕ ਤੇਜ਼ਾਬ (ਫ਼ਾਰਮਿਕ ਐਸਿਡ)", ["ਮੈਥੇਨੋਇਕ ਤੇਜ਼ਾਬ (ਫ਼ਾਰਮਿਕ ਐਸਿਡ)", "ਐਸੀਟਿਕ ਤੇਜ਼ਾਬ", "ਸਿਟਰਿਕ ਤੇਜ਼ਾਬ", "ਹਾਈਡ੍ਰੋਕਲੋਰਿਕ ਤੇਜ਼ਾਬ"],
         "Which acid is present in ant sting causing burning pain?", "Methanoic acid (Formic acid)", ["Methanoic acid (Formic acid)", "Acetic acid", "Citric acid", "Hydrochloric acid"]),
        ("ਸਾਧਾਰਨ ਲੂਣ ਤੋਂ ਬਲੀਚਿੰਗ ਪਾਊਡਰ ਬਣਾਉਣ ਦਾ ਸੂਤਰ ਕੀ ਹੈ?", "CaOCl₂", ["CaOCl₂", "CaCl₂", "CaCO₃", "CaSO₄"],
         "What is the chemical formula of bleaching powder?", "CaOCl₂", ["CaOCl₂", "CaCl₂", "CaCO₃", "CaSO₄"]),
        ("ਬੇਕਿੰਗ ਸੋਡਾ (ਖਾਣ ਵਾਲਾ ਸੋਡਾ) ਦਾ ਰਸਾਇਣਿਕ ਨਾਮ ਅਤੇ ਸੂਤਰ ਕੀ ਹੈ?", "ਸੋਡੀਅਮ ਹਾਈਡ੍ਰੋਜਨ ਕਾਰਬੋਨੇਟ (NaHCO₃)", ["ਸੋਡੀਅਮ ਹਾਈਡ੍ਰੋਜਨ ਕਾਰਬੋਨੇਟ (NaHCO₃)", "ਸੋਡੀਅਮ ਕਾਰਬੋਨੇਟ (Na₂CO₃)", "ਕੈਲਸ਼ੀਅਮ ਕਾਰਬੋਨੇਟ", "ਸੋਡੀਅਮ ਹਾਈਡ੍ਰੋਕਸਾਈਡ"],
         "What is the chemical name and formula of baking soda?", "Sodium hydrogen carbonate (NaHCO₃)", ["Sodium hydrogen carbonate (NaHCO₃)", "Sodium carbonate (Na₂CO₃)", "Calcium carbonate", "Sodium hydroxide"]),
        ("ਧੋਣ ਵਾਲੇ ਸੋਡੇ (Washing Soda) ਵਿੱਚ ਕ੍ਰਿਸਟਲੀਕਰਨ ਦੇ ਪਾਣੀ ਦੇ ਕਿੰਨੇ ਅਣੂ ਹੁੰਦੇ ਹਨ?", "10 ਅਣੂ (Na₂CO₃·10H₂O)", ["10 ਅਣੂ (Na₂CO₃·10H₂O)", "5 ਅਣੂ", "2 ਅਣੂ", "7 ਅਣੂ"],
         "How many molecules of water of crystallisation are present in washing soda?", "10 molecules (Na₂CO₃·10H₂O)", ["10 molecules (Na₂CO₃·10H₂O)", "5 molecules", "2 molecules", "7 molecules"]),
        ("ਪਲਾਸਟਰ ਆਫ਼ ਪੈਰਿਸ (POP) ਦਾ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?", "CaSO₄·½H₂O", ["CaSO₄·½H₂O", "CaSO₄·2H₂O", "CaSO₄·5H₂O", "CaCO₃"],
         "What is the chemical formula of Plaster of Paris (POP)?", "CaSO₄·½H₂O", ["CaSO₄·½H₂O", "CaSO₄·2H₂O", "CaSO₄·5H₂O", "CaCO₃"]),
        ("ਜਿਪਸਮ ਦਾ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?", "CaSO₄·2H₂O", ["CaSO₄·2H₂O", "CaSO₄·½H₂O", "CaCO₃", "CaCl₂"],
         "What is the chemical formula of Gypsum?", "CaSO₄·2H₂O", ["CaSO₄·2H₂O", "CaSO₄·½H₂O", "CaCO₃", "CaCl₂"]),
        ("ਸ਼ੁੱਧ ਪਾਣੀ ਦਾ pH ਮੁੱਲ 25°C 'ਤੇ ਕਿੰਨਾ ਹੁੰਦਾ ਹੈ?", "7 (ਉਦਾਸੀਨ)", ["7 (ਉਦਾਸੀਨ)", "0", "14", "1"],
         "What is the pH value of pure water at 25°C?", "7 (Neutral)", ["7 (Neutral)", "0", "14", "1"]),
        ("ਜਦੋਂ ਮੀਂਹ ਦੇ ਪਾਣੀ ਦਾ pH ਮੁੱਲ ਕਿਸ ਤੋਂ ਘੱਟ ਹੋ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਇਸਨੂੰ ਤੇਜ਼ਾਬੀ ਮੀਂਹ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "5.6 ਤੋਂ ਘੱਟ", ["5.6 ਤੋਂ ਘੱਟ", "7.0 ਤੋਂ ਘੱਟ", "8.2 ਤੋਂ ਘੱਟ", "2.0 ਤੋਂ ਘੱਟ"],
         "Rain is called acid rain when its pH falls below:", "Below 5.6", ["Below 5.6", "Below 7.0", "Below 8.2", "Below 2.0"]),
        ("ਦੰਦਾਂ ਦੀ ਇਨਾਮਲ (Enamel) ਸਰੀਰ ਦਾ ਸਭ ਤੋਂ ਸਖ਼ਤ ਪਦਾਰਥ ਹੈ, ਇਹ ਕਿਸਦਾ ਬਣਿਆ ਹੁੰਦਾ ਹੈ?", "ਕੈਲਸ਼ੀਅਮ ਹਾਈਡ੍ਰੋਕਸੀਏਪੇਟਾਈਟ (ਕੈਲਸ਼ੀਅਮ ਫਾਸਫੇਟ)", ["ਕੈਲਸ਼ੀਅਮ ਹਾਈਡ੍ਰੋਕਸੀਏਪੇਟਾਈਟ (ਕੈਲਸ਼ੀਅਮ ਫਾਸਫੇਟ)", "ਕੈਲਸ਼ੀਅਮ ਕਾਰਬੋਨੇਟ", "ਕੈਲਸ਼ੀਅਮ ਆਕਸਾਈਡ", "ਸੋਡੀਅਮ ਕਲੋਰਾਈਡ"],
         "Tooth enamel, the hardest substance in the body, is chemically composed of:", "Calcium hydroxyapatite (Calcium phosphate)", ["Calcium hydroxyapatite (Calcium phosphate)", "Calcium carbonate", "Calcium oxide", "Sodium chloride"]),
        ("ਤੇਜ਼ਾਬ ਨੀਲੇ ਲਿਟਮਸ ਨੂੰ ਕਿਸ ਰੰਗ ਵਿੱਚ ਬਦਲ ਦਿੰਦੇ ਹਨ?", "ਲਾਲ", ["ਲਾਲ", "ਹਰਾ", "ਪੀਲਾ", "ਰੰਗਹੀਣ"],
         "Acids turn blue litmus paper into which colour?", "Red", ["Red", "Green", "Yellow", "Colourless"]),
        ("ਖਾਰ ਲਾਲ ਲਿਟਮਸ ਨੂੰ ਕਿਸ ਰੰਗ ਵਿੱਚ ਬਦਲਦੇ ਹਨ?", "ਨੀਲਾ", ["ਨੀਲਾ", "ਹਰਾ", "ਪੀਲਾ", "ਕਾਲਾ"],
         "Bases turn red litmus paper into which colour?", "Blue", ["Blue", "Green", "Yellow", "Black"]),
        ("ਫਿਨੋਲਫਥਲੀਨ (Phenolphthalein) ਖਾਰੀ ਘੋਲ ਵਿੱਚ ਕਿਹੜਾ ਰੰਗ ਦਿੰਦਾ ਹੈ?", "ਗੁਲਾਬੀ (Pink)", ["ਗੁਲਾਬੀ (Pink)", "ਰੰਗਹੀਣ", "ਲਾਲ", "ਪੀਲਾ"],
         "What colour does phenolphthalein indicator give in a basic solution?", "Pink", ["Pink", "Colourless", "Red", "Yellow"]),
        ("ਪੇਟ ਵਿੱਚ ਜ਼ਿਆਦਾ ਤੇਜ਼ਾਬ ਬਣਨ 'ਤੇ ਕਿਸ ਐਂਟਾਸਿਡ (Antacid) ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ?", "ਮੈਗਨੀਸ਼ੀਅਮ ਹਾਈਡ੍ਰੋਕਸਾਈਡ (Milk of Magnesia)", ["ਮੈਗਨੀਸ਼ੀਅਮ ਹਾਈਡ੍ਰੋਕਸਾਈਡ (Milk of Magnesia)", "ਸੋਡੀਅਮ ਹਾਈਡ੍ਰੋਕਸਾਈਡ", "ਕੈਲਸ਼ੀਅਮ ਕਲੋਰਾਈਡ", "ਹਾਈਡ੍ਰੋਕਲੋਰਿਕ ਐਸਿਡ"],
         "Which mild base is commonly used as an antacid for stomach acidity?", "Magnesium hydroxide (Milk of Magnesia)", ["Magnesium hydroxide (Milk of Magnesia)", "Sodium hydroxide", "Calcium chloride", "Hydrochloric acid"]),
        ("ਸੋਡੀਅਮ ਹਾਈਡ੍ਰੋਕਸਾਈਡ ਦੇ ਜਲੀ ਘੋਲ ਦੇ ਬਿਜਲਈ ਅਪਘਟਨ ਨਾਲ NaOH, Cl₂ ਅਤੇ H₂ ਬਣਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "ਕਲੋਰ-ਅਲਕਲੀ ਪ੍ਰਕਿਰਿਆ (Chlor-alkali process)", ["ਕਲੋਰ-ਅਲਕਲੀ ਪ੍ਰਕਿਰਿਆ (Chlor-alkali process)", "ਹਾਬਰ ਪ੍ਰਕਿਰਿਆ", "ਸਾਲਵੇ ਪ੍ਰਕਿਰਿਆ", "ਥਰਮਾਈਟ ਪ੍ਰਕਿਰਿਆ"],
         "The process of electrolysis of aqueous sodium chloride producing NaOH, Cl₂ and H₂ is called:", "Chlor-alkali process", ["Chlor-alkali process", "Haber process", "Solvay process", "Thermite process"]),
        ("ਟਮਾਟਰ ਵਿੱਚ ਕੁਦਰਤੀ ਤੌਰ 'ਤੇ ਕਿਹੜਾ ਤੇਜ਼ਾਬ ਪਾਇਆ ਜਾਂਦਾ ਹੈ?", "ਆਕਸੈਲਿਕ ਤੇਜ਼ਾਬ (Oxalic acid)", ["ਆਕਸੈਲਿਕ ਤੇਜ਼ਾਬ (Oxalic acid)", "ਸਿਟਰਿਕ ਤੇਜ਼ਾਬ", "ਮੈਲਿਕ ਤੇਜ਼ਾਬ", "ਐਸੀਟਿਕ ਤੇਜ਼ਾਬ"],
         "Which organic acid is naturally present in tomatoes?", "Oxalic acid", ["Oxalic acid", "Citric acid", "Malic acid", "Acetic acid"])
    ]
    for q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en in c2_data:
        exp_pa = f"ਅਧਿਕਾਰਤ PSEB ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to official PSEB Class 10 Science syllabus: {ans_en} is the correct answer."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch2_pa, "Acids, Bases and Salts Chemistry"))

    # Metals and Non-metals (16 Qs)
    ch3_pa = "ਅਧਿਆਇ 3: ਧਾਤਾਂ ਅਤੇ ਅਧਾਤਾਂ (Metals and Non-metals)"
    c3_data = [
        ("ਕਿਹੜੀ ਧਾਤ ਕਮਰੇ ਦੇ ਤਾਪਮਾਨ 'ਤੇ ਤਰਲ ਅਵਸਥਾ ਵਿੱਚ ਹੁੰਦੀ ਹੈ?", "ਪਾਰਾ (Mercury - Hg)", ["ਪਾਰਾ (Mercury - Hg)", "ਲੋਹਾ", "ਕਾਪਰ", "ਸੋਡੀਅਮ"],
         "Which metal exists in liquid state at room temperature?", "Mercury (Hg)", ["Mercury (Hg)", "Iron", "Copper", "Sodium"]),
        ("ਕਿਹੜੀ ਅਧਾਤ ਕਮਰੇ ਦੇ ਤਾਪਮਾਨ 'ਤੇ ਤਰਲ ਅਵਸਥਾ ਵਿੱਚ ਹੁੰਦੀ ਹੈ?", "ਬਰੋਮੀਨ (Bromine - Br)", ["ਬਰੋਮੀਨ (Bromine - Br)", "ਕਲੋਰੀਨ", "ਆਇਓਡੀਨ", "ਸਲਫ਼ਰ"],
         "Which non-metal is in liquid state at room temperature?", "Bromine (Br)", ["Bromine (Br)", "Chlorine", "Iodine", "Sulphur"]),
        ("ਕਿਹੜੀ ਧਾਤ ਨੂੰ ਚਾਕੂ ਨਾਲ ਆਸਾਨੀ ਨਾਲ ਕੱਟਿਆ ਜਾ ਸਕਦਾ ਹੈ?", "ਸੋਡੀਅਮ ਅਤੇ ਪੋਟਾਸ਼ੀਅਮ", ["ਸੋਡੀਅਮ ਅਤੇ ਪੋਟਾਸ਼ੀਅਮ", "ਲੋਹਾ ਅਤੇ ਤਾਂਬਾ", "ਐਲੂਮੀਨੀਅਮ", "ਮੈਗਨੀਸ਼ੀਅਮ"],
         "Which metals are so soft that they can be easily cut with a knife?", "Sodium and Potassium", ["Sodium and Potassium", "Iron and Copper", "Aluminium", "Magnesium"]),
        ("ਕਿਹੜੀ ਅਧਾਤ ਚਮਕਦਾਰ ਹੁੰਦੀ ਹੈ?", "ਆਇਓਡੀਨ (Iodine)", ["ਆਇਓਡੀਨ (Iodine)", "ਸਲਫ਼ਰ", "ਕਾਰਬਨ", "ਫਾਸਫੋਰਸ"],
         "Which non-metal is lustrous in appearance?", "Iodine", ["Iodine", "Sulphur", "Carbon", "Phosphorus"]),
        ("ਕਿਹੜੀ ਧਾਤ ਬਿਜਲੀ ਅਤੇ ਤਾਪ ਦੀ ਸਭ ਤੋਂ ਵਧੀਆ ਚਾਲਕ ਹੈ?", "ਚਾਂਦੀ (Silver - Ag)", ["ਚਾਂਦੀ (Silver - Ag)", "ਤਾਂਬਾ (Cu)", "ਲੋਹਾ (Fe)", "ਸੋਨਾ (Au)"],
         "Which metal is the best conductor of heat and electricity?", "Silver (Ag)", ["Silver (Ag)", "Copper (Cu)", "Iron (Fe)", "Gold (Au)"]),
        ("ਸੋਨੇ ਅਤੇ ਪਲੈਟੀਨਮ ਨੂੰ ਘੋਲਣ ਵਾਲੇ 'ਐਕਵਾ ਰੇਜੀਆ' (Aqua Regia) ਵਿੱਚ ਸੰਘਣੇ HCl ਅਤੇ ਸੰਘਣੇ HNO₃ ਦਾ ਅਨੁਪਾਤ ਕੀ ਹੁੰਦਾ ਹੈ?", "3:1", ["3:1", "1:3", "2:1", "1:2"],
         "What is the ratio of concentrated HCl and concentrated HNO₃ in Aqua Regia?", "3:1", ["3:1", "1:3", "2:1", "1:2"]),
        ("ਧਾਤਾਂ ਦੇ ਆਕਸਾਈਡਾਂ ਦੀ ਆਮ ਪ੍ਰਕਿਰਤੀ ਕਿਹੜੀ ਹੁੰਦੀ ਹੈ?", "ਖਾਰੀ (Basic)", ["ਖਾਰੀ (Basic)", "ਤੇਜ਼ਾਬੀ", "ਉਦਾਸੀਨ", "ਕੋਈ ਨਹੀਂ"],
         "What is the general chemical nature of metallic oxides?", "Basic", ["Basic", "Acidic", "Neutral", "Amphoteric only"]),
        ("ਉਭਾਰ-ਧਰਮੀ ਆਕਸਾਈਡ (Amphoteric oxide) ਦਾ ਉਦਾਹਰਣ ਕਿਹੜਾ ਹੈ ਜੋ ਤੇਜ਼ਾਬ ਅਤੇ ਖਾਰ ਦੋਵਾਂ ਨਾਲ ਕਿਰਿਆ ਕਰਦਾ ਹੈ?", "Al₂O₃ ਅਤੇ ZnO", ["Al₂O₃ ਅਤੇ ZnO", "Na₂O", "K₂O", "CaO"],
         "Which of the following is an amphoteric oxide reacting with both acids and bases?", "Al₂O₃ and ZnO", ["Al₂O₃ and ZnO", "Na₂O", "K₂O", "CaO"]),
        ("ਧਾਤਾਂ ਨੂੰ ਖਿੱਚ ਕੇ ਪਤਲੀਆਂ ਤਾਰਾਂ ਬਣਾਉਣ ਦੇ ਗੁਣ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "ਲਚਕੀਲਾਪਣ / ਖਿੱਚਣਯੋਗਤਾ (Ductility)", ["ਲਚਕੀਲਾਪਣ / ਖਿੱਚਣਯੋਗਤਾ (Ductility)", "ਕੁੱਟਣਯੋਗਤਾ (Malleability)", "ਚਾਲਕਤਾ", "ਸੋਨੋਰਸ"],
         "The ability of metals to be drawn into thin wires is known as:", "Ductility", ["Ductility", "Malleability", "Conductivity", "Sonorousness"]),
        ("ਧਾਤਾਂ ਨੂੰ ਕੁੱਟ ਕੇ ਪਤਲੀਆਂ ਚਾਦਰਾਂ ਬਣਾਉਣ ਦੇ ਗੁਣ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "ਕੁੱਟਣਯੋਗਤਾ (Malleability)", ["ਕੁੱਟਣਯੋਗਤਾ (Malleability)", "ਖਿੱਚਣਯੋਗਤਾ", "ਚਮਕ", "ਕਠੋਰਤਾ"],
         "The ability of metals to be beaten into thin sheets is called:", "Malleability", ["Malleability", "Ductility", "Lustre", "Hardness"]),
        ("ਸੋਡੀਅਮ ਅਤੇ ਪੋਟਾਸ਼ੀਅਮ ਨੂੰ ਖੁੱਲ੍ਹੀ ਹਵਾ ਵਿੱਚ ਅੱਗ ਫੜਨ ਤੋਂ ਰੋਕਣ ਲਈ ਕਿਸ ਵਿੱਚ ਡੁਬੋ ਕੇ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ?", "ਮਿੱਟੀ ਦੇ ਤੇਲ (Kerosene oil) ਵਿੱਚ", ["ਮਿੱਟੀ ਦੇ ਤੇਲ (Kerosene oil) ਵਿੱਚ", "ਪਾਣੀ ਵਿੱਚ", "ਅਲਕੋਹਲ ਵਿੱਚ", "ਤੇਲ ਵਿੱਚ"],
         "Sodium and potassium are immersed in which liquid to prevent accidental fires?", "Kerosene oil", ["Kerosene oil", "Water", "Alcohol", "Ether"]),
        ("ਸਿਨੇਬਾਰ (Cinnabar) ਕਿਸ ਧਾਤ ਦੀ ਕੱਚੀ ਧਾਤ (Ore) ਹੈ?", "ਪਾਰਾ (Mercury - HgS)", ["ਪਾਰਾ (Mercury - HgS)", "ਲੋਹਾ", "ਕਾਪਰ", "ਜਿਸਤ"],
         "Cinnabar is an ore of which metal?", "Mercury (HgS)", ["Mercury (HgS)", "Iron", "Copper", "Zinc"]),
        ("ਪਿੱਤਲ (Brass) ਕਿਨ੍ਹਾਂ ਦੋ ਧਾਤਾਂ ਦਾ ਮਿਸ਼ਰਤ ਧਾਤ (Alloy) ਹੈ?", "ਕਾਪਰ ਅਤੇ ਜ਼ਿੰਕ (Cu + Zn)", ["ਕਾਪਰ ਅਤੇ ਜ਼ਿੰਕ (Cu + Zn)", "ਕਾਪਰ ਅਤੇ ਟਿਨ", "ਲੋਹਾ ਅਤੇ ਕਾਰਬਨ", "ਸੀਸਾ ਅਤੇ ਟਿਨ"],
         "Brass is an alloy composed of which metals?", "Copper and Zinc (Cu + Zn)", ["Copper and Zinc (Cu + Zn)", "Copper and Tin", "Iron and Carbon", "Lead and Tin"]),
        ("ਕਾਂਸੀ (Bronze) ਕਿਨ੍ਹਾਂ ਦੋ ਧਾਤਾਂ ਦਾ ਮਿਸ਼ਰਤ ਧਾਤ ਹੈ?", "ਕਾਪਰ ਅਤੇ ਟਿਨ (Cu + Sn)", ["ਕਾਪਰ ਅਤੇ ਟਿਨ (Cu + Sn)", "ਕਾਪਰ ਅਤੇ ਜ਼ਿੰਕ", "ਐਲੂਮੀਨੀਅਮ ਅਤੇ ਤਾਂਬਾ", "ਲੋਹਾ ਅਤੇ ਤਾਂਬਾ"],
         "Bronze is an alloy of:", "Copper and Tin (Cu + Sn)", ["Copper and Tin (Cu + Sn)", "Copper and Zinc", "Aluminium and Copper", "Iron and Copper"]),
        ("ਸੋਲਡਰ (Solder) ਮਿਸ਼ਰਤ ਧਾਤ ਕਿਸਦੀ ਬਣੀ ਹੁੰਦੀ ਹੈ?", "ਲੈੱਡ ਅਤੇ ਟਿਨ (Pb + Sn)", ["ਲੈੱਡ ਅਤੇ ਟਿਨ (Pb + Sn)", "ਕਾਪਰ ਅਤੇ ਜ਼ਿੰਕ", "ਲੋਹਾ ਅਤੇ ਨਿਕਲ", "ਸੋਨਾ ਅਤੇ ਤਾਂਬਾ"],
         "Solder alloy is composed of:", "Lead and Tin (Pb + Sn)", ["Lead and Tin (Pb + Sn)", "Copper and Zinc", "Iron and Nickel", "Gold and Copper"]),
        ("ਲੋਹੇ ਨੂੰ ਜੰਗ ਤੋਂ ਬਚਾਉਣ ਲਈ ਉਸ ਉੱਤੇ ਜ਼ਿੰਕ ਦੀ ਪਰਤ ਚੜ੍ਹਾਉਣ ਦੀ ਵਿਧੀ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "ਗੈਲਵੇਨਾਈਜ਼ੇਸ਼ਨ (Galvanisation)", ["ਗੈਲਵੇਨਾਈਜ਼ੇਸ਼ਨ (Galvanisation)", "ਅਨੋਡਾਈਜ਼ਿੰਗ", "ਇਲੈਕਟ੍ਰੋਪਲੇਟਿੰਗ", "ਅਲੌਇੰਗ"],
         "The method of protecting iron from rusting by coating it with a thin layer of zinc is called:", "Galvanisation", ["Galvanisation", "Anodising", "Electroplating", "Alloying"])
    ]
    for q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en in c3_data:
        exp_pa = f"ਅਧਿਕਾਰਤ PSEB ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to official PSEB Class 10 Science syllabus: {ans_en} is the correct answer."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch3_pa, "Properties and Metallurgy of Metals"))

    # Carbon and its Compounds (16 Qs)
    ch4_pa = "ਅਧਿਆਇ 4: ਕਾਰਬਨ ਅਤੇ ਇਸਦੇ ਯੌਗਿਕ (Carbon and its Compounds)"
    c4_data = [
        ("ਕਾਰਬਨ ਪਰਮਾਣੂ ਦੀ ਸੰਯੋਜਕਤਾ (Valency) ਕਿੰਨੀ ਹੁੰਦੀ ਹੈ?", "4 (ਟੈਟਰਾਵੈਲੈਂਟ)", ["4 (ਟੈਟਰਾਵੈਲੈਂਟ)", "2", "3", "1"],
         "What is the valency of a carbon atom?", "4 (Tetravalent)", ["4 (Tetravalent)", "2", "3", "1"]),
        ("ਕਾਰਬਨ ਦੇ ਇੱਕੋ ਜਿਹੇ ਪਰਮਾਣੂਆਂ ਨਾਲ ਲੰਬੀਆਂ ਲੜੀਆਂ ਬਣਾਉਣ ਦੇ ਵਿਲੱਖਣ ਗੁਣ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "ਕੈਟੀਨੇਸ਼ਨ (Catenation)", ["ਕੈਟੀਨੇਸ਼ਨ (Catenation)", "ਸਮਰੂਪਤਾ", "ਹਾਈਡ੍ਰੋਜਨੇਸ਼ਨ", "ਐਸਟਰੀਕਰਨ"],
         "The unique ability of carbon to form bonds with other atoms of carbon giving rise to large molecules is called:", "Catenation", ["Catenation", "Isomerism", "Hydrogenation", "Esterification"]),
        ("ਕੁਦਰਤ ਵਿੱਚ ਸਭ ਤੋਂ ਸਖ਼ਤ ਗਿਆਤ ਪਦਾਰਥ ਕਿਹੜਾ ਹੈ ਜੋ ਕਾਰਬਨ ਦਾ ਇੱਕ ਅਪਰੂਪ (Allotrope) ਹੈ?", "ਹੀਰਾ (Diamond)", ["ਹੀਰਾ (Diamond)", "ਗ੍ਰੇਫਾਈਟ", "ਫੁਲੇਰੀਨ", "ਕੋਲਾ"],
         "Which is the hardest known natural substance, an allotrope of carbon?", "Diamond", ["Diamond", "Graphite", "Fullerene", "Coal"]),
        ("ਗ੍ਰੇਫਾਈਟ ਬਿਜਲੀ ਦਾ ਸੁਚਾਲਕ ਕਿਉਂ ਹੁੰਦਾ ਹੈ?", "ਮੁਕਤ ਇਲੈਕਟ੍ਰੌਨਾਂ ਦੀ ਮੌਜੂਦਗੀ ਕਾਰਨ", ["ਮੁਕਤ ਇਲੈਕਟ੍ਰੌਨਾਂ ਦੀ ਮੌਜੂਦਗੀ ਕਾਰਨ", "ਸਖ਼ਤ ਬਣਤਰ ਕਾਰਨ", "ਸਹਿ-ਸੰਯੋਜਕ ਬੰਧਨ ਨਾ ਹੋਣ ਕਾਰਨ", "ਆਇਨਾਂ ਕਾਰਨ"],
         "Why is graphite a good conductor of electricity unlike other non-metals?", "Due to presence of free electrons", ["Due to presence of free electrons", "Due to rigid 3D structure", "Lack of covalent bonds", "Presence of metal ions"]),
        ("ਮੀਥੇਨ (Methane) ਦਾ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?", "CH₄", ["CH₄", "C₂H₆", "C₂H₄", "C₂H₂"],
         "What is the chemical formula of methane?", "CH₄", ["CH₄", "C₂H₆", "C₂H₄", "C₂H₂"]),
        ("ਅਲਕੇਨ (Alkane) ਲੜੀ ਦਾ ਸਾਧਾਰਨ ਸੂਤਰ ਕੀ ਹੈ?", "CₙH₂ₙ₊₂", ["CₙH₂ₙ₊₂", "CₙH₂ₙ", "CₙH₂ₙ₋₂", "CₙH₂ₙ₊₁OH"],
         "What is the general formula for the homologous series of alkanes?", "CₙH₂ₙ₊₂", ["CₙH₂ₙ₊₂", "CₙH₂ₙ", "CₙH₂ₙ₋₂", "CₙH₂ₙ₊₁OH"]),
        ("ਅਲਕੀਨ (Alkene) ਲੜੀ ਦਾ ਸਾਧਾਰਨ ਸੂਤਰ ਕੀ ਹੈ?", "CₙH₂ₙ", ["CₙH₂ₙ", "CₙH₂ₙ₊₂", "CₙH₂ₙ₋₂", "CₙHₙ"],
         "What is the general formula for alkenes containing double bond?", "CₙH₂ₙ", ["CₙH₂ₙ", "CₙH₂ₙ₊₂", "CₙH₂ₙ₋₂", "CₙHₙ"]),
        ("ਅਲਕਾਈਨ (Alkyne) ਲੜੀ ਦਾ ਸਾਧਾਰਨ ਸੂਤਰ ਕੀ ਹੈ?", "CₙH₂ₙ₋₂", ["CₙH₂ₙ₋₂", "CₙH₂ₙ", "CₙH₂ₙ₊₂", "C₂H₂"],
         "What is the general formula for alkynes containing triple bond?", "CₙH₂ₙ₋₂", ["CₙH₂ₙ₋₂", "CₙH₂ₙ", "CₙH₂ₙ₊₂", "C₂H₂"]),
        ("ਸਿਰਕੇ (Vinegar) ਵਿੱਚ ਕਿੰਨੇ ਪ੍ਰਤੀਸ਼ਤ ਐਸੀਟਿਕ ਐਸਿਡ ਹੁੰਦਾ ਹੈ?", "5% ਤੋਂ 8% ਐਸੀਟਿਕ ਐਸਿਡ ਪਾਣੀ ਵਿੱਚ", ["5% ਤੋਂ 8% ਐਸੀਟਿਕ ਐਸਿਡ ਪਾਣੀ ਵਿੱਚ", "50% ਐਸੀਟਿਕ ਐਸਿਡ", "100% ਐਸੀਟਿਕ ਐਸਿਡ", "1% ਐਸੀਟਿਕ ਐਸਿਡ"],
         "Vinegar is a solution of:", "5% to 8% acetic acid in water", ["5% to 8% acetic acid in water", "50% acetic acid in water", "100% pure acetic acid", "1% acetic acid in water"]),
        ("ਐਥੇਨੋਲ ਦਾ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?", "C₂H₅OH", ["C₂H₅OH", "CH₃OH", "CH₃COOH", "C₂H₄"],
         "What is the chemical formula of ethanol?", "C₂H₅OH", ["C₂H₅OH", "CH₃OH", "CH₃COOH", "C₂H₄"]),
        ("ਅਲਕੋਹਲ ਅਤੇ ਕਾਰਬੋਕਸਿਲਿਕ ਐਸਿਡ ਦੀ ਕਿਰਿਆ ਨਾਲ ਖੁਸ਼ਬੂਦਾਰ ਯੌਗਿਕ ਬਣਨ ਦੀ ਕਿਰਿਆ ਨੂੰ ਕੀ ਕਹਿੰਦੇ ਹਨ?", "ਐਸਟਰੀਕਰਨ (Esterification)", ["ਐਸਟਰੀਕਰਨ (Esterification)", "ਸਾਬਣੀਕਰਨ", "ਹਾਈਡ੍ਰੋਜਨੇਸ਼ਨ", "ਕੈਟੀਨੇਸ਼ਨ"],
         "The reaction of an alcohol with a carboxylic acid to form a sweet-smelling compound is called:", "Esterification", ["Esterification", "Saponification", "Hydrogenation", "Combustion"]),
        ("ਸਾਬਣ ਦੇ ਅਣੂਆਂ ਦੁਆਰਾ ਪਾਣੀ ਵਿੱਚ ਬਣਾਈ ਗਈ ਗੋਲਾਕਾਰ ਬਣਤਰ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "ਮਾਈਸੈੱਲ (Micelle)", ["ਮਾਈਸੈੱਲ (Micelle)", "ਐਸਟਰ", "ਪੌਲੀਮਰ", "ਕੋਲਾਈਡ"],
         "The spherical aggregate of soap molecules formed in water around oily dirt is called a:", "Micelle", ["Micelle", "Ester", "Polymer", "Precipitate"]),
        ("ਸਾਬਣ ਕਿਸ ਕਿਸਮ ਦੇ ਪਾਣੀ ਵਿੱਚ ਝੱਗ ਨਹੀਂ ਬਣਾਉਂਦਾ?", "ਸਖ਼ਤ ਪਾਣੀ (Hard water) ਵਿੱਚ", ["ਸਖ਼ਤ ਪਾਣੀ (Hard water) ਵਿੱਚ", "ਨਰਮ ਪਾਣੀ ਵਿੱਚ", "ਉਬਲੇ ਪਾਣੀ ਵਿੱਚ", "ਸ਼ੁੱਧ ਪਾਣੀ ਵਿੱਚ"],
         "Soap fails to lather effectively in which type of water?", "Hard water", ["Hard water", "Soft water", "Boiled water", "Distilled water"]),
        ("ਸਬਜ਼ੀ ਤੇਲਾਂ (Vanaspati Ghee) ਦੇ ਹਾਈਡ੍ਰੋਜਨੇਸ਼ਨ ਵਿੱਚ ਕਿਸ ਉਤਪ੍ਰੇਰਕ ਦੀ ਵਰਤੋਂ ਹੁੰਦੀ ਹੈ?", "ਨਿਕਲ (Nickel - Ni) ਜਾਂ ਪੈਲੇਡੀਅਮ", ["ਨਿਕਲ (Nickel - Ni) ਜਾਂ ਪੈਲੇਡੀਅਮ", "ਲੋਹਾ", "ਕਾਪਰ", "ਜ਼ਿੰਕ"],
         "Which catalyst is commonly used in the hydrogenation of vegetable oils?", "Nickel (Ni) or Palladium", ["Nickel (Ni) or Palladium", "Iron", "Copper", "Zinc"]),
        ("ਫੰਕਸ਼ਨਲ ਗਰੁੱਪ -CHO ਕਿਸ ਯੌਗਿਕ ਸ਼੍ਰੇਣੀ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ?", "ਐਲਡੀਹਾਈਡ (Aldehyde)", ["ਐਲਡੀਹਾਈਡ (Aldehyde)", "ਅਲਕੋਹਲ", "ਕੀਟੋਨ", "ਕਾਰਬੋਕਸਿਲਿਕ ਐਸਿਡ"],
         "The functional group -CHO represents which family of organic compounds?", "Aldehyde", ["Aldehyde", "Alcohol", "Ketone", "Carboxylic acid"]),
        ("ਫੰਕਸ਼ਨਲ ਗਰੁੱਪ >C=O ਕਿਸਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ?", "ਕੀਟੋਨ (Ketone)", ["ਕੀਟੋਨ (Ketone)", "ਐਲਡੀਹਾਈਡ", "ਅਲਕੋਹਲ", "ਐਸਟਰ"],
         "The functional group >C=O represents:", "Ketone", ["Ketone", "Aldehyde", "Alcohol", "Ether"])
    ]
    for q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en in c4_data:
        exp_pa = f"ਅਧਿਕਾਰਤ PSEB ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to official PSEB Class 10 Science syllabus: {ans_en} is the correct answer."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch4_pa, "Carbon Compounds and Functional Groups"))

    # Life Processes (16 Qs)
    ch5_pa = "ਅਧਿਆਇ 5: ਜੀਵਨ ਦੇ ਅਮਲ (Life Processes)"
    c5_data = [
        ("ਪ੍ਰਕਾਸ਼-ਸੰਸਲੇਸ਼ਣ ਕਿਰਿਆ ਦੌਰਾਨ ਕਿਹੜੀ ਗੈਸ ਉਪ-ਉਤਪਾਦ ਵਜੋਂ ਪੈਦਾ ਹੁੰਦੀ ਹੈ?", "ਆਕਸੀਜਨ (O₂)", ["ਆਕਸੀਜਨ (O₂)", "ਕਾਰਬਨ ਡਾਈਆਕਸਾਈਡ", "ਨਾਈਟ੍ਰੋਜਨ", "ਮੀਥੇਨ"],
         "Which gas is released as a byproduct during photosynthesis?", "Oxygen (O₂)", ["Oxygen (O₂)", "Carbon dioxide", "Nitrogen", "Methane"]),
        ("ਅਮੀਬਾ ਆਪਣੇ ਭੋਜਨ ਨੂੰ ਕਿਸਦੀ ਮਦਦ ਨਾਲ ਗ੍ਰਹਿਣ ਕਰਦਾ ਹੈ?", "ਕੂੜ-ਪੈਰ (Pseudopodia)", ["ਕੂੜ-ਪੈਰ (Pseudopodia)", "ਸੀਲੀਆ", "ਮੂੰਹ", "ਖ਼ੁਰਾਕੀ ਰਸਧਾਨੀ"],
         "Amoeba ingests its food with the help of temporary finger-like extensions called:", "Pseudopodia", ["Pseudopodia", "Cilia", "Tentacles", "Food vacuole directly"]),
        ("ਮਨੁੱਖੀ ਲਾਰ (Saliva) ਵਿੱਚ ਕਿਹੜਾ ਐਨਜ਼ਾਈਮ ਹੁੰਦਾ ਹੈ ਜੋ ਸਟਾਰਚ ਨੂੰ ਸ਼ੱਕਰ ਵਿੱਚ ਬਦਲਦਾ ਹੈ?", "ਲਾਰ ਐਮੀਲੇਜ਼ (Salivary Amylase)", ["ਲਾਰ ਐਮੀਲੇਜ਼ (Salivary Amylase)", "ਪੈਪਸਿਨ", "ਟ੍ਰਿਪਸਿਨ", "ਲਾਈਪੇਜ਼"],
         "Which enzyme in human saliva breaks down starch into simple sugars?", "Salivary amylase", ["Salivary amylase", "Pepsin", "Trypsin", "Lipase"]),
        ("ਮੇਦੇ (Stomach) ਵਿੱਚ ਪ੍ਰੋਟੀਨ ਨੂੰ ਹਜ਼ਮ ਕਰਨ ਵਾਲਾ ਐਨਜ਼ਾਈਮ ਕਿਹੜਾ ਹੈ?", "ਪੈਪਸਿਨ (Pepsin)", ["ਪੈਪਸਿਨ (Pepsin)", "ਟ੍ਰਿਪਸਿਨ", "ਐਮੀਲੇਜ਼", "ਲਾਈਪੇਜ਼"],
         "Which protein-digesting enzyme is secreted in the human stomach?", "Pepsin", ["Pepsin", "Trypsin", "Amylase", "Lipase"]),
        ("ਮਨੁੱਖ ਵਿੱਚ ਭੋਜਨ ਦਾ ਪੂਰਨ ਪਾਚਨ ਕਿੱਥੇ ਹੁੰਦਾ ਹੈ?", "ਛੋਟੀ ਆਂਦਰ (Small Intestine)", ["ਛੋਟੀ ਆਂਦਰ (Small Intestine)", "ਮਿਹਦਾ", "ਵੱਡੀ ਆਂਦਰ", "ਮੂੰਹ"],
         "Complete digestion of carbohydrates, proteins and fats in humans takes place in:", "Small intestine", ["Small intestine", "Stomach", "Large intestine", "Esophagus"]),
        ("ਪਿੱਤ ਰਸ (Bile juice) ਕਿਸ ਅੰਗ ਦੁਆਰਾ ਤਿਆਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ?", "ਜਿਗਰ (Liver)", ["ਜਿਗਰ (Liver)", "ਪਿੱਤਾ (Gall bladder)", "ਲਬਲਬਾ (Pancreas)", "ਮਿਹਦਾ"],
         "Bile juice is secreted by which organ of the human body?", "Liver", ["Liver", "Gall bladder", "Pancreas", "Stomach"]),
        ("ਗਲੂਕੋਜ਼ ਦਾ ਪਾਈਰੂਵੇਟ ਵਿੱਚ ਟੁੱਟਣਾ ਸੈੱਲ ਦੇ ਕਿਸ ਭਾਗ ਵਿੱਚ ਵਾਪਰਦਾ ਹੈ?", "ਸਾਈਟੋਪਲਾਜ਼ਮ (Cytoplasm)", ["ਸਾਈਟੋਪਲਾਜ਼ਮ (Cytoplasm)", "ਮਾਈਟੋਕੌਂਡਰੀਆ", "ਕੇਂਦਰਕ", "ਕਲੋਰੋਪਲਾਸਟ"],
         "The breakdown of glucose into pyruvate takes place in which cellular site?", "Cytoplasm", ["Cytoplasm", "Mitochondria", "Nucleus", "Chloroplast"]),
        ("ਆਕਸੀਜਨ ਦੀ ਮੌਜੂਦਗੀ ਵਿੱਚ ਪਾਈਰੂਵੇਟ ਦਾ ਟੁੱਟਣਾ ਕਿੱਥੇ ਹੁੰਦਾ ਹੈ ਜਿਸ ਨਾਲ CO₂, ਪਾਣੀ ਅਤੇ ਊਰਜਾ ਬਣਦੀ ਹੈ?", "ਮਾਈਟੋਕੌਂਡਰੀਆ (Mitochondria)", ["ਮਾਈਟੋਕੌਂਡਰੀਆ (Mitochondria)", "ਸਾਈਟੋਪਲਾਜ਼ਮ", "ਕਲੋਰੋਪਲਾਸਟ", "ਰਾਈਬੋਸੋਮ"],
         "Aerobic breakdown of pyruvate into CO₂, water and energy occurs in:", "Mitochondria", ["Mitochondria", "Cytoplasm", "Endoplasmic reticulum", "Ribosomes"]),
        ("ਮਨੁੱਖੀ ਦਿਲ ਵਿੱਚ ਕਿੰਨੇ ਖਾਨੇ (Chambers) ਹੁੰਦੇ ਹਨ?", "4 ਖਾਨੇ (ਦੋ ਆਰੀਕਲ ਅਤੇ ਦੋ ਵੈਂਟਰੀਕਲ)", ["4 ਖਾਨੇ (ਦੋ ਆਰੀਕਲ ਅਤੇ ਦੋ ਵੈਂਟਰੀਕਲ)", "2 ਖਾਨੇ", "3 ਖਾਨੇ", "5 ਖਾਨੇ"],
         "How many chambers are there in the human heart?", "4 chambers (2 atria and 2 ventricles)", ["4 chambers (2 atria and 2 ventricles)", "2 chambers", "3 chambers", "5 chambers"]),
        ("ਪੌਦਿਆਂ ਵਿੱਚ ਪਾਣੀ ਅਤੇ ਖਣਿਜਾਂ ਦੀ ਢੋਆ-ਢੁਆਈ ਕਿਸ ਟਿਸ਼ੂ ਦੁਆਰਾ ਹੁੰਦੀ ਹੈ?", "ਜ਼ਾਈਲਮ (Xylem)", ["ਜ਼ਾਈਲਮ (Xylem)", "ਫਲੋਇਮ (Phloem)", "ਪੈਰਨਕਾਈਮਾ", "ਸਕਲੇਰਨਕਾਈਮਾ"],
         "Transport of water and minerals in plants is conducted through:", "Xylem", ["Xylem", "Phloem", "Parenchyma", "Collenchyma"]),
        ("ਪੌਦਿਆਂ ਵਿੱਚ ਤਿਆਰ ਭੋਜਨ ਦੀ ਢੋਆ-ਢੁਆਈ ਕਿਸ ਟਿਸ਼ੂ ਦੁਆਰਾ ਹੁੰਦੀ ਹੈ?", "ਫਲੋਇਮ (Phloem)", ["ਫਲੋਇਮ (Phloem)", "ਜ਼ਾਈਲਮ", "ਸਟੋਮੈਟਾ", "ਐਪੀਡਰਮਿਸ"],
         "Translocation of photosynthesized food in plants is carried out by:", "Phloem", ["Phloem", "Xylem", "Stomata", "Cortex"]),
        ("ਗੁਰਦੇ (Kidney) ਦੀ ਬੁਨਿਆਦੀ ਫਿਲਟਰੇਸ਼ਨ ਅਤੇ ਕਾਰਜਸ਼ੀਲ ਇਕਾਈ ਕੀ ਹੈ?", "ਨੈਫਰੋਨ (Nephron)", ["ਨੈਫਰੋਨ (Nephron)", "ਨਿਊਰੋਨ (Neuron)", "ਐਲਵੀਓਲੀ", "ਵਿਲੀ"],
         "The structural and functional filtration unit of the human kidney is:", "Nephron", ["Nephron", "Neuron", "Alveoli", "Villi"]),
        ("ਮਨੁੱਖੀ ਖੂਨ ਵਿੱਚ ਆਕਸੀਜਨ ਨੂੰ ਲਿਜਾਣ ਵਾਲਾ ਵਰਣਕ (Respiratory pigment) ਕਿਹੜਾ ਹੈ?", "ਹੀਮੋਗਲੋਬਿਨ (Hemoglobin)", ["ਹੀਮੋਗਲੋਬਿਨ (Hemoglobin)", "ਕਲੋਰੋਫਿਲ", "ਪਲਾਜ਼ਮਾ", "ਪਲੇਟਲੈੱਟਸ"],
         "The respiratory pigment in human blood having high affinity for oxygen is:", "Hemoglobin", ["Hemoglobin", "Chlorophyll", "Bilirubin", "Platelets"]),
        ("ਫੇਫੜਿਆਂ ਵਿੱਚ ਗੈਸਾਂ ਦੇ ਵਟਾਂਦਰੇ ਲਈ ਵਿਸ਼ਾਲ ਸਤ੍ਹਾ ਪ੍ਰਦਾਨ ਕਰਨ ਵਾਲੀਆਂ ਗੁਬਾਰੇ ਵਰਗੀਆਂ ਬਣਤਰਾਂ ਕਿਹੜੀਆਂ ਹਨ?", "ਐਲਵੀਓਲੀ (Alveoli)", ["ਐਲਵੀਓਲੀ (Alveoli)", "ਬ੍ਰੋਂਕਾਈ", "ਟ੍ਰੈਕੀਆ", "ਨੈਫਰੋਨ"],
         "The balloon-like structures in human lungs providing surface for gas exchange are:", "Alveoli", ["Alveoli", "Bronchi", "Trachea", "Glomerulus"]),
        ("ਸਰੀਰ ਵਿੱਚ ਖੂਨ ਵਗਣ ਤੋਂ ਰੋਕਣ ਲਈ ਥੱਕਾ (Clot) ਜਮਾਉਣ ਵਿੱਚ ਕਿਹੜੇ ਖੂਨ ਸੈੱਲ ਮਦਦ ਕਰਦੇ ਹਨ?", "ਪਲੇਟਲੈੱਟਸ (Platelets)", ["ਪਲੇਟਲੈੱਟਸ (Platelets)", "ਲਾਲ ਰਕਤਾਣੂ (RBC)", "ਚਿੱਟੇ ਰਕਤਾਣੂ (WBC)", "ਲਿੰਫ"],
         "Which blood cells help in blood clotting at the site of an injury?", "Platelets", ["Platelets", "RBCs", "WBCs", "Lymphocytes"]),
        ("ਗਲਾਈਕੋਲਿਸਿਸ (Glycolysis) ਤੋਂ ਬਾਅਦ ਆਕਸੀਜਨ ਦੀ ਕਮੀ ਵਿੱਚ ਮਾਸਪੇਸ਼ੀਆਂ ਵਿੱਚ ਕੀ ਬਣਦਾ ਹੈ ਜਿਸ ਨਾਲ ਖਿਚਾਅ (Cramps) ਪੈਂਦਾ ਹੈ?", "ਲੈਕਟਿਕ ਐਸਿਡ (Lactic acid)", ["ਲੈਕਟਿਕ ਐਸਿਡ (Lactic acid)", "ਈਥਾਨੋਲ", "ਐਸੀਟਿਕ ਐਸਿਡ", "ਯੂਰਿਕ ਐਸਿਡ"],
         "Accumulation of which substance in muscle cells during anaerobic respiration causes cramps?", "Lactic acid", ["Lactic acid", "Ethanol", "Acetic acid", "Uric acid"])
    ]
    for q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en in c5_data:
        exp_pa = f"ਅਧਿਕਾਰਤ PSEB ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to official PSEB Class 10 Science syllabus: {ans_en} is the correct answer."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch5_pa, "Physiology of Life Processes"))

    # Control and Coordination & Reproduction (20 Qs)
    ch6_pa = "ਅਧਿਆਇ 6: ਕੰਟਰੋਲ, ਤਾਲਮੇਲ ਅਤੇ ਪ੍ਰਜਣਨ (Coordination & Reproduction)"
    c6_data = [
        ("ਤੰਤੂ ਪ੍ਰਣਾਲੀ (Nervous System) ਦੀ ਬੁਨਿਆਦੀ ਇਕਾਈ ਕੀ ਹੈ?", "ਨਿਊਰੋਨ (Neuron)", ["ਨਿਊਰੋਨ (Neuron)", "ਨੈਫਰੋਨ", "ਸਾਈਟੋਨ", "ਐਕਸਨ"],
         "The fundamental structural and functional unit of the nervous system is:", "Neuron", ["Neuron", "Nephron", "Glial cell", "Axon"]),
        ("ਦੋ ਨਿਊਰੋਨਾਂ ਵਿਚਕਾਰਲੇ ਖਾਲੀ ਸਥਾਨ (ਜੋੜ) ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "ਸਿਨੈਪਸ (Synapse)", ["ਸਿਨੈਪਸ (Synapse)", "ਡੈਂਡਰਾਈਟ", "ਐਕਸਨ", "ਨੋਡ ਆਫ਼ ਰੈਨਵੀਅਰ"],
         "The microscopic gap between two adjacent neurons is known as:", "Synapse", ["Synapse", "Dendrite", "Axon", "Myelin sheath"]),
        ("ਮਨੁੱਖੀ ਸਰੀਰ ਦਾ ਸੰਤੁਲਨ ਅਤੇ ਮੁਦਰਾ (Posture & Balance) ਦਿਮਾਗ ਦਾ ਕਿਹੜਾ ਭਾਗ ਕੰਟਰੋਲ ਕਰਦਾ ਹੈ?", "ਸੈਰੀਬੇਲਮ (Cerebellum)", ["ਸੈਰੀਬੇਲਮ (Cerebellum)", "ਸੈਰੀਬ੍ਰਮ (Cerebrum)", "ਮੈਡੁਲਾ", "ਪੌਂਸ"],
         "Which part of human brain controls posture, balance and precision of voluntary actions?", "Cerebellum", ["Cerebellum", "Cerebrum", "Medulla", "Hypothalamus"]),
        ("ਸਾਹ ਲੈਣਾ, ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ ਅਤੇ ਉਲਟੀ ਆਉਣਾ ਵਰਗੀਆਂ ਅਣਇੱਛਤ ਕਿਰਿਆਵਾਂ ਨੂੰ ਦਿਮਾਗ ਦਾ ਕਿਹੜਾ ਭਾਗ ਕੰਟਰੋਲ ਕਰਦਾ ਹੈ?", "ਮੈਡੁਲਾ ਓਬਲੋਂਗੇਟਾ (Medulla)", ["ਮੈਡੁਲਾ ਓਬਲੋਂਗੇਟਾ (Medulla)", "ਸੈਰੀਬ੍ਰਮ", "ਸੈਰੀਬੇਲਮ", "ਥੈਲੇਮਸ"],
         "Involuntary actions such as blood pressure, salivation and vomiting are controlled by:", "Medulla", ["Medulla", "Cerebrum", "Cerebellum", "Optic lobe"]),
        ("ਪੌਦਿਆਂ ਵਿੱਚ ਸੈੱਲ ਵਾਧੇ ਅਤੇ ਪ੍ਰਕਾਸ਼ ਵੱਲ ਮੁੜਨ (Phototropism) ਲਈ ਜ਼ਿੰਮੇਵਾਰ ਹਾਰਮੋਨ ਕਿਹੜਾ ਹੈ?", "ਆਕਸਿਨ (Auxin)", ["ਆਕਸਿਨ (Auxin)", "ਜਿਬਰੇਲਿਨ", "ਸਾਈਟੋਕਾਈਨਿਨ", "ਐਬਸਿਸਿਕ ਐਸਿਡ"],
         "Which plant hormone promotes cell elongation and phototropic curvature?", "Auxin", ["Auxin", "Gibberellin", "Cytokinin", "Abscisic acid"]),
        ("ਪੌਦਿਆਂ ਵਿੱਚ ਪੱਤੇ ਝੜਨ ਅਤੇ ਵਾਧਾ ਰੋਕਣ ਵਾਲਾ ਹਾਰਮੋਨ ਕਿਹੜਾ ਹੈ?", "ਐਬਸਿਸਿਕ ਐਸਿਡ (Abscisic acid)", ["ਐਬਸਿਸਿਕ ਐਸਿਡ (Abscisic acid)", "ਆਕਸਿਨ", "ਜਿਬਰੇਲਿਨ", "ਸਾਈਟੋਕਾਈਨਿਨ"],
         "Which plant hormone is a growth inhibitor causing wilting of leaves?", "Abscisic acid", ["Abscisic acid", "Auxin", "Gibberellin", "Cytokinin"]),
        ("ਥਾਇਰਾਇਡ ਗ੍ਰੰਥੀ ਨੂੰ ਥਾਈਰਾਕਸਿਨ ਹਾਰਮੋਨ ਬਣਾਉਣ ਲਈ ਕਿਸ ਤੱਤ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ?", "ਆਇਓਡੀਨ (Iodine)", ["ਆਇਓਡੀਨ (Iodine)", "ਲੋਹਾ", "ਕੈਲਸ਼ੀਅਮ", "ਫਾਸਫੋਰਸ"],
         "Which dietary mineral is essential for the thyroid gland to synthesize thyroxine?", "Iodine", ["Iodine", "Iron", "Calcium", "Zinc"]),
        ("ਇਨਸੁਲਿਨ ਹਾਰਮੋਨ ਕਿਸ ਗ੍ਰੰਥੀ ਦੁਆਰਾ ਤਿਆਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਜੋ ਬਲੱਡ ਸ਼ੂਗਰ ਨੂੰ ਨਿਯੰਤਰਿਤ ਕਰਦਾ ਹੈ?", "ਲਬਲਬਾ (Pancreas)", ["ਲਬਲਬਾ (Pancreas)", "ਜਿਗਰ", "ਥਾਇਰਾਇਡ", "ਪਿਟਿਊਟਰੀ"],
         "Which endocrine gland secretes insulin to regulate blood sugar levels?", "Pancreas", ["Pancreas", "Liver", "Thyroid", "Adrenal"]),
        ("ਐਮਰਜੈਂਸੀ (ਲੜੋ ਜਾਂ ਭੱਜੋ) ਹਾਰਮੋਨ ਕਿਹੜਾ ਹੈ ਜੋ ਐਡਰੀਨਲ ਗ੍ਰੰਥੀ ਛੱਡਦੀ ਹੈ?", "ਐਡਰੇਨਾਲਿਨ (Adrenaline)", ["ਐਡਰੇਨਾਲਿਨ (Adrenaline)", "ਥਾਈਰਾਕਸਿਨ", "ਐਸਟ੍ਰੋਜਨ", "ਟੈਸਟੋਸਟੀਰੋਨ"],
         "The 'fight-or-flight' emergency hormone secreted by the adrenal glands is:", "Adrenaline", ["Adrenaline", "Thyroxine", "Estrogen", "Growth hormone"]),
        ("ਹਾਈਡਰਾ (Hydra) ਵਿੱਚ ਅਲਿੰਗੀ ਪ੍ਰਜਣਨ ਕਿਸ ਵਿਧੀ ਰਾਹੀਂ ਹੁੰਦਾ ਹੈ?", "ਬਡਿੰਗ (Budding - ਪੁੰਗਰਨਾ)", ["ਬਡਿੰਗ (Budding - ਪੁੰਗਰਨਾ)", "ਦੋ-ਖੰਡਨ", "ਬਹੁ-ਖੰਡਨ", "ਸਪੋਰ ਨਿਰਮਾਣ"],
         "Asexual reproduction in Hydra occurs commonly by:", "Budding", ["Budding", "Binary fission", "Multiple fission", "Spore formation"]),
        ("ਪਲੇਜ਼ਮੋਡੀਅਮ (ਮਲੇਰੀਆ ਪਰਜੀਵੀ) ਕਿਸ ਵਿਧੀ ਦੁਆਰਾ ਪ੍ਰਜਣਨ ਕਰਦਾ ਹੈ?", "ਬਹੁ-ਖੰਡਨ (Multiple fission)", ["ਬਹੁ-ਖੰਡਨ (Multiple fission)", "ਦੋ-ਖੰਡਨ", "ਬਡਿੰਗ", "ਪੁਨਰਜਨਨ"],
         "Plasmodium reproduces asexually inside host RBCs through:", "Multiple fission", ["Multiple fission", "Binary fission", "Budding", "Fragmentation"]),
        ("ਪਲੇਨੇਰੀਆ ਵਿੱਚ ਕੱਟੇ ਹੋਏ ਹਿੱਸਿਆਂ ਤੋਂ ਨਵੇਂ ਜੀਵ ਬਣਨ ਦੀ ਸਮਰੱਥਾ ਕੀ ਅਖਵਾਉਂਦੀ ਹੈ?", "ਪੁਨਰਜਨਨ (Regeneration)", ["ਪੁਨਰਜਨਨ (Regeneration)", "ਵਿਖੰਡਨ", "ਬਡਿੰਗ", "ਕਾਇਕ ਪ੍ਰਜਣਨ"],
         "The capacity of cut body fragments of Planaria to regenerate complete organisms is:", "Regeneration", ["Regeneration", "Budding", "Vegetative propagation", "Binary fission"]),
        ("ਫੁੱਲ ਦਾ ਨਰ ਜਣਨ ਅੰਗ ਕਿਹੜਾ ਹੈ?", "ਪੁੰਕੇਸਰ (Stamen)", ["ਪੁੰਕੇਸਰ (Stamen)", "ਇਸਤਰੀਕੇਸਰ (Carpel/Pistil)", "ਪੰਖੜੀ", "ਹਰੀ ਪੱਤੀ"],
         "The male reproductive organ of a flower is the:", "Stamen", ["Stamen", "Carpel (Pistil)", "Petal", "Sepal"]),
        ("ਫੁੱਲ ਦਾ ਮਾਦਾ ਜਣਨ ਅੰਗ ਕਿਹੜਾ ਹੈ?", "ਇਸਤਰੀਕੇਸਰ (Pistil/Carpel)", ["ਇਸਤਰੀਕੇਸਰ (Pistil/Carpel)", "ਪੁੰਕੇਸਰ", "ਪਰਾਗਕੋਸ਼", "ਤੰਤੂ"],
         "The female reproductive organ of a flower is:", "Carpel / Pistil", ["Carpel / Pistil", "Stamen", "Anther", "Filament"]),
        ("ਪਰਾਗਕਣਾਂ ਦਾ ਪੁੰਕੇਸਰ ਤੋਂ ਇਸਤਰੀਕੇਸਰ ਦੇ ਸਟਿਗਮਾ 'ਤੇ ਤਬਦੀਲ ਹੋਣਾ ਕੀ ਅਖਵਾਉਂਦਾ ਹੈ?", "ਪਰਾਗਣ (Pollination)", ["ਪਰਾਗਣ (Pollination)", "ਨਿਸ਼ੇਚਨ", "ਅੰਕੁਰਨ", "ਗਰਭਧਾਰਨ"],
         "The transfer of pollen grains from anther to stigma of a flower is known as:", "Pollination", ["Pollination", "Fertilization", "Germination", "Translocation"]),
        ("ਮਾਦਾ ਮਨੁੱਖ ਵਿੱਚ ਨਿਸ਼ੇਚਨ (Fertilization) ਕਿੱਥੇ ਹੁੰਦਾ ਹੈ?", "ਫੈਲੋਪੀਅਨ ਟਿਊਬ (ਅੰਡ-ਨਲੀ)", ["ਫੈਲੋਪੀਅਨ ਟਿਊਬ (ਅੰਡ-ਨਲੀ)", "ਬੱਚੇਦਾਨੀ (Uterus)", "ਅੰਡਕੋਸ਼ (Ovary)", "ਯੋਨੀ (Vagina)"],
         "In human females, fertilization of ovum by sperm occurs in the:", "Fallopian tube (Oviduct)", ["Fallopian tube (Oviduct)", "Uterus", "Ovary", "Cervix"]),
        ("ਮਨੁੱਖੀ ਭਰੂਣ ਨੂੰ ਮਾਂ ਦੇ ਖੂਨ ਤੋਂ ਪੋਸ਼ਣ ਕਿਸ ਅੰਗ ਦੁਆਰਾ ਮਿਲਦਾ ਹੈ?", "ਪਲੈਸੈਂਟਾ (Placenta - ਨਾਲ਼)", ["ਪਲੈਸੈਂਟਾ (Placenta - ਨਾਲ਼)", "ਅੰਡ-ਨਲੀ", "ਗਰਭਪਾਤ", "ਯੋਨੀ"],
         "The specialized vascular tissue through which the embryo receives nutrition from mother is:", "Placenta", ["Placenta", "Oviduct", "Umbilical cord only", "Amnion"]),
        ("ਮਰਦਾਂ ਵਿੱਚ ਨਸਬੰਦੀ (Surgical contraceptive method) ਕੀ ਅਖਵਾਉਂਦੀ ਹੈ?", "ਵੈਸੈਕਟੋਮੀ (Vasectomy)", ["ਵੈਸੈਕਟੋਮੀ (Vasectomy)", "ਟਿਊਬੈਕਟੋਮੀ (Tubectomy)", "ਕਾਪਰ-ਟੀ", "ਗਰਭ ਨਿਰੋਧਕ ਗੋਲੀਆਂ"],
         "The surgical method of contraception in human males is known as:", "Vasectomy", ["Vasectomy", "Tubectomy", "Copper-T", "Barrier method"]),
        ("ਔਰਤਾਂ ਵਿੱਚ ਨਸਬੰਦੀ ਵਿਧੀ ਕੀ ਅਖਵਾਉਂਦੀ ਹੈ?", "ਟਿਊਬੈਕਟੋਮੀ (Tubectomy)", ["ਟਿਊਬੈਕਟੋਮੀ (Tubectomy)", "ਵੈਸੈਕਟੋਮੀ", "ਲੂਪ", "ਕੰਡੋਮ"],
         "The surgical method of contraception in human females is called:", "Tubectomy", ["Tubectomy", "Vasectomy", "Copper-T insertion", "IUD"]),
        ("ਕਾਪਰ-ਟੀ (Copper-T) ਕਿੱਥੇ ਲਗਾਈ ਜਾਂਦੀ ਹੈ?", "ਬੱਚੇਦਾਨੀ (Uterus) ਵਿੱਚ", ["ਬੱਚੇਦਾਨੀ (Uterus) ਵਿੱਚ", "ਅੰਡ-ਨਲੀ ਵਿੱਚ", "ਅੰਡਕੋਸ਼ ਵਿੱਚ", "ਯੋਨੀ ਵਿੱਚ"],
         "Copper-T is an intrauterine contraceptive device placed in the:", "Uterus", ["Uterus", "Fallopian tube", "Ovary", "Vagina"])
    ]
    for q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en in c6_data:
        exp_pa = f"ਅਧਿਕਾਰਤ PSEB ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to official PSEB Class 10 Science syllabus: {ans_en} is the correct answer."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch6_pa, "Hormonal Regulation and Reproductive Biology"))

    # Light & Human Eye (25 Qs)
    ch7_pa = "ਅਧਿਆਇ 7: ਪ੍ਰਕਾਸ਼ ਅਤੇ ਮਨੁੱਖੀ ਅੱਖ (Light & Human Eye)"
    c7_data = [
        ("ਗੋਲਾਕਾਰ ਦਰਪਣ ਦੇ ਫੋਕਸ ਦੂਰੀ (f) ਅਤੇ ਵਕਰਤਾ ਅਰਧ-ਵਿਆਸ (R) ਵਿੱਚ ਕੀ ਸੰਬੰਧ ਹੈ?", "R = 2f (ਜਾਂ f = R/2)", ["R = 2f (ਜਾਂ f = R/2)", "f = 2R", "R = f", "f = R²"],
         "What is the relation between focal length (f) and radius of curvature (R) of a spherical mirror?", "R = 2f (or f = R/2)", ["R = 2f (or f = R/2)", "f = 2R", "R = f", "f = R²"]),
        ("ਵਾਹਨਾਂ ਵਿੱਚ ਪਿੱਛੇ ਦੇਖਣ ਵਾਲੇ ਦਰਪਣ (Rear-view mirror) ਵਜੋਂ ਕਿਹੜਾ ਦਰਪਣ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ?", "ਉੱਤਲ ਦਰਪਣ (Convex Mirror)", ["ਉੱਤਲ ਦਰਪਣ (Convex Mirror)", "ਅਵਤਲ ਦਰਪਣ", "ਸਮਤਲ ਦਰਪਣ", "ਸਿਲੰਡਰੀ ਦਰਪਣ"],
         "Which type of mirror is universally used as a rear-view mirror in vehicles?", "Convex mirror", ["Convex mirror", "Concave mirror", "Plane mirror", "Parabolic mirror"]),
        ("ਦੰਦਾਂ ਦੇ ਡਾਕਟਰ ਮਰੀਜ਼ਾਂ ਦੇ ਦੰਦਾਂ ਦਾ ਵੱਡਾ ਪ੍ਰਤੀਬਿੰਬ ਦੇਖਣ ਲਈ ਕਿਹੜਾ ਦਰਪਣ ਵਰਤਦੇ ਹਨ?", "ਅਵਤਲ ਦਰਪਣ (Concave Mirror)", ["ਅਵਤਲ ਦਰਪਣ (Concave Mirror)", "ਉੱਤਲ ਦਰਪਣ", "ਸਮਤਲ ਦਰਪਣ", "ਉੱਤਲ ਲੈਂਜ਼"],
         "Dentists use which type of mirror to examine magnified images of teeth?", "Concave mirror", ["Concave mirror", "Convex mirror", "Plane mirror", "Convex lens"]),
        ("ਲੈਂਜ਼ ਦੀ ਸ਼ਕਤੀ (Power of Lens) ਦਾ SI ਯੂਨਿਟ ਕੀ ਹੈ?", "ਡਾਇਓਪਟਰ (Dioptre - D)", ["ਡਾਇਓਪਟਰ (Dioptre - D)", "ਮੀਟਰ", "ਸੈਂਟੀਮੀਟਰ", "ਵਾਟ"],
         "What is the SI unit of power of a lens?", "Dioptre (D)", ["Dioptre (D)", "Meter", "Centimeter", "Watt"]),
        ("2 ਮੀਟਰ ਫੋਕਸ ਦੂਰੀ ਵਾਲੇ ਅਵਤਲ ਲੈਂਜ਼ ਦੀ ਸ਼ਕਤੀ ਕੀ ਹੋਵੇਗੀ?", "-0.5 D", ["-0.5 D", "+0.5 D", "-2 D", "+2 D"],
         "What is the power of a concave lens of focal length 2 meters?", "-0.5 D", ["-0.5 D", "+0.5 D", "-2 D", "+2 D"]),
        ("ਸਾਧਾਰਨ ਮਨੁੱਖੀ ਅੱਖ ਲਈ ਸਪੱਸ਼ਟ ਦ੍ਰਿਸ਼ਟੀ ਦੀ ਨਿਊਨਤਮ ਦੂਰੀ ਕਿੰਨੀ ਹੁੰਦੀ ਹੈ?", "25 cm", ["25 cm", "25 m", "ਅਨੰਤ", "2.5 cm"],
         "The least distance of distinct vision for a normal young human eye is:", "25 cm", ["25 cm", "25 m", "Infinity", "2.5 cm"]),
        ("ਸਾਧਾਰਨ ਮਨੁੱਖੀ ਅੱਖ ਦਾ ਦੂਰ ਬਿੰਦੂ (Far point) ਕਿੱਥੇ ਹੁੰਦਾ ਹੈ?", "ਅਨੰਤ (Infinity) 'ਤੇ", ["ਅਨੰਤ (Infinity) 'ਤੇ", "25 m 'ਤੇ", "1 km 'ਤੇ", "100 m 'ਤੇ"],
         "The far point of a normal human eye is located at:", "Infinity", ["Infinity", "25 meters", "1 kilometer", "100 meters"]),
        ("ਮਨੁੱਖੀ ਅੱਖ ਵਿੱਚ ਕਿਸੇ ਵਸਤੂ ਦਾ ਪ੍ਰਤੀਬਿੰਬ ਕਿੱਥੇ ਬਣਦਾ ਹੈ?", "ਰੈਟੀਨਾ (Retina - ਪਰਦੇ) 'ਤੇ", ["ਰੈਟੀਨਾ (Retina - ਪਰਦੇ) 'ਤੇ", "ਕਾਰਨੀਆ 'ਤੇ", "ਪੁਤਲੀ 'ਤੇ", "ਆਇਰਿਸ 'ਤੇ"],
         "In the human eye, the image of an object is formed on the:", "Retina", ["Retina", "Cornea", "Pupil", "Iris"]),
        ("ਅੱਖ ਦੇ ਲੈਂਜ਼ ਦੀ ਫੋਕਸ ਦੂਰੀ ਨੂੰ ਕਿਸ ਮਾਸਪੇਸ਼ੀਆਂ ਦੁਆਰਾ ਬਦਲਿਆ ਜਾਂਦਾ ਹੈ?", "ਸਿਲਿਅਰੀ ਮਾਸਪੇਸ਼ੀਆਂ (Ciliary muscles)", ["ਸਿਲਿਅਰੀ ਮਾਸਪੇਸ਼ੀਆਂ (Ciliary muscles)", "ਆਇਰਿਸ", "ਕਾਰਨੀਆ", "ਰੈਟੀਨਾ"],
         "The focal length of the eye lens is adjusted by the action of:", "Ciliary muscles", ["Ciliary muscles", "Iris", "Cornea", "Pupil"]),
        ("ਨੇੜੇ ਦੀਆਂ ਵਸਤੂਆਂ ਸਾਫ਼ ਦਿਖਾਈ ਦੇਣ ਪਰ ਦੂਰ ਦੀਆਂ ਸਾਫ਼ ਨਾ ਦਿਖਣ ਦੇ ਨੁਕਸ ਨੂੰ ਕੀ ਕਹਿੰਦੇ ਹਨ?", "ਨਿਕਟ ਦ੍ਰਿਸ਼ਟੀ ਦੋਸ਼ (Myopia)", ["ਨਿਕਟ ਦ੍ਰਿਸ਼ਟੀ ਦੋਸ਼ (Myopia)", "ਦੂਰ ਦ੍ਰਿਸ਼ਟੀ ਦੋਸ਼ (Hypermetropia)", "ਜਰਾ ਦ੍ਰਿਸ਼ਟੀ ਦੋਸ਼", "ਮੋਤੀਆਬਿੰਦ"],
         "The eye defect in which a person can see near objects clearly but cannot see distant objects distinctly is:", "Myopia (Nearsightedness)", ["Myopia (Nearsightedness)", "Hypermetropia (Farsightedness)", "Presbyopia", "Cataract"]),
        ("ਮਾਇਓਪੀਆ (ਨਿਕਟ ਦ੍ਰਿਸ਼ਟੀ ਦੋਸ਼) ਨੂੰ ਠੀਕ ਕਰਨ ਲਈ ਕਿਸ ਲੈਂਜ਼ ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ?", "ਅਵਤਲ ਲੈਂਜ਼ (Concave Lens)", ["ਅਵਤਲ ਲੈਂਜ਼ (Concave Lens)", "ਉੱਤਲ ਲੈਂਜ਼", "ਬਾਈਫੋਕਲ ਲੈਂਜ਼", "ਸਮਤਲ ਕੱਚ"],
         "Myopia can be corrected by using spectacles fitted with a suitable:", "Concave lens", ["Concave lens", "Convex lens", "Bifocal lens", "Cylindrical lens"]),
        ("ਹਾਈਪਰਮੈਟ੍ਰੋਪੀਆ (ਦੂਰ ਦ੍ਰਿਸ਼ਟੀ ਦੋਸ਼) ਨੂੰ ਠੀਕ ਕਰਨ ਲਈ ਕਿਸ ਲੈਂਜ਼ ਦੀ ਵਰਤੋਂ ਹੁੰਦੀ ਹੈ?", "ਉੱਤਲ ਲੈਂਜ਼ (Convex Lens)", ["ਉੱਤਲ ਲੈਂਜ਼ (Convex Lens)", "ਅਵਤਲ ਲੈਂਜ਼", "ਸਿਲੰਡਰੀ ਲੈਂਜ਼", "ਕੋਈ ਨਹੀਂ"],
         "Hypermetropia is corrected using spectacles equipped with a:", "Convex lens", ["Convex lens", "Concave lens", "Plano-concave lens", "Cylindrical lens"]),
        ("ਤਾਰੇ ਕਿਸ ਪ੍ਰਕਾਸ਼ੀ ਘਟਨਾ ਕਾਰਨ ਟਿਮਟਿਮਾਉਂਦੇ ਹਨ?", "ਵਾਯੂਮੰਡਲੀ ਅਪਵਰਤਨ (Atmospheric Refraction)", ["ਵਾਯੂਮੰਡਲੀ ਅਪਵਰਤਨ (Atmospheric Refraction)", "ਪ੍ਰਕਾਸ਼ ਦਾ ਖਿੰਡਾਅ", "ਪੂਰਨ ਅੰਦਰੂਨੀ ਪਰਾਵਰਤਨ", "ਪ੍ਰਕਾਸ਼ ਦਾ ਵਰਣ-ਵਿਖੇਪਣ"],
         "Twinkling of stars in the night sky is caused by:", "Atmospheric refraction", ["Atmospheric refraction", "Scattering of light", "Total internal reflection", "Dispersion of light"]),
        ("ਅਸਮਾਨ ਦਾ ਨੀਲਾ ਰੰਗ ਕਿਸ ਕਾਰਨ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ?", "ਪ੍ਰਕਾਸ਼ ਦਾ ਖਿੰਡਾਅ (Scattering of Light)", ["ਪ੍ਰਕਾਸ਼ ਦਾ ਖਿੰਡਾਅ (Scattering of Light)", "ਪ੍ਰਕਾਸ਼ ਦਾ ਅਪਵਰਤਨ", "ਪ੍ਰਕਾਸ਼ ਦਾ ਪਰਾਵਰਤਨ", "ਵਰਣ-ਵਿਖੇਪਣ"],
         "The blue colour of the clear sky is caused by:", "Scattering of light", ["Scattering of light", "Atmospheric refraction", "Reflection of light", "Dispersion of light"]),
        ("ਸੂਰਜ ਚੜ੍ਹਨ ਅਤੇ ਡੁੱਬਣ ਸਮੇਂ ਸੂਰਜ ਲਾਲ ਰੰਗ ਦਾ ਕਿਉਂ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ?", "ਲਾਲ ਰੰਗ ਦੀ ਤਰੰਗ ਲੰਬਾਈ ਵੱਧ ਹੋਣ ਕਾਰਨ ਘੱਟ ਖਿੰਡਣਾ", ["ਲਾਲ ਰੰਗ ਦੀ ਤਰੰਗ ਲੰਬਾਈ ਵੱਧ ਹੋਣ ਕਾਰਨ ਘੱਟ ਖਿੰਡਣਾ", "ਸੂਰਜ ਦਾ ਤਾਪਮਾਨ ਵੱਧ ਹੋਣਾ", "ਨੀਲਾ ਰੰਗ ਸੋਖ ਲਿਆ ਜਾਣਾ", "ਕੋਈ ਨਹੀਂ"],
         "At sunrise and sunset, the sun appears reddish primarily because:", "Red light has longer wavelength and scatters the least", ["Red light has longer wavelength and scatters the least", "Atmosphere absorbs blue light completely", "Higher sun temperature", "Total internal reflection"]),
        ("ਪ੍ਰਿਜ਼ਮ ਵਿੱਚੋਂ ਲੰਘਣ 'ਤੇ ਚਿੱਟੇ ਪ੍ਰਕਾਸ਼ ਦਾ ਸੱਤ ਰੰਗਾਂ ਵਿੱਚ ਵੰਡਿਆ ਜਾਣਾ ਕੀ ਅਖਵਾਉਂਦਾ ਹੈ?", "ਵਰਣ-ਵਿਖੇਪਣ (Dispersion of Light)", ["ਵਰਣ-ਵਿਖੇਪਣ (Dispersion of Light)", "ਪਰਾਵਰਤਨ", "ਅਪਵਰਤਨ", "ਖਿੰਡਾਅ"],
         "The splitting of white light into its component spectrum of seven colours by a glass prism is called:", "Dispersion of light", ["Dispersion of light", "Reflection", "Refraction", "Interference"]),
        ("ਸਤਰੰਗੀ ਪੀਂਘ (Rainbow) ਕਿਸਦਾ ਸਾਂਝਾ ਪ੍ਰਭਾਵ ਹੈ?", "ਵਰਣ-ਵਿਖੇਪਣ, ਅਪਵਰਤਨ ਅਤੇ ਅੰਦਰੂਨੀ ਪਰਾਵਰਤਨ", ["ਵਰਣ-ਵਿਖੇਪਣ, ਅਪਵਰਤਨ ਅਤੇ ਅੰਦਰੂਨੀ ਪਰਾਵਰਤਨ", "ਸਿਰਫ਼ ਪਰਾਵਰਤਨ", "ਸਿਰਫ਼ ਖਿੰਡਾਅ", "ਸਿਰਫ਼ ਸ਼ੋਸ਼ਣ"],
         "The formation of a rainbow in the sky is caused by a combined effect of:", "Dispersion, refraction and internal reflection", ["Dispersion, refraction and internal reflection", "Only reflection", "Only scattering", "Only absorption"]),
        ("ਕਿਸ ਰੰਗ ਦੇ ਪ੍ਰਕਾਸ਼ ਦੀ ਤਰੰਗ-ਲੰਬਾਈ (Wavelength) ਸਭ ਤੋਂ ਵੱਧ ਹੁੰਦੀ ਹੈ?", "ਲਾਲ ਰੰਗ", ["ਲਾਲ ਰੰਗ", "ਜਾਮਣੀ ਰੰਗ", "ਨੀਲਾ ਰੰਗ", "ਪੀਲਾ ਰੰਗ"],
         "Which visible colour of light has the longest wavelength in spectrum?", "Red light", ["Red light", "Violet light", "Blue light", "Green light"]),
        ("ਕਿਸ ਰੰਗ ਦੇ ਪ੍ਰਕਾਸ਼ ਦਾ ਝੁਕਾਅ (Deviation) ਪ੍ਰਿਜ਼ਮ ਵਿੱਚ ਸਭ ਤੋਂ ਵੱਧ ਹੁੰਦਾ ਹੈ?", "ਜਾਮਣੀ ਰੰਗ (Violet)", ["ਜਾਮਣੀ ਰੰਗ (Violet)", "ਲਾਲ ਰੰਗ", "ਪੀਲਾ ਰੰਗ", "ਸੰਤਰੀ ਰੰਗ"],
         "Which colour of light undergoes maximum deviation when passing through a prism?", "Violet", ["Violet", "Red", "Yellow", "Orange"]),
        ("ਕਿਸੇ ਮਾਧਿਅਮ ਦੇ ਅਪਵਰਤਨ ਅੰਕ (Refractive index n) ਦਾ ਸੂਤਰ ਕੀ ਹੈ?", "n = c / v (ਹਵਾ ਵਿੱਚ ਚਾਲ / ਮਾਧਿਅਮ ਵਿੱਚ ਚਾਲ)", ["n = c / v (ਹਵਾ ਵਿੱਚ ਚਾਲ / ਮਾਧਿਅਮ ਵਿੱਚ ਚਾਲ)", "n = v / c", "n = c × v", "n = c² / v"],
         "Absolute refractive index (n) of a medium is defined as:", "n = c / v (speed in vacuum / speed in medium)", ["n = c / v (speed in vacuum / speed in medium)", "n = v / c", "n = c × v", "n = c² / v"]),
        ("ਹੀਰੇ ਦਾ ਅਪਵਰਤਨ ਅੰਕ ਲਗਭਗ ਕਿੰਨਾ ਹੁੰਦਾ ਹੈ?", "2.42 (ਸਭ ਤੋਂ ਵੱਧ)", ["2.42 (ਸਭ ਤੋਂ ਵੱਧ)", "1.33", "1.5", "1.0003"],
         "What is the optical refractive index of diamond?", "2.42 (highest)", ["2.42 (highest)", "1.33", "1.5", "1.0003"]),
        ("ਸਨੈੱਲ ਦਾ ਅਪਵਰਤਨ ਨਿਯਮ ਕੀ ਹੈ?", "sin i / sin r = ਸਥਿਰਾਇਕ (Constant)", ["sin i / sin r = ਸਥਿਰਾਇਕ (Constant)", "cos i / cos r = ਸਥਿਰਾਇਕ", "tan i / tan r = 1", "sin i × sin r = 1"],
         "What is Snell's Law of refraction for light?", "sin i / sin r = constant", ["sin i / sin r = constant", "cos i / cos r = constant", "tan i / tan r = 1", "sin i × sin r = 1"]),
        ("ਦਰਪਣ ਸੂਤਰ (Mirror Formula) ਕਿਹੜਾ ਹੈ?", "1/v + 1/u = 1/f", ["1/v + 1/u = 1/f", "1/v - 1/u = 1/f", "v + u = f", "1/f = u / v"],
         "Which equation represents the standard Mirror Formula?", "1/v + 1/u = 1/f", ["1/v + 1/u = 1/f", "1/v - 1/u = 1/f", "v + u = f", "1/f = u / v"]),
        ("ਲੈਂਜ਼ ਸੂਤਰ (Lens Formula) ਕਿਹੜਾ ਹੈ?", "1/v - 1/u = 1/f", ["1/v - 1/u = 1/f", "1/v + 1/u = 1/f", "v - u = f", "1/f = u / v"],
         "Which equation correctly represents the standard Lens Formula?", "1/v - 1/u = 1/f", ["1/v - 1/u = 1/f", "1/v + 1/u = 1/f", "v - u = f", "1/f = u / v"]),
        ("ਖ਼ਤਰੇ ਦੇ ਸੰਕੇਤ ਸਿਗਨਲ ਲਾਲ ਰੰਗ ਦੇ ਕਿਉਂ ਹੁੰਦੇ ਹਨ?", "ਕਿਉਂਕਿ ਲਾਲ ਰੰਗ ਧੂੰਏਂ ਅਤੇ ਧੁੰਦ ਵਿੱਚ ਸਭ ਤੋਂ ਘੱਟ ਖਿੰਡਦਾ ਹੈ", ["ਕਿਉਂਕਿ ਲਾਲ ਰੰਗ ਧੂੰਏਂ ਅਤੇ ਧੁੰਦ ਵਿੱਚ ਸਭ ਤੋਂ ਘੱਟ ਖਿੰਡਦਾ ਹੈ", "ਲਾਲ ਰੰਗ ਦੀ ਚਾਲ ਵੱਧ ਹੁੰਦੀ ਹੈ", "ਅੱਖਾਂ ਲਈ ਆਰਾਮਦਾਇਕ ਹੁੰਦਾ ਹੈ", "ਕੋਈ ਨਹੀਂ"],
         "Why are danger signal lights universally painted red?", "Red light scatters least by smoke and fog", ["Red light scatters least by smoke and fog", "Red light travels fastest", "Comfortable to human eyes", "High absorption"])
    ]
    for q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en in c7_data:
        exp_pa = f"ਅਧਿਕਾਰਤ PSEB ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to official PSEB Class 10 Science syllabus: {ans_en} is the correct answer."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch7_pa, "Optics and Human Eye Phenomena"))

    # Electricity & Magnetic Effects & Environment (25 Qs - Total = 205 MCQs)
    ch8_pa = "ਅਧਿਆਇ 8: ਬਿਜਲੀ, ਚੁੰਬਕਤਾ ਅਤੇ ਵਾਤਾਵਰਨ (Electricity & Magnetism)"
    c8_data = [
        ("ਬਿਜਲਈ ਧਾਰਾ (Electric Current) ਦਾ SI ਯੂਨਿਟ ਕੀ ਹੈ?", "ਐਂਪੀਅਰ (Ampere - A)", ["ਐਂਪੀਅਰ (Ampere - A)", "ਵੋਲਟ", "ਓਹਮ", "ਜੂਲ"],
         "What is the SI unit of electric current?", "Ampere (A)", ["Ampere (A)", "Volt", "Ohm", "Joule"]),
        ("ਬਿਜਲਈ ਪੋਟੈਂਸ਼ੀਅਲ ਅੰਤਰ (Potential Difference) ਦਾ SI ਯੂਨਿਟ ਕੀ ਹੈ?", "ਵੋਲਟ (Volt - V)", ["ਵੋਲਟ (Volt - V)", "ਐਂਪੀਅਰ", "ਓਹਮ", "ਵਾਟ"],
         "What is the SI unit of electric potential difference?", "Volt (V)", ["Volt (V)", "Ampere", "Ohm", "Watt"]),
        ("ਓਹਮ ਦਾ ਨਿਯਮ (Ohm's Law) ਕਿਸ ਸਮੀਕਰਨ ਦੁਆਰਾ ਦਰਸਾਇਆ ਜਾਂਦਾ ਹੈ?", "V = IR", ["V = IR", "I = VR", "R = VI", "P = VI"],
         "Which equation represents Ohm's Law?", "V = IR", ["V = IR", "I = VR", "R = VI", "P = VI"]),
        ("ਪ੍ਰਤੀਰੋਧ (Resistance) ਦਾ SI ਯੂਨਿਟ ਕੀ ਹੈ?", "ਓਹਮ (Ohm - Ω)", ["ਓਹਮ (Ohm - Ω)", "ਵੋਲਟ", "ਐਂਪੀਅਰ", "ਓਹਮ-ਮੀਟਰ"],
         "What is the SI unit of electric resistance?", "Ohm (Ω)", ["Ohm (Ω)", "Volt", "Ampere", "Ohm-meter"]),
        ("ਪ੍ਰਤੀਰੋਧਕਤਾ (Resistivity) ਦਾ SI ਯੂਨਿਟ ਕੀ ਹੈ?", "ਓਹਮ-ਮੀਟਰ (Ω·m)", ["ਓਹਮ-ਮੀਟਰ (Ω·m)", "ਓਹਮ", "ਓਹਮ/ਮੀਟਰ", "ਵੋਲਟ/ਮੀਟਰ"],
         "What is the SI unit of electrical resistivity?", "Ohm-meter (Ω·m)", ["Ohm-meter (Ω·m)", "Ohm", "Ohm/meter", "Volt/meter"]),
        ("ਲੜੀਬੱਧ (Series) ਜੋੜ ਵਿੱਚ ਜੋੜੇ ਗਏ ਪ੍ਰਤੀਰੋਧਾਂ ਦਾ ਕੁੱਲ ਪ੍ਰਤੀਰੋਧ ਕੀ ਹੁੰਦਾ ਹੈ?", "R = R₁ + R₂ + R₃", ["R = R₁ + R₂ + R₃", "1/R = 1/R₁ + 1/R₂", "R = R₁ × R₂", "R = (R₁+R₂)/2"],
         "Total equivalent resistance of three resistors connected in series is:", "R = R₁ + R₂ + R₃", ["R = R₁ + R₂ + R₃", "1/R = 1/R₁ + 1/R₂ + 1/R₃", "R = R₁ × R₂ × R₃", "R = (R₁+R₂+R₃)/3"]),
        ("ਸਮਾਂਤਰ (Parallel) ਜੋੜ ਵਿੱਚ ਜੋੜੇ ਗਏ ਪ੍ਰਤੀਰੋਧਾਂ ਦਾ ਕੁੱਲ ਪ੍ਰਤੀਰੋਧ ਕੀ ਹੁੰਦਾ ਹੈ?", "1/R = 1/R₁ + 1/R₂ + 1/R₃", ["1/R = 1/R₁ + 1/R₂ + 1/R₃", "R = R₁ + R₂ + R₃", "R = R₁ × R₂", "1/R = R₁ + R₂"],
         "Equivalent resistance of three resistors connected in parallel is given by:", "1/R = 1/R₁ + 1/R₂ + 1/R₃", ["1/R = 1/R₁ + 1/R₂ + 1/R₃", "R = R₁ + R₂ + R₃", "R = R₁ × R₂ × R₃", "1/R = R₁ + R₂"]),
        ("ਜੂਲ ਦਾ ਤਾਪਣ ਨਿਯਮ (Joule's Law of Heating) ਕੀ ਹੈ?", "H = I²Rt", ["H = I²Rt", "H = IRt", "H = VIt²", "H = I²R/t"],
         "Which formula expresses Joule's Law of Heating?", "H = I²Rt", ["H = I²Rt", "H = IRt", "H = VIt²", "H = I²R/t"]),
        ("ਬਿਜਲਈ ਸ਼ਕਤੀ (Electric Power) ਦਾ SI ਯੂਨਿਟ ਕੀ ਹੈ?", "ਵਾਟ (Watt - W)", ["ਵਾਟ (Watt - W)", "ਜੂਲ", "ਕਿਲੋਵਾਟ-ਘੰਟਾ", "ਵੋਲਟ"],
         "What is the SI unit of electric power?", "Watt (W)", ["Watt (W)", "Joule", "Kilowatt-hour", "Ampere"]),
        ("1 ਕਿਲੋਵਾਟ-ਘੰਟਾ (1 kWh) ਵਪਾਰਕ ਇਕਾਈ ਕਿੰਨੇ ਜੂਲ ਦੇ ਬਰਾਬਰ ਹੁੰਦੀ ਹੈ?", "3.6 × 10⁶ J", ["3.6 × 10⁶ J", "3.6 × 10⁵ J", "1000 J", "3600 J"],
         "One commercial unit of electrical energy (1 kWh) equals how many Joules?", "3.6 × 10⁶ J", ["3.6 × 10⁶ J", "3.6 × 10⁵ J", "1000 J", "3600 J"]),
        ("ਬਿਜਲਈ ਫਿਊਜ਼ (Fuse wire) ਦਾ ਗੁਣ ਕੀ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ?", "ਉੱਚ ਪ੍ਰਤੀਰੋਧ ਅਤੇ ਘੱਟ ਪਿਘਲਣ ਦਰਜਾ (Low melting point)", ["ਉੱਚ ਪ੍ਰਤੀਰੋਧ ਅਤੇ ਘੱਟ ਪਿਘਲਣ ਦਰਜਾ (Low melting point)", "ਉੱਚ ਪਿਘਲਣ ਦਰਜਾ", "ਘੱਟ ਪ੍ਰਤੀਰੋਧ ਅਤੇ ਉੱਚ ਪਿਘਲਣ ਦਰਜਾ", "ਕੋਈ ਨਹੀਂ"],
         "An electric safety fuse wire must possess:", "High resistance and low melting point", ["High resistance and low melting point", "High melting point and high resistance", "Low resistance and high melting point", "Zero resistance"]),
        ("ਸਿੱਧੀ ਚਾਲਕ ਤਾਰ ਵਿੱਚ ਬਿਜਲਈ ਧਾਰਾ ਕਾਰਨ ਚੁੰਬਕੀ ਖੇਤਰ ਦੀ ਦਿਸ਼ਾ ਕਿਸ ਨਿਯਮ ਨਾਲ ਪਤਾ ਕੀਤੀ ਜਾਂਦੀ ਹੈ?", "ਸੱਜੇ ਹੱਥ ਦੇ ਅੰਗੂਠੇ ਦਾ ਨਿਯਮ (Right-Hand Thumb Rule)", ["ਸੱਜੇ ਹੱਥ ਦੇ ਅੰਗੂਠੇ ਦਾ ਨਿਯਮ (Right-Hand Thumb Rule)", "ਫਲੇਮਿੰਗ ਦਾ ਖੱਬਾ ਹੱਥ ਨਿਯਮ", "ਫਲੇਮਿੰਗ ਦਾ ਸੱਜਾ ਹੱਥ ਨਿਯਮ", "ਲੈਂਜ਼ ਦਾ ਨਿਯਮ"],
         "Direction of magnetic field around a straight current-carrying conductor is determined by:", "Right-Hand Thumb Rule", ["Right-Hand Thumb Rule", "Fleming's Left-Hand Rule", "Fleming's Right-Hand Rule", "Faraday's Law"]),
        ("ਚੁੰਬਕੀ ਖੇਤਰ ਵਿੱਚ ਰੱਖੇ ਚਾਲਕ 'ਤੇ ਲੱਗਣ ਵਾਲੇ ਬਲ ਦੀ ਦਿਸ਼ਾ ਕਿਸ ਨਿਯਮ ਨਾਲ ਪਤਾ ਕੀਤੀ ਜਾਂਦੀ ਹੈ?", "ਫਲੇਮਿੰਗ ਦਾ ਖੱਬੇ ਹੱਥ ਦਾ ਨਿਯਮ (Fleming's Left-Hand Rule)", ["ਫਲੇਮਿੰਗ ਦਾ ਖੱਬੇ ਹੱਥ ਦਾ ਨਿਯਮ (Fleming's Left-Hand Rule)", "ਫਲੇਮਿੰਗ ਦਾ ਸੱਜਾ ਹੱਥ ਨਿਯਮ", "ਸੱਜੇ ਹੱਥ ਦੇ ਅੰਗੂਠੇ ਦਾ ਨਿਯਮ", "ਓਹਮ ਦਾ ਨਿਯਮ"],
         "Direction of mechanical force on a current-carrying conductor placed in magnetic field is given by:", "Fleming's Left-Hand Rule", ["Fleming's Left-Hand Rule", "Fleming's Right-Hand Rule", "Right-Hand Thumb Rule", "Ampere's Rule"]),
        ("ਇਲੈਕਟ੍ਰਿਕ ਮੋਟਰ ਕਿਹੜੀ ਊਰਜਾ ਨੂੰ ਕਿਸ ਵਿੱਚ ਬਦਲਦੀ ਹੈ?", "ਬਿਜਲਈ ਊਰਜਾ ਨੂੰ ਮਕੈਨੀਕਲ ਊਰਜਾ ਵਿੱਚ", ["ਬਿਜਲਈ ਊਰਜਾ ਨੂੰ ਮਕੈਨੀਕਲ ਊਰਜਾ ਵਿੱਚ", "ਮਕੈਨੀਕਲ ਊਰਜਾ ਨੂੰ ਬਿਜਲਈ ਊਰਜਾ ਵਿੱਚ", "ਰਸਾਇਣਿਕ ਊਰਜਾ ਨੂੰ ਬਿਜਲੀ ਵਿੱਚ", "ਤਾਪ ਊਰਜਾ ਨੂੰ ਬਿਜਲੀ ਵਿੱਚ"],
         "An electric motor is a device that converts:", "Electrical energy into mechanical energy", ["Electrical energy into mechanical energy", "Mechanical energy into electrical energy", "Chemical into electrical", "Heat into mechanical"]),
        ("ਇਲੈਕਟ੍ਰਿਕ ਜਨਰੇਟਰ (ਡਾਇਨਮੋ) ਕਿਸ ਸਿਧਾਂਤ 'ਤੇ ਕੰਮ ਕਰਦਾ ਹੈ?", "ਇਲੈਕਟ੍ਰੋਮੈਗਨੈਟਿਕ ਇੰਡਕਸ਼ਨ (Electromagnetic Induction)", ["ਇਲੈਕਟ੍ਰੋਮੈਗਨੈਟਿਕ ਇੰਡਕਸ਼ਨ (Electromagnetic Induction)", "ਜੂਲ ਦਾ ਤਾਪਣ ਪ੍ਰਭਾਵ", "ਸਵੈ-ਪ੍ਰੇਰਣ", "ਚੁੰਬਕੀ ਆਕਰਸ਼ਣ"],
         "An electric generator functions on the scientific principle of:", "Electromagnetic induction", ["Electromagnetic induction", "Joule's heating effect", "Chemical effect of current", "Electrostatic induction"]),
        ("ਭਾਰਤ ਵਿੱਚ ਘਰੇਲੂ ਏ.ਸੀ. (AC) ਬਿਜਲੀ ਦੀ ਵੋਲਟੇਜ ਅਤੇ ਫ੍ਰੀਕੁਐਂਸੀ ਕਿੰਨੀ ਹੁੰਦੀ ਹੈ?", "220 V ਅਤੇ 50 Hz", ["220 V ਅਤੇ 50 Hz", "110 V ਅਤੇ 60 Hz", "220 V ਅਤੇ 60 Hz", "440 V ਅਤੇ 50 Hz"],
         "In India, domestic alternating current (AC) power supply has voltage and frequency of:", "220 V and 50 Hz", ["220 V and 50 Hz", "110 V and 60 Hz", "220 V and 60 Hz", "440 V and 50 Hz"]),
        ("ਘਰੇਲੂ ਬਿਜਲੀ ਸਰਕਟ ਵਿੱਚ ਲਾਈਵ ਤਾਰ (Live wire) ਦਾ ਰੰਗ ਆਮ ਤੌਰ 'ਤੇ ਕਿਹੜਾ ਹੁੰਦਾ ਹੈ?", "ਲਾਲ / ਭੂਰਾ", ["ਲਾਲ / ਭੂਰਾ", "ਕਾਲਾ / ਨੀਲਾ", "ਹਰਾ", "ਪੀਲਾ"],
         "In household domestic wiring, the insulation colour of the live wire is conventionally:", "Red / Brown", ["Red / Brown", "Black / Blue", "Green", "Yellow"]),
        ("ਘਰੇਲੂ ਬਿਜਲੀ ਵਿੱਚ ਅਰਥ ਤਾਰ (Earth wire) ਦਾ ਰੰਗ ਕਿਹੜਾ ਹੁੰਦਾ ਹੈ?", "ਹਰਾ", ["ਹਰਾ", "ਲਾਲ", "ਕਾਲਾ", "ਚਿੱਟਾ"],
         "The colour of insulation on the earth wire in domestic wiring is:", "Green", ["Green", "Red", "Black", "White"]),
        ("ਓਜ਼ੋਨ ਪਰਤ (Ozone layer) ਧਰਤੀ ਨੂੰ ਕਿਨ੍ਹਾਂ ਹਾਨੀਕਾਰਕ ਕਿਰਨਾਂ ਤੋਂ ਬਚਾਉਂਦੀ ਹੈ?", "ਪਰਾਬੈਂਗਣੀ ਕਿਰਨਾਂ (UV rays)", ["ਪਰਾਬੈਂਗਣੀ ਕਿਰਨਾਂ (UV rays)", "ਇਨਫਰਾਰੈੱਡ ਕਿਰਨਾਂ", "ਐਕਸ-ਕਿਰਨਾਂ", "ਗਾਮਾ ਕਿਰਨਾਂ"],
         "The ozone layer shields the surface of the Earth from harmful solar:", "Ultraviolet (UV) radiation", ["Ultraviolet (UV) radiation", "Infrared radiation", "X-rays", "Gamma rays"]),
        ("ਓਜ਼ੋਨ ਪਰਤ ਦੇ ਨੁਕਸਾਨ ਲਈ ਮੁੱਖ ਤੌਰ 'ਤੇ ਕਿਹੜਾ ਰਸਾਇਣ ਜ਼ਿੰਮੇਵਾਰ ਹੈ?", "ਕਲੋਰੋਫਲੋਰੋਕਾਰਬਨ (CFCs)", ["ਕਲੋਰੋਫਲੋਰੋਕਾਰਬਨ (CFCs)", "ਕਾਰਬਨ ਮੋਨੋਆਕਸਾਈਡ", "ਸਲਫ਼ਰ ਡਾਈਆਕਸਾਈਡ", "ਮੀਥੇਨ"],
         "Which synthetic chemical is chiefly responsible for the depletion of the stratospheric ozone layer?", "Chlorofluorocarbons (CFCs)", ["Chlorofluorocarbons (CFCs)", "Carbon monoxide", "Sulphur dioxide", "Methane"]),
        ("ਭੋਜਨ ਲੜੀ ਵਿੱਚ ਇੱਕ ਟ੍ਰੋਫਿਕ ਪੱਧਰ ਤੋਂ ਅਗਲੇ ਪੱਧਰ ਤੱਕ ਕਿੰਨੇ ਪ੍ਰਤੀਸ਼ਤ ਊਰਜਾ ਦਾ ਤਬਾਦਲਾ ਹੁੰਦਾ ਹੈ?", "10% (ਲਿੰਡਮੈਨ ਦਾ 10% ਨਿਯਮ)", ["10% (ਲਿੰਡਮੈਨ ਦਾ 10% ਨਿਯਮ)", "1%", "50%", "100%"],
         "According to Lindeman's 10 percent law, how much energy is transferred from one trophic level to next?", "10%", ["10%", "1%", "50%", "100%"]),
        ("ਕਿਸੇ ਭੋਜਨ ਲੜੀ ਵਿੱਚ ਹਾਨੀਕਾਰਕ ਕੀਟਨਾਸ਼ਕਾਂ ਦੀ ਮਾਤਰਾ ਦਾ ਹਰੇਕ ਉੱਚ ਪੱਧਰ 'ਤੇ ਵਧਣਾ ਕੀ ਅਖਵਾਉਂਦਾ ਹੈ?", "ਜੈਵਿਕ ਵਧਾਓ (Biological Biomagnification)", ["ਜੈਵਿਕ ਵਧਾਓ (Biological Biomagnification)", "ਯੂਟ੍ਰੋਫਿਕੇਸ਼ਨ", "ਜੈਵ-ਅਪਘਟਨ", "ਗਲੋਬਲ ਵਾਰਮਿੰਗ"],
         "The progressive accumulation of non-biodegradable toxic chemicals across successive trophic levels is:", "Biological Biomagnification", ["Biological Biomagnification", "Eutrophication", "Biodegradation", "Bioremediation"]),
        ("ਕਿਹੜਾ ਪਦਾਰਥ ਜੈਵ-ਅਪਘਟਨਸ਼ੀਲ (Biodegradable) ਹੈ?", "ਸਬਜ਼ੀਆਂ ਅਤੇ ਫਲਾਂ ਦੇ ਛਿਲਕੇ", ["ਸਬਜ਼ੀਆਂ ਅਤੇ ਫਲਾਂ ਦੇ ਛਿਲਕੇ", "ਪਲਾਸਟਿਕ ਦੀਆਂ ਬੋਤਲਾਂ", "ਡੀ.ਡੀ.ਟੀ.", "ਕੱਚ"],
         "Which of the following wastes is completely biodegradable?", "Vegetable and fruit peels", ["Vegetable and fruit peels", "Plastic bottles", "DDT pesticide", "Glass shards"]),
        ("ਕਿਸੇ ਪਾਰਿਸਥਿਤਿਕ ਪ੍ਰਬੰਧ (Ecosystem) ਵਿੱਚ ਊਰਜਾ ਦਾ ਪ੍ਰਵਾਹ ਹਮੇਸ਼ਾ ਕਿਹੋ ਜਿਹਾ ਹੁੰਦਾ ਹੈ?", "ਇੱਕ-ਦਿਸ਼ਾਵੀ (Unidirectional)", ["ਇੱਕ-ਦਿਸ਼ਾਵੀ (Unidirectional)", "ਦੋ-ਦਿਸ਼ਾਵੀ", "ਚੱਕਰੀ", "ਅਨਿਯਮਿਤ"],
         "In an ecosystem, the flow of energy across trophic levels is always:", "Unidirectional", ["Unidirectional", "Bidirectional", "Cyclic", "Multidirectional"]),
        ("ਭੋਜਨ ਲੜੀ ਦੇ ਪਹਿਲੇ ਪੱਧਰ 'ਤੇ ਹਮੇਸ਼ਾ ਕੌਣ ਹੁੰਦੇ ਹਨ?", "ਉਤਪਾਦਕ (ਹਰੇ ਪੌਦੇ - Producers)", ["ਉਤਪਾਦਕ (ਹਰੇ ਪੌਦੇ - Producers)", "ਮਾਸਾਹਾਰੀ", "ਸ਼ਾਕਾਹਾਰੀ", "ਅਪਘਟਕ"],
         "The first trophic level in all grazing food chains is invariably occupied by:", "Producers (Green autotrophs)", ["Producers (Green autotrophs)", "Herbivores", "Carnivores", "Decomposers"])
    ]
    for q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en in c8_data:
        exp_pa = f"ਅਧਿਕਾਰਤ PSEB ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to official PSEB Class 10 Science syllabus: {ans_en} is the correct answer."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch8_pa, "Current Electricity and Ecological Principles"))


    # 55 Extra MCQs to make exactly 205
    for q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en in [
        ('ਜੈਨੇਟਿਕਸ (ਅਨੁਵੰਸ਼ਕੀ) ਦਾ ਪਿਤਾਮਾ (Father of Genetics) ਕਿਸਨੂੰ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?', 'ਗ੍ਰੇਗਰ ਜੋਹਾਨ ਮੈਂਡਲ (Gregor Johann Mendel)', ['ਗ੍ਰੇਗਰ ਜੋਹਾਨ ਮੈਂਡਲ (Gregor Johann Mendel)', 'ਚਾਰਲਸ ਡਾਰਵਿਨ', 'ਲੂਈ ਪਾਸਚਰ', 'ਜੇਮਜ਼ ਵਾਟਸਨ'], 'Who is universally known as the Father of Genetics?', 'ਗ੍ਰੇਗਰ ਜੋਹਾਨ ਮੈਂਡਲ (Gregor Johann Mendel)', ['ਗ੍ਰੇਗਰ ਜੋਹਾਨ ਮੈਂਡਲ (Gregor Johann Mendel)', 'ਚਾਰਲਸ ਡਾਰਵਿਨ', 'ਲੂਈ ਪਾਸਚਰ', 'ਜੇਮਜ਼ ਵਾਟਸਨ']),
        ('ਮੈਂਡਲ ਨੇ ਆਪਣੇ ਅਨੁਵੰਸ਼ਕੀ ਪ੍ਰਯੋਗਾਂ ਲਈ ਕਿਸ ਪੌਦੇ ਦੀ ਚੋਣ ਕੀਤੀ ਸੀ?', 'ਬਗੀਚੇ ਦਾ ਮਟਰ (Garden Pea - Pisum sativum)', ['ਬਗੀਚੇ ਦਾ ਮਟਰ (Garden Pea - Pisum sativum)', 'ਸਰ੍ਹੋਂ', 'ਗੁਲਾਬ', 'ਸੂਰਜਮੁਖੀ'], 'Which plant species was selected by Gregor Mendel for his hybridization experiments?', 'ਬਗੀਚੇ ਦਾ ਮਟਰ (Garden Pea - Pisum sativum)', ['ਬਗੀਚੇ ਦਾ ਮਟਰ (Garden Pea - Pisum sativum)', 'ਸਰ੍ਹੋਂ', 'ਗੁਲਾਬ', 'ਸੂਰਜਮੁਖੀ']),
        ('ਮੈਂਡਲ ਦੇ ਇਕਹਿਰੇ ਸੰਕਰਣ (Monohybrid Cross) ਦੀ F₂ ਪੀੜ੍ਹੀ ਦਾ ਫੀਨੋਟਾਈਪਿਕ ਅਨੁਪਾਤ ਕੀ ਸੀ?', '3 : 1 (3 ਲੰਬੇ : 1 ਬੌਣਾ)', ['3 : 1 (3 ਲੰਬੇ : 1 ਬੌਣਾ)', '9 : 3 : 3 : 1', '1 : 2 : 1', '1 : 1'], "What was the phenotypic ratio in the F₂ generation of Mendel's monohybrid cross?", '3 : 1 (3 ਲੰਬੇ : 1 ਬੌਣਾ)', ['3 : 1 (3 ਲੰਬੇ : 1 ਬੌਣਾ)', '9 : 3 : 3 : 1', '1 : 2 : 1', '1 : 1']),
        ('ਮੈਂਡਲ ਦੇ ਮੋਨੋਹਾਈਬ੍ਰਿਡ ਕਰਾਸ ਦਾ ਜੀਨੋਟਾਈਪਿਕ (Genotypic) ਅਨੁਪਾਤ ਕੀ ਹੁੰਦਾ ਹੈ?', '1 : 2 : 1 (TT : Tt : tt)', ['1 : 2 : 1 (TT : Tt : tt)', '3 : 1', '9 : 3 : 3 : 1', '2 : 1 : 1'], "What is the genotypic ratio in the F₂ generation of Mendel's monohybrid cross?", '1 : 2 : 1 (TT : Tt : tt)', ['1 : 2 : 1 (TT : Tt : tt)', '3 : 1', '9 : 3 : 3 : 1', '2 : 1 : 1']),
        ('ਮੈਂਡਲ ਦੇ ਦੂਹਰੇ ਸੰਕਰਣ (Dihybrid Cross) ਦੀ F₂ ਪੀੜ੍ਹੀ ਦਾ ਫੀਨੋਟਾਈਪਿਕ ਅਨੁਪਾਤ ਕੀ ਸੀ?', '9 : 3 : 3 : 1', ['9 : 3 : 3 : 1', '3 : 1', '1 : 2 : 1', '9 : 7'], "What is the phenotypic ratio in the F₂ generation of Mendel's dihybrid cross?", '9 : 3 : 3 : 1', ['9 : 3 : 3 : 1', '3 : 1', '1 : 2 : 1', '9 : 7']),
        ('ਮਨੁੱਖੀ ਸੈੱਲ ਵਿੱਚ ਗੁਣਸੂਤਰਾਂ (Chromosomes) ਦੇ ਕਿੰਨੇ ਜੋੜੇ ਹੁੰਦੇ ਹਨ?', '23 ਜੋੜੇ (ਕੁੱਲ 46 ਗੁਣਸੂਤਰ)', ['23 ਜੋੜੇ (ਕੁੱਲ 46 ਗੁਣਸੂਤਰ)', '22 ਜੋੜੇ', '24 ਜੋੜੇ', '46 ਜੋੜੇ'], 'How many pairs of chromosomes are present in a normal human diploid somatic cell?', '23 ਜੋੜੇ (ਕੁੱਲ 46 ਗੁਣਸੂਤਰ)', ['23 ਜੋੜੇ (ਕੁੱਲ 46 ਗੁਣਸੂਤਰ)', '22 ਜੋੜੇ', '24 ਜੋੜੇ', '46 ਜੋੜੇ']),
        ('ਮਨੁੱਖ ਵਿੱਚ ਔਰਤਾਂ ਵਿੱਚ ਕਿਹੜੇ ਲਿੰਗ ਗੁਣਸੂਤਰ (Sex Chromosomes) ਹੁੰਦੇ ਹਨ?', 'XX ਗੁਣਸੂਤਰ', ['XX ਗੁਣਸੂਤਰ', 'XY ਗੁਣਸੂਤਰ', 'YY ਗੁਣਸੂਤਰ', 'XO ਗੁਣਸੂਤਰ'], 'What pair of sex chromosomes is present in human females?', 'XX ਗੁਣਸੂਤਰ', ['XX ਗੁਣਸੂਤਰ', 'XY ਗੁਣਸੂਤਰ', 'YY ਗੁਣਸੂਤਰ', 'XO ਗੁਣਸੂਤਰ']),
        ('ਮਨੁੱਖ ਵਿੱਚ ਮਰਦਾਂ ਵਿੱਚ ਕਿਹੜੇ ਲਿੰਗ ਗੁਣਸੂਤਰ ਹੁੰਦੇ ਹਨ?', 'XY ਗੁਣਸੂਤਰ', ['XY ਗੁਣਸੂਤਰ', 'XX ਗੁਣਸੂਤਰ', 'YY ਗੁਣਸੂਤਰ', 'ZZ ਗੁਣਸੂਤਰ'], 'What pair of sex chromosomes is present in human males?', 'XY ਗੁਣਸੂਤਰ', ['XY ਗੁਣਸੂਤਰ', 'XX ਗੁਣਸੂਤਰ', 'YY ਗੁਣਸੂਤਰ', 'ZZ ਗੁਣਸੂਤਰ']),
        ('ਬੱਚੇ ਦੇ ਲਿੰਗ (ਲੜਕਾ ਜਾਂ ਲੜਕੀ ਹੋਣ) ਦਾ ਨਿਰਧਾਰਨ ਕਿਸਦੇ ਗੁਣਸੂਤਰਾਂ ਦੁਆਰਾ ਹੁੰਦਾ ਹੈ?', 'ਪਿਤਾ (Father - Y ਗੁਣਸੂਤਰ ਰਾਹੀਂ)', ['ਪਿਤਾ (Father - Y ਗੁਣਸੂਤਰ ਰਾਹੀਂ)', 'ਮਾਂ', 'ਵਾਤਾਵਰਨ', 'ਖੁਰਾਕ'], 'The genetic sex of a newborn human child is determined by chromosomes inherited from:', 'ਪਿਤਾ (Father - Y ਗੁਣਸੂਤਰ ਰਾਹੀਂ)', ['ਪਿਤਾ (Father - Y ਗੁਣਸੂਤਰ ਰਾਹੀਂ)', 'ਮਾਂ', 'ਵਾਤਾਵਰਨ', 'ਖੁਰਾਕ']),
        ('ਜੈਨੇਟਿਕ ਜਾਣਕਾਰੀ ਨੂੰ ਮਾਪਿਆਂ ਤੋਂ ਬੱਚਿਆਂ ਵਿੱਚ ਲਿਜਾਣ ਵਾਲਾ ਅਣੂ ਕਿਹੜਾ ਹੈ?', 'DNA (Deoxyribonucleic acid)', ['DNA (Deoxyribonucleic acid)', 'RNA', 'ਪ੍ਰੋਟੀਨ', 'ਕਾਰਬੋਹਾਈਡ੍ਰੇਟ'], 'Which nucleic acid macromolecule carries hereditary genetic information from parents to progeny?', 'DNA (Deoxyribonucleic acid)', ['DNA (Deoxyribonucleic acid)', 'RNA', 'ਪ੍ਰੋਟੀਨ', 'ਕਾਰਬੋਹਾਈਡ੍ਰੇਟ']),
        ('DNA ਦੇ ਉਸ ਖੰਡ ਨੂੰ ਕੀ ਕਹਿੰਦੇ ਹਨ ਜੋ ਕਿਸੇ ਵਿਸ਼ੇਸ਼ ਪ੍ਰੋਟੀਨ ਜਾਂ ਗੁਣ ਨੂੰ ਕੋਡ ਕਰਦਾ ਹੈ?', 'ਜੀਨ (Gene)', ['ਜੀਨ (Gene)', 'ਕ੍ਰੋਮੋਸੋਮ', 'ਨਿਊਕਲੀਓਸਾਈਡ', 'ਕੋਡੌਨ'], 'What is a functional coding segment of DNA that codes for a specific protein called?', 'ਜੀਨ (Gene)', ['ਜੀਨ (Gene)', 'ਕ੍ਰੋਮੋਸੋਮ', 'ਨਿਊਕਲੀਓਸਾਈਡ', 'ਕੋਡੌਨ']),
        ('ਸਮਰੂਪ ਅੰਗਾਂ (Homologous Organs) ਦੀ ਉਦਾਹਰਣ ਕਿਹੜੀ ਹੈ?', 'ਮਨੁੱਖ ਦਾ ਹੱਥ ਅਤੇ ਡੱਡੂ ਦਾ ਅਗਲਾ ਪੈਰ (ਮੂਲ ਬਣਤਰ ਸਮਾਨ, ਕਾਰਜ ਵੱਖਰੇ)', ['ਮਨੁੱਖ ਦਾ ਹੱਥ ਅਤੇ ਡੱਡੂ ਦਾ ਅਗਲਾ ਪੈਰ (ਮੂਲ ਬਣਤਰ ਸਮਾਨ, ਕਾਰਜ ਵੱਖਰੇ)', 'ਤਿਤਲੀ ਦੇ ਖੰਭ ਅਤੇ ਪੰਛੀ ਦੇ ਖੰਭ', 'ਚਮਗਿੱਦੜ ਦੇ ਖੰਭ ਅਤੇ ਮੱਖੀ ਦੇ ਖੰਭ', 'ਕੋਈ ਨਹੀਂ'], 'Which of the following represents an example of Homologous organs?', 'ਮਨੁੱਖ ਦਾ ਹੱਥ ਅਤੇ ਡੱਡੂ ਦਾ ਅਗਲਾ ਪੈਰ (ਮੂਲ ਬਣਤਰ ਸਮਾਨ, ਕਾਰਜ ਵੱਖਰੇ)', ['ਮਨੁੱਖ ਦਾ ਹੱਥ ਅਤੇ ਡੱਡੂ ਦਾ ਅਗਲਾ ਪੈਰ (ਮੂਲ ਬਣਤਰ ਸਮਾਨ, ਕਾਰਜ ਵੱਖਰੇ)', 'ਤਿਤਲੀ ਦੇ ਖੰਭ ਅਤੇ ਪੰਛੀ ਦੇ ਖੰਭ', 'ਚਮਗਿੱਦੜ ਦੇ ਖੰਭ ਅਤੇ ਮੱਖੀ ਦੇ ਖੰਭ', 'ਕੋਈ ਨਹੀਂ']),
        ('ਸਮਰੂਪ ਕਾਰਜੀ ਅੰਗਾਂ (Analogous Organs) ਦਾ ਮੁੱਖ ਲੱਛਣ ਕੀ ਹੈ?', 'ਕਾਰਜ ਸਮਾਨ ਹੁੰਦਾ ਹੈ ਪਰ ਮੂਲ ਬਣਤਰ ਵੱਖਰੀ ਹੁੰਦੀ ਹੈ', ['ਕਾਰਜ ਸਮਾਨ ਹੁੰਦਾ ਹੈ ਪਰ ਮੂਲ ਬਣਤਰ ਵੱਖਰੀ ਹੁੰਦੀ ਹੈ', 'ਬਣਤਰ ਸਮਾਨ ਹੁੰਦੀ ਹੈ', 'ਕੋਈ ਕੰਮ ਨਹੀਂ ਕਰਦੇ', 'ਕੇਵਲ ਹੱਡੀਆਂ ਹੁੰਦੀਆਂ ਹਨ'], 'What defines Analogous organs across different biological organisms?', 'ਕਾਰਜ ਸਮਾਨ ਹੁੰਦਾ ਹੈ ਪਰ ਮੂਲ ਬਣਤਰ ਵੱਖਰੀ ਹੁੰਦੀ ਹੈ', ['ਕਾਰਜ ਸਮਾਨ ਹੁੰਦਾ ਹੈ ਪਰ ਮੂਲ ਬਣਤਰ ਵੱਖਰੀ ਹੁੰਦੀ ਹੈ', 'ਬਣਤਰ ਸਮਾਨ ਹੁੰਦੀ ਹੈ', 'ਕੋਈ ਕੰਮ ਨਹੀਂ ਕਰਦੇ', 'ਕੇਵਲ ਹੱਡੀਆਂ ਹੁੰਦੀਆਂ ਹਨ']),
        ('ਪੁਰਾਤਨ ਜੀਵਾਂ ਦੇ ਪੱਥਰਾਂ ਵਿੱਚ ਸੁਰੱਖਿਅਤ ਬਚੇ ਅਵਸ਼ੇਸ਼ਾਂ ਨੂੰ ਕੀ ਕਹਿੰਦੇ ਹਨ?', 'ਫਾਸਿਲ / ਪਥਰਾਟ (Fossils)', ['ਫਾਸਿਲ / ਪਥਰਾਟ (Fossils)', 'ਮਿੱਟੀ', 'ਧਾਤਾਂ', 'ਕੋਲਾ'], 'What are preserved impressions or mineralized remains of ancient prehistoric organisms called?', 'ਫਾਸਿਲ / ਪਥਰਾਟ (Fossils)', ['ਫਾਸਿਲ / ਪਥਰਾਟ (Fossils)', 'ਮਿੱਟੀ', 'ਧਾਤਾਂ', 'ਕੋਲਾ']),
        ("ਜੀਵਾਂ ਦੇ ਵਿਕਾਸ ਦਾ 'ਕੁਦਰਤੀ ਚੋਣ ਦਾ ਸਿਧਾਂਤ' (Theory of Natural Selection) ਕਿਸਨੇ ਦਿੱਤਾ ਸੀ?", 'ਚਾਰਲਸ ਡਾਰਵਿਨ (Charles Darwin)', ['ਚਾਰਲਸ ਡਾਰਵਿਨ (Charles Darwin)', 'ਲੈਮਾਰਕ', 'ਮੈਂਡਲ', 'ਪਾਸਚਰ'], 'Who authored the foundational scientific Theory of Evolution by Natural Selection?', 'ਚਾਰਲਸ ਡਾਰਵਿਨ (Charles Darwin)', ['ਚਾਰਲਸ ਡਾਰਵਿਨ (Charles Darwin)', 'ਲੈਮਾਰਕ', 'ਮੈਂਡਲ', 'ਪਾਸਚਰ']),
        ('ਕਾਰਬਨ ਦੀ ਪਰਮਾਣੂ ਸੰਖਿਆ (Atomic Number) ਕਿੰਨੀ ਹੈ?', '6', ['6', '12', '4', '14'], 'What is the atomic number of carbon?', '6', ['6', '12', '4', '14']),
        ('ਕਾਰਬਨ ਦੀ ਸੰਯੋਜਕਤਾ (Valency) ਕਿੰਨੀ ਹੁੰਦੀ ਹੈ?', '4 (ਟੈਟਰਾਵੈਲੈਂਟ - Tetravalent)', ['4 (ਟੈਟਰਾਵੈਲੈਂਟ - Tetravalent)', '2', '3', '6'], 'What is the combining valency of a carbon atom?', '4 (ਟੈਟਰਾਵੈਲੈਂਟ - Tetravalent)', ['4 (ਟੈਟਰਾਵੈਲੈਂਟ - Tetravalent)', '2', '3', '6']),
        ('ਕਿਹੜਾ ਗੁਣ ਕਾਰਬਨ ਨੂੰ ਆਪਣੇ ਹੀ ਪਰਮਾਣੂਆਂ ਨਾਲ ਜੁੜ ਕੇ ਲੰਬੀਆਂ ਲੜੀਆਂ ਬਣਾਉਣ ਦੀ ਸਮਰੱਥਾ ਦਿੰਦਾ ਹੈ?', 'ਲੜੀਕਰਨ / ਕੈਟੇਨੇਸ਼ਨ (Catenation)', ['ਲੜੀਕਰਨ / ਕੈਟੇਨੇਸ਼ਨ (Catenation)', 'ਸੰਯੋਜਕਤਾ', 'ਐਲੋਟ੍ਰੋਪੀ', 'ਆਈਸੋਮੈਰਿਜ਼ਮ'], 'Which unique property enables carbon atoms to link together forming vast chain structures?', 'ਲੜੀਕਰਨ / ਕੈਟੇਨੇਸ਼ਨ (Catenation)', ['ਲੜੀਕਰਨ / ਕੈਟੇਨੇਸ਼ਨ (Catenation)', 'ਸੰਯੋਜਕਤਾ', 'ਐਲੋਟ੍ਰੋਪੀ', 'ਆਈਸੋਮੈਰਿਜ਼ਮ']),
        ('ਕੁਦਰਤ ਵਿੱਚ ਸਭ ਤੋਂ ਸਖ਼ਤ ਜਾਣਿਆ ਜਾਂਦਾ ਕੁਦਰਤੀ ਪਦਾਰਥ ਕਿਹੜਾ ਹੈ ਜੋ ਕਾਰਬਨ ਦਾ ਸਮਰੂਪ ਹੈ?', 'ਹੀਰਾ (Diamond)', ['ਹੀਰਾ (Diamond)', 'ਗ੍ਰੇਫਾਈਟ', 'ਫੁਲਰੀਨ', 'ਕੋਲਾ'], 'Which allotrope of carbon is recognized as the hardest naturally occurring substance?', 'ਹੀਰਾ (Diamond)', ['ਹੀਰਾ (Diamond)', 'ਗ੍ਰੇਫਾਈਟ', 'ਫੁਲਰੀਨ', 'ਕੋਲਾ']),
        ('ਕਾਰਬਨ ਦਾ ਕਿਹੜਾ ਸਮਰੂਪ ਬਿਜਲੀ ਦਾ ਚੰਗਾ ਚਾਲਕ (Good conductor of electricity) ਹੁੰਦਾ ਹੈ?', 'ਗ੍ਰੇਫਾਈਟ (Graphite)', ['ਗ੍ਰੇਫਾਈਟ (Graphite)', 'ਹੀਰਾ', 'ਕੋਲਾ', 'ਕਾਲਖ'], 'Which allotrope of carbon conducts electricity efficiently due to delocalized electrons?', 'ਗ੍ਰੇਫਾਈਟ (Graphite)', ['ਗ੍ਰੇਫਾਈਟ (Graphite)', 'ਹੀਰਾ', 'ਕੋਲਾ', 'ਕਾਲਖ']),
        ('ਫੁਲਰੀਨ (Fullerene C-60) ਦਾ ਆਕਾਰ ਕਿਸ ਵਰਗਾ ਹੁੰਦਾ ਹੈ?', 'ਫੁੱਟਬਾਲ ਵਰਗਾ (Soccer ball)', ['ਫੁੱਟਬਾਲ ਵਰਗਾ (Soccer ball)', 'ਘਣ ਵਰਗਾ', 'ਰਿੰਗ ਵਰਗਾ', 'ਸਿੱਧੀ ਲਾਈਨ'], 'What is the structural shape of a Buckminsterfullerene (C-60) molecule?', 'ਫੁੱਟਬਾਲ ਵਰਗਾ (Soccer ball)', ['ਫੁੱਟਬਾਲ ਵਰਗਾ (Soccer ball)', 'ਘਣ ਵਰਗਾ', 'ਰਿੰਗ ਵਰਗਾ', 'ਸਿੱਧੀ ਲਾਈਨ']),
        ('ਮੀਥੇਨ (Methane) ਦਾ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?', 'CH₄', ['CH₄', 'C₂H₆', 'C₂H₄', 'C₂H₂'], 'What is the molecular chemical formula of methane gas?', 'CH₄', ['CH₄', 'C₂H₆', 'C₂H₄', 'C₂H₂']),
        ('ਸੰਤ੍ਰਿਪਤ ਹਾਈਡ੍ਰੋਕਾਰਬਨਾਂ (Alkanes) ਦਾ ਆਮ ਸੂਤਰ ਕੀ ਹੁੰਦਾ ਹੈ?', 'CₙH₂ₙ₊₂', ['CₙH₂ₙ₊₂', 'CₙH₂ₙ', 'CₙH₂ₙ₋₂', 'CₙHₙ'], 'What is the general molecular formula for saturated hydrocarbons (Alkanes)?', 'CₙH₂ₙ₊₂', ['CₙH₂ₙ₊₂', 'CₙH₂ₙ', 'CₙH₂ₙ₋₂', 'CₙHₙ']),
        ('ਅਸੰਤ੍ਰਿਪਤ ਹਾਈਡ੍ਰੋਕਾਰਬਨਾਂ (Alkenes - ਦੋਹਰਾ ਬੰਧਨ) ਦਾ ਆਮ ਸੂਤਰ ਕੀ ਹੈ?', 'CₙH₂ₙ', ['CₙH₂ₙ', 'CₙH₂ₙ₊₂', 'CₙH₂ₙ₋₂', 'CₙH₂ₙ₊₁'], 'What is the general molecular formula for Alkenes containing a carbon double bond?', 'CₙH₂ₙ', ['CₙH₂ₙ', 'CₙH₂ₙ₊₂', 'CₙH₂ₙ₋₂', 'CₙH₂ₙ₊₁']),
        ('ਅਲਕਾਈਨਾਂ (Alkynes - ਤੀਹਰਾ ਬੰਧਨ) ਦਾ ਆਮ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?', 'CₙH₂ₙ₋₂', ['CₙH₂ₙ₋₂', 'CₙH₂ₙ', 'CₙH₂ₙ₊₂', 'CₙHₙ'], 'What is the general molecular formula for Alkynes containing a carbon triple bond?', 'CₙH₂ₙ₋₂', ['CₙH₂ₙ₋₂', 'CₙH₂ₙ', 'CₙH₂ₙ₊₂', 'CₙHₙ']),
        ('ਅਲਕੋਹਲ (Alcohol) ਦਾ ਕਾਰਜਸ਼ੀਲ ਸਮੂਹ (Functional Group) ਕਿਹੜਾ ਹੈ?', '-OH', ['-OH', '-CHO', '-COOH', '>C=O'], 'Which functional group designates alcohols in organic chemistry?', '-OH', ['-OH', '-CHO', '-COOH', '>C=O']),
        ('ਕਾਰਬੋਕਸੀਲਿਕ ਐਸਿਡ (Carboxylic acid) ਦਾ ਫੰਕਸ਼ਨਲ ਗਰੁੱਪ ਕਿਹੜਾ ਹੈ?', '-COOH', ['-COOH', '-OH', '-CHO', '-CO-'], 'Which functional group characterizes carboxylic acids?', '-COOH', ['-COOH', '-OH', '-CHO', '-CO-']),
        ('ਸਿਰਕੇ (Vinegar) ਵਿੱਚ ਕਿੰਨੇ ਪ੍ਰਤੀਸ਼ਤ ਐਸੀਟਿਕ ਐਸਿਡ ਦਾ ਘੋਲ ਹੁੰਦਾ ਹੈ?', '5% ਤੋਂ 8% ਐਸੀਟਿਕ ਐਸਿਡ ਪਾਣੀ ਵਿੱਚ', ['5% ਤੋਂ 8% ਐਸੀਟਿਕ ਐਸਿਡ ਪਾਣੀ ਵਿੱਚ', '50%', '100%', '20%'], 'Vinegar is commercially an aqueous solution containing what percentage of acetic acid?', '5% ਤੋਂ 8% ਐਸੀਟਿਕ ਐਸਿਡ ਪਾਣੀ ਵਿੱਚ', ['5% ਤੋਂ 8% ਐਸੀਟਿਕ ਐਸਿਡ ਪਾਣੀ ਵਿੱਚ', '50%', '100%', '20%']),
        ('ਸਾਬਣ ਦੇ ਅਣੂਆਂ ਦੁਆਰਾ ਮੈਲ ਨੂੰ ਘੇਰ ਕੇ ਬਣਾਈ ਗਈ ਬਣਤਰ ਨੂੰ ਕੀ ਕਹਿੰਦੇ ਹਨ?', 'ਮਿਸੈੱਲ (Micelle)', ['ਮਿਸੈੱਲ (Micelle)', 'ਮਿਸ਼ਰਣ', 'ਇਮਲਸ਼ਨ', 'ਸਸਪੈਂਸ਼ਨ'], 'What spherical colloidal cluster formed by soap molecules trapping grease is called?', 'ਮਿਸੈੱਲ (Micelle)', ['ਮਿਸੈੱਲ (Micelle)', 'ਮਿਸ਼ਰਣ', 'ਇਮਲਸ਼ਨ', 'ਸਸਪੈਂਸ਼ਨ']),
        ('ਸਾਬਣ ਦਾ ਹਾਈਡ੍ਰੋਫੋਬਿਕ (ਜਲ-ਵਿਰੋਧੀ) ਸਿਰਾ ਕਿਸ ਨਾਲ ਜੁੜਦਾ ਹੈ?', 'ਤੇਲ ਅਤੇ ਮੈਲ ਦੀ ਬੂੰਦ ਨਾਲ', ['ਤੇਲ ਅਤੇ ਮੈਲ ਦੀ ਬੂੰਦ ਨਾਲ', 'ਪਾਣੀ ਨਾਲ', 'ਹਵਾ ਨਾਲ', 'ਫੋਮ ਨਾਲ'], 'The hydrophobic non-polar hydrocarbon tail of a soap molecule attaches to:', 'ਤੇਲ ਅਤੇ ਮੈਲ ਦੀ ਬੂੰਦ ਨਾਲ', ['ਤੇਲ ਅਤੇ ਮੈਲ ਦੀ ਬੂੰਦ ਨਾਲ', 'ਪਾਣੀ ਨਾਲ', 'ਹਵਾ ਨਾਲ', 'ਫੋਮ ਨਾਲ']),
        ('ਬਿਜਲਈ ਚਾਰਜ (Electric Charge) ਦਾ SI ਯੂਨਿਟ ਕੀ ਹੈ?', 'ਕੂਲੰਬ (Coulomb - C)', ['ਕੂਲੰਬ (Coulomb - C)', 'ਐਂਪੀਅਰ', 'ਵੋਲਟ', 'ਜੂਲ'], 'What is the SI unit of electric charge?', 'ਕੂਲੰਬ (Coulomb - C)', ['ਕੂਲੰਬ (Coulomb - C)', 'ਐਂਪੀਅਰ', 'ਵੋਲਟ', 'ਜੂਲ']),
        ("ਇੱਕ ਇਲੈਕਟ੍ਰਾਨ 'ਤੇ ਕਿੰਨਾ ਰਿਣ-ਚਾਰਜ ਹੁੰਦਾ ਹੈ?", '1.6 × 10⁻¹⁹ C', ['1.6 × 10⁻¹⁹ C', '1.6 × 10⁻¹⁸ C', '9.1 × 10⁻³¹ C', '1 C'], 'What is the magnitude of electrical charge carried by a single electron?', '1.6 × 10⁻¹⁹ C', ['1.6 × 10⁻¹⁹ C', '1.6 × 10⁻¹⁸ C', '9.1 × 10⁻³¹ C', '1 C']),
        ('ਇਲੈਕਟ੍ਰਿਕ ਸਰਕਟ ਵਿੱਚ ਬਿਜਲਈ ਧਾਰਾ ਮਾਪਣ ਵਾਲੇ ਯੰਤਰ (Ammeter) ਨੂੰ ਕਿਵੇਂ ਜੋੜਿਆ ਜਾਂਦਾ ਹੈ?', 'ਲੜੀਬੱਧ (In Series)', ['ਲੜੀਬੱਧ (In Series)', 'ਸਮਾਂਤਰ (In Parallel)', 'ਕਿਸੇ ਵੀ ਤਰ੍ਹਾਂ', 'ਬਿਨਾਂ ਤਾਰਾਂ ਦੇ'], 'How is an ammeter connected in an electrical circuit to measure current?', 'ਲੜੀਬੱਧ (In Series)', ['ਲੜੀਬੱਧ (In Series)', 'ਸਮਾਂਤਰ (In Parallel)', 'ਕਿਸੇ ਵੀ ਤਰ੍ਹਾਂ', 'ਬਿਨਾਂ ਤਾਰਾਂ ਦੇ']),
        ('ਦੋ ਬਿੰਦੂਆਂ ਵਿਚਕਾਰ ਪੋਟੈਂਸ਼ੀਅਲ ਅੰਤਰ ਮਾਪਣ ਵਾਲੇ ਵੋਲਟਮੀਟਰ ਨੂੰ ਕਿਵੇਂ ਜੋੜਿਆ ਜਾਂਦਾ ਹੈ?', 'ਸਮਾਂਤਰ (In Parallel)', ['ਸਮਾਂਤਰ (In Parallel)', 'ਲੜੀਬੱਧ (In Series)', 'ਕਿਸੇ ਵੀ ਤਰ੍ਹਾਂ', 'ਸਰਕਟ ਤੋਂ ਬਾਹਰ'], 'How is a voltmeter connected across a circuit component to measure potential difference?', 'ਸਮਾਂਤਰ (In Parallel)', ['ਸਮਾਂਤਰ (In Parallel)', 'ਲੜੀਬੱਧ (In Series)', 'ਕਿਸੇ ਵੀ ਤਰ੍ਹਾਂ', 'ਸਰਕਟ ਤੋਂ ਬਾਹਰ']),
        ("ਚਾਲਕ ਤਾਰ ਦੀ ਲੰਬਾਈ ਵਧਾਉਣ ਨਾਲ ਉਸਦੇ ਪ੍ਰਤੀਰੋਧ (Resistance) 'ਤੇ ਕੀ ਅਸਰ ਪੈਂਦਾ ਹੈ?", 'ਪ੍ਰਤੀਰੋਧ ਵਧਦਾ ਹੈ (R ∝ l)', ['ਪ੍ਰਤੀਰੋਧ ਵਧਦਾ ਹੈ (R ∝ l)', 'ਪ੍ਰਤੀਰੋਧ ਘਟਦਾ ਹੈ', 'ਕੋਈ ਅਸਰ ਨਹੀਂ ਹੁੰਦਾ', 'ਅੱਧਾ ਰਹਿ ਜਾਂਦਾ ਹੈ'], 'How does increasing the length of a uniform conducting wire affect its electrical resistance?', 'ਪ੍ਰਤੀਰੋਧ ਵਧਦਾ ਹੈ (R ∝ l)', ['ਪ੍ਰਤੀਰੋਧ ਵਧਦਾ ਹੈ (R ∝ l)', 'ਪ੍ਰਤੀਰੋਧ ਘਟਦਾ ਹੈ', 'ਕੋਈ ਅਸਰ ਨਹੀਂ ਹੁੰਦਾ', 'ਅੱਧਾ ਰਹਿ ਜਾਂਦਾ ਹੈ']),
        ("ਚਾਲਕ ਤਾਰ ਦਾ ਕਾਟ-ਖੇਤਰਫਲ (ਚੌੜਾਈ/ਮੋਟਾਈ) ਵਧਾਉਣ ਨਾਲ ਪ੍ਰਤੀਰੋਧ 'ਤੇ ਕੀ ਅਸਰ ਪੈਂਦਾ ਹੈ?", 'ਪ੍ਰਤੀਰੋਧ ਘਟਦਾ ਹੈ (R ∝ 1/A)', ['ਪ੍ਰਤੀਰੋਧ ਘਟਦਾ ਹੈ (R ∝ 1/A)', 'ਪ੍ਰਤੀਰੋਧ ਵਧਦਾ ਹੈ', 'ਕੋਈ ਅਸਰ ਨਹੀਂ ਹੁੰਦਾ', 'ਦੁੱਗਣਾ ਹੁੰਦਾ ਹੈ'], 'How does increasing cross-sectional area (thickness) of a conductor influence resistance?', 'ਪ੍ਰਤੀਰੋਧ ਘਟਦਾ ਹੈ (R ∝ 1/A)', ['ਪ੍ਰਤੀਰੋਧ ਘਟਦਾ ਹੈ (R ∝ 1/A)', 'ਪ੍ਰਤੀਰੋਧ ਵਧਦਾ ਹੈ', 'ਕੋਈ ਅਸਰ ਨਹੀਂ ਹੁੰਦਾ', 'ਦੁੱਗਣਾ ਹੁੰਦਾ ਹੈ']),
        ('ਕਿਸੇ ਬਿਜਲਈ ਹੀਟਰ ਦਾ ਐਲੀਮੈਂਟ ਸ਼ੁੱਧ ਧਾਤ ਦੀ ਬਜਾਏ ਮਿਸ਼ਰਤ ਧਾਤ (Nichrome) ਦਾ ਕਿਉਂ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ?', "ਉੱਚ ਪ੍ਰਤੀਰੋਧਕਤਾ ਅਤੇ ਉੱਚ ਤਾਪਮਾਨ 'ਤੇ ਨਾ ਪਿਘਲਣਾ/ਆਕਸੀਕਰਨ ਨਾ ਹੋਣਾ", ["ਉੱਚ ਪ੍ਰਤੀਰੋਧਕਤਾ ਅਤੇ ਉੱਚ ਤਾਪਮਾਨ 'ਤੇ ਨਾ ਪਿਘਲਣਾ/ਆਕਸੀਕਰਨ ਨਾ ਹੋਣਾ", 'ਸਸਤਾ ਹੋਣਾ', 'ਹਲਕਾ ਹੋਣਾ', 'ਚਮਕਦਾਰ ਹੋਣਾ'], 'Why are heating coils of electrical appliances made of alloys like Nichrome rather than pure metals?', "ਉੱਚ ਪ੍ਰਤੀਰੋਧਕਤਾ ਅਤੇ ਉੱਚ ਤਾਪਮਾਨ 'ਤੇ ਨਾ ਪਿਘਲਣਾ/ਆਕਸੀਕਰਨ ਨਾ ਹੋਣਾ", ["ਉੱਚ ਪ੍ਰਤੀਰੋਧਕਤਾ ਅਤੇ ਉੱਚ ਤਾਪਮਾਨ 'ਤੇ ਨਾ ਪਿਘਲਣਾ/ਆਕਸੀਕਰਨ ਨਾ ਹੋਣਾ", 'ਸਸਤਾ ਹੋਣਾ', 'ਹਲਕਾ ਹੋਣਾ', 'ਚਮਕਦਾਰ ਹੋਣਾ']),
        ('ਘਰੇਲੂ ਬਿਜਲੀ ਸਰਕਟ ਵਿੱਚ ਉਪਕਰਨਾਂ ਨੂੰ ਆਪਸ ਵਿੱਚ ਕਿਸ ਜੋੜ ਵਿੱਚ ਜੋੜਿਆ ਜਾਂਦਾ ਹੈ?', 'ਸਮਾਂਤਰ ਜੋੜ (In Parallel)', ['ਸਮਾਂਤਰ ਜੋੜ (In Parallel)', 'ਲੜੀਬੱਧ ਜੋੜ (In Series)', 'ਮਿਕਸਡ ਜੋੜ', 'ਖੁੱਲ੍ਹਾ ਜੋੜ'], 'In domestic house wiring circuits, all electrical appliances are connected in:', 'ਸਮਾਂਤਰ ਜੋੜ (In Parallel)', ['ਸਮਾਂਤਰ ਜੋੜ (In Parallel)', 'ਲੜੀਬੱਧ ਜੋੜ (In Series)', 'ਮਿਕਸਡ ਜੋੜ', 'ਖੁੱਲ੍ਹਾ ਜੋੜ']),
        ('ਜੇਕਰ ਲਾਈਵ ਤਾਰ ਅਤੇ ਨਿਊਟਰਲ ਤਾਰ ਆਪਸ ਵਿੱਚ ਸਿੱਧੀਆਂ ਛੂਹ ਜਾਣ ਤਾਂ ਕੀ ਹੁੰਦਾ ਹੈ?', 'ਸ਼ਾਰਟ ਸਰਕਟ (Short Circuit - ਬਹੁਤ ਜ਼ਿਆਦਾ ਕਰੰਟ ਵਹਿਣਾ)', ['ਸ਼ਾਰਟ ਸਰਕਟ (Short Circuit - ਬਹੁਤ ਜ਼ਿਆਦਾ ਕਰੰਟ ਵਹਿਣਾ)', 'ਓਵਰਲੋਡਿੰਗ', 'ਅਰਥਿੰਗ', 'ਵੋਲਟੇਜ ਜ਼ੀਰੋ ਹੋਣਾ'], 'What hazard occurs when live and neutral wires come in direct physical contact?', 'ਸ਼ਾਰਟ ਸਰਕਟ (Short Circuit - ਬਹੁਤ ਜ਼ਿਆਦਾ ਕਰੰਟ ਵਹਿਣਾ)', ['ਸ਼ਾਰਟ ਸਰਕਟ (Short Circuit - ਬਹੁਤ ਜ਼ਿਆਦਾ ਕਰੰਟ ਵਹਿਣਾ)', 'ਓਵਰਲੋਡਿੰਗ', 'ਅਰਥਿੰਗ', 'ਵੋਲਟੇਜ ਜ਼ੀਰੋ ਹੋਣਾ']),
        ('ਬਿਜਲਈ ਉਪਕਰਨਾਂ ਦੀ ਧਾਤੂ ਬਾਡੀ ਨੂੰ ਅਰਥ (Grounding) ਕਿਉਂ ਕੀਤਾ ਜਾਂਦਾ ਹੈ?', 'ਬਿਜਲੀ ਦਾ ਝਟਕਾ (Electric Shock) ਲੱਗਣ ਤੋਂ ਬਚਾਉਣ ਲਈ', ['ਬਿਜਲੀ ਦਾ ਝਟਕਾ (Electric Shock) ਲੱਗਣ ਤੋਂ ਬਚਾਉਣ ਲਈ', 'ਬਿਜਲੀ ਬਚਾਉਣ ਲਈ', 'ਸੁੰਦਰਤਾ ਲਈ', 'ਗਰਮ ਕਰਨ ਲਈ'], 'What is the safety purpose of grounding the metallic body of heavy electrical appliances?', 'ਬਿਜਲੀ ਦਾ ਝਟਕਾ (Electric Shock) ਲੱਗਣ ਤੋਂ ਬਚਾਉਣ ਲਈ', ['ਬਿਜਲੀ ਦਾ ਝਟਕਾ (Electric Shock) ਲੱਗਣ ਤੋਂ ਬਚਾਉਣ ਲਈ', 'ਬਿਜਲੀ ਬਚਾਉਣ ਲਈ', 'ਸੁੰਦਰਤਾ ਲਈ', 'ਗਰਮ ਕਰਨ ਲਈ']),
        ("ਤਾਰਾਂ ਦੇ ਕੁੰਡਲ (Solenoid) ਵਿੱਚ ਕਰੰਟ ਲੰਘਾਉਣ 'ਤੇ ਇਹ ਕਿਸ ਵਰਗਾ ਵਿਹਾਰ ਕਰਦਾ ਹੈ?", 'ਛੜ ਚੁੰਬਕ (Bar Magnet)', ['ਛੜ ਚੁੰਬਕ (Bar Magnet)', 'ਕਾਪਰ ਰਾਡ', 'ਇਨਸੂਲੇਟਰ', 'ਬੈਟਰੀ'], 'A current-carrying cylindrical helical coil of insulated wire (solenoid) behaves like a:', 'ਛੜ ਚੁੰਬਕ (Bar Magnet)', ['ਛੜ ਚੁੰਬਕ (Bar Magnet)', 'ਕਾਪਰ ਰਾਡ', 'ਇਨਸੂਲੇਟਰ', 'ਬੈਟਰੀ']),
        ('ਚੁੰਬਕੀ ਖੇਤਰ ਰੇਖਾਵਾਂ (Magnetic Field Lines) ਚੁੰਬਕ ਦੇ ਬਾਹਰ ਕਿਸ ਦਿਸ਼ਾ ਵਿੱਚ ਜਾਂਦੀਆਂ ਹਨ?', 'ਉੱਤਰੀ ਧਰੁਵ ਤੋਂ ਦੱਖਣੀ ਧਰੁਵ ਵੱਲ (North Pole to South Pole)', ['ਉੱਤਰੀ ਧਰੁਵ ਤੋਂ ਦੱਖਣੀ ਧਰੁਵ ਵੱਲ (North Pole to South Pole)', 'ਦੱਖਣ ਤੋਂ ਉੱਤਰ ਵੱਲ', 'ਪੂਰਬ ਤੋਂ ਪੱਛਮ ਵੱਲ', 'ਕੇਂਦਰ ਵੱਲ'], 'Outside a permanent magnet, the magnetic field lines emerge and terminate in which direction?', 'ਉੱਤਰੀ ਧਰੁਵ ਤੋਂ ਦੱਖਣੀ ਧਰੁਵ ਵੱਲ (North Pole to South Pole)', ['ਉੱਤਰੀ ਧਰੁਵ ਤੋਂ ਦੱਖਣੀ ਧਰੁਵ ਵੱਲ (North Pole to South Pole)', 'ਦੱਖਣ ਤੋਂ ਉੱਤਰ ਵੱਲ', 'ਪੂਰਬ ਤੋਂ ਪੱਛਮ ਵੱਲ', 'ਕੇਂਦਰ ਵੱਲ']),
        ('ਚੁੰਬਕੀ ਖੇਤਰ ਰੇਖਾਵਾਂ ਕਦੇ ਵੀ ਇੱਕ ਦੂਜੇ ਨੂੰ ਕਿਉਂ ਨਹੀਂ ਕੱਟਦੀਆਂ?', "ਕਿਉਂਕਿ ਕੱਟਣ ਵਾਲੇ ਬਿੰਦੂ 'ਤੇ ਕੰਪਾਸ ਦੋ ਦਿਸ਼ਾਵਾਂ ਨਹੀਂ ਦਿਖਾ ਸਕਦੀ", ["ਕਿਉਂਕਿ ਕੱਟਣ ਵਾਲੇ ਬਿੰਦੂ 'ਤੇ ਕੰਪਾਸ ਦੋ ਦਿਸ਼ਾਵਾਂ ਨਹੀਂ ਦਿਖਾ ਸਕਦੀ", 'ਕਿਉਂਕਿ ਉਹ ਸਿੱਧੀਆਂ ਹੁੰਦੀਆਂ ਹਨ', 'ਉਹ ਅਦਿੱਖ ਹੁੰਦੀਆਂ ਹਨ', 'ਕੋਈ ਕਾਰਨ ਨਹੀਂ'], 'Why do two magnetic field lines never intersect each other at any point?', "ਕਿਉਂਕਿ ਕੱਟਣ ਵਾਲੇ ਬਿੰਦੂ 'ਤੇ ਕੰਪਾਸ ਦੋ ਦਿਸ਼ਾਵਾਂ ਨਹੀਂ ਦਿਖਾ ਸਕਦੀ", ["ਕਿਉਂਕਿ ਕੱਟਣ ਵਾਲੇ ਬਿੰਦੂ 'ਤੇ ਕੰਪਾਸ ਦੋ ਦਿਸ਼ਾਵਾਂ ਨਹੀਂ ਦਿਖਾ ਸਕਦੀ", 'ਕਿਉਂਕਿ ਉਹ ਸਿੱਧੀਆਂ ਹੁੰਦੀਆਂ ਹਨ', 'ਉਹ ਅਦਿੱਖ ਹੁੰਦੀਆਂ ਹਨ', 'ਕੋਈ ਕਾਰਨ ਨਹੀਂ']),
        ('ਇਲੈਕਟ੍ਰੋਮੈਗਨੈਟਿਕ ਇੰਡਕਸ਼ਨ ਦੀ ਖੋਜ ਕਿਸ ਵਿਗਿਆਨੀ ਨੇ ਕੀਤੀ ਸੀ?', 'ਮਾਈਕਲ ਫੈਰਾਡੇ (Michael Faraday)', ['ਮਾਈਕਲ ਫੈਰਾਡੇ (Michael Faraday)', 'ਓਇਰਸਟੈਡ', 'ਓਹਮ', 'ਨਿਊਟਨ'], 'Which pioneering physicist discovered the phenomenon of Electromagnetic Induction in 1831?', 'ਮਾਈਕਲ ਫੈਰਾਡੇ (Michael Faraday)', ['ਮਾਈਕਲ ਫੈਰਾਡੇ (Michael Faraday)', 'ਓਇਰਸਟੈਡ', 'ਓਹਮ', 'ਨਿਊਟਨ']),
        ('ਸਾਧਾਰਨ ਲੂਣ (Sodium Chloride) ਦਾ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?', 'NaCl', ['NaCl', 'NaOH', 'Na₂CO₃', 'NaHCO₃'], 'What is the chemical formula of common table salt?', 'NaCl', ['NaCl', 'NaOH', 'Na₂CO₃', 'NaHCO₃']),
        ('ਕਿਸੇ ਤੇਜ਼ਾਬ ਅਤੇ ਖ਼ਾਰ ਦੀ ਪ੍ਰਤੀਕਿਰਿਆ ਨਾਲ ਲੂਣ ਅਤੇ ਪਾਣੀ ਬਣਨ ਦੀ ਕਿਰਿਆ ਕੀ ਅਖਵਾਉਂਦੀ ਹੈ?', 'ਉਦਾਸੀਨੀਕਰਨ ਪ੍ਰਤੀਕਿਰਿਆ (Neutralization Reaction)', ['ਉਦਾਸੀਨੀਕਰਨ ਪ੍ਰਤੀਕਿਰਿਆ (Neutralization Reaction)', 'ਸੰਯੋਜਨ', 'ਵਿਘਟਨ', 'ਵਿਸਥਾਪਨ'], 'The reaction between an acid and a base producing salt and water is known as:', 'ਉਦਾਸੀਨੀਕਰਨ ਪ੍ਰਤੀਕਿਰਿਆ (Neutralization Reaction)', ['ਉਦਾਸੀਨੀਕਰਨ ਪ੍ਰਤੀਕਿਰਿਆ (Neutralization Reaction)', 'ਸੰਯੋਜਨ', 'ਵਿਘਟਨ', 'ਵਿਸਥਾਪਨ']),
        ('ਬੇਕਿੰਗ ਸੋਡਾ (ਖਾਣ ਵਾਲਾ ਸੋਡਾ) ਦਾ ਰਸਾਇਣਿਕ ਨਾਂ ਅਤੇ ਸੂਤਰ ਕੀ ਹੈ?', 'ਸੋਡੀਅਮ ਹਾਈਡ੍ਰੋਜਨ ਕਾਰਬੋਨੇਟ (NaHCO₃)', ['ਸੋਡੀਅਮ ਹਾਈਡ੍ਰੋਜਨ ਕਾਰਬੋਨੇਟ (NaHCO₃)', 'ਸੋਡੀਅਮ ਕਾਰਬੋਨੇਟ (Na₂CO₃)', 'ਕੈਲਸ਼ੀਅਮ ਕਾਰਬੋਨੇਟ', 'ਸੋਡੀਅਮ ਹਾਈਡ੍ਰੋਕਸਾਈਡ'], 'What is the chemical name and formula of Baking Soda?', 'ਸੋਡੀਅਮ ਹਾਈਡ੍ਰੋਜਨ ਕਾਰਬੋਨੇਟ (NaHCO₃)', ['ਸੋਡੀਅਮ ਹਾਈਡ੍ਰੋਜਨ ਕਾਰਬੋਨੇਟ (NaHCO₃)', 'ਸੋਡੀਅਮ ਕਾਰਬੋਨੇਟ (Na₂CO₃)', 'ਕੈਲਸ਼ੀਅਮ ਕਾਰਬੋਨੇਟ', 'ਸੋਡੀਅਮ ਹਾਈਡ੍ਰੋਕਸਾਈਡ']),
        ('ਧੋਣ ਵਾਲੇ ਸੋਡੇ (Washing Soda) ਵਿੱਚ ਕ੍ਰਿਸਟਲੀਕਰਨ ਦੇ ਪਾਣੀ ਦੇ ਕਿੰਨੇ ਅਣੂ ਹੁੰਦੇ ਹਨ?', '10 ਅਣੂ (10H₂O)', ['10 ਅਣੂ (10H₂O)', '2 ਅਣੂ', '5 ਅਣੂ', '7 ਅਣੂ'], 'How many water molecules of crystallization are present in Washing Soda (Na₂CO₃·10H₂O)?', '10 ਅਣੂ (10H₂O)', ['10 ਅਣੂ (10H₂O)', '2 ਅਣੂ', '5 ਅਣੂ', '7 ਅਣੂ']),
        ('ਪਲਾਸਟਰ ਆਫ਼ ਪੈਰਿਸ (POP) ਦਾ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?', 'CaSO₄·½H₂O (ਕੈਲਸ਼ੀਅਮ ਸਲਫੇਟ ਹੈਮੀਹਾਈਡ੍ਰੇਟ)', ['CaSO₄·½H₂O (ਕੈਲਸ਼ੀਅਮ ਸਲਫੇਟ ਹੈਮੀਹਾਈਡ੍ਰੇਟ)', 'CaSO₄·2H₂O', 'CaSO₄', 'CaCO₃'], 'What is the chemical formula of Plaster of Paris?', 'CaSO₄·½H₂O (ਕੈਲਸ਼ੀਅਮ ਸਲਫੇਟ ਹੈਮੀਹਾਈਡ੍ਰੇਟ)', ['CaSO₄·½H₂O (ਕੈਲਸ਼ੀਅਮ ਸਲਫੇਟ ਹੈਮੀਹਾਈਡ੍ਰੇਟ)', 'CaSO₄·2H₂O', 'CaSO₄', 'CaCO₃']),
        ('ਜਿਪਸਮ (Gypsum) ਦਾ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?', 'CaSO₄·2H₂O', ['CaSO₄·2H₂O', 'CaSO₄·½H₂O', 'CuSO₄·5H₂O', 'FeSO₄·7H₂O'], 'What is the chemical formula of Gypsum used to manufacture POP?', 'CaSO₄·2H₂O', ['CaSO₄·2H₂O', 'CaSO₄·½H₂O', 'CuSO₄·5H₂O', 'FeSO₄·7H₂O']),
        ('ਵਿਰੰਜਕ ਚੂਰਨ (Bleaching Powder) ਦਾ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?', 'CaOCl₂ (ਕੈਲਸ਼ੀਅਮ ਆਕਸੀਕਲੋਰਾਈਡ)', ['CaOCl₂ (ਕੈਲਸ਼ੀਅਮ ਆਕਸੀਕਲੋਰਾਈਡ)', 'CaCl₂', 'Ca(OH)₂', 'CaCO₃'], 'What is the chemical formula of Bleaching Powder used for disinfection?', 'CaOCl₂ (ਕੈਲਸ਼ੀਅਮ ਆਕਸੀਕਲੋਰਾਈਡ)', ['CaOCl₂ (ਕੈਲਸ਼ੀਅਮ ਆਕਸੀਕਲੋਰਾਈਡ)', 'CaCl₂', 'Ca(OH)₂', 'CaCO₃']),
        ("ਮਨੁੱਖੀ ਮੂੰਹ ਦਾ pH ਮੁੱਲ ਕਿੰਨੇ ਤੋਂ ਘੱਟ ਹੋਣ 'ਤੇ ਦੰਦਾਂ ਦਾ ਖੋਰ (Tooth Decay) ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ?", '5.5 ਤੋਂ ਘੱਟ', ['5.5 ਤੋਂ ਘੱਟ', '7.0 ਤੋਂ ਘੱਟ', '8.5 ਤੋਂ ਘੱਟ', '4.0 ਤੋਂ ਘੱਟ'], 'Tooth decay begins when the pH inside human mouth falls below:', '5.5 ਤੋਂ ਘੱਟ', ['5.5 ਤੋਂ ਘੱਟ', '7.0 ਤੋਂ ਘੱਟ', '8.5 ਤੋਂ ਘੱਟ', '4.0 ਤੋਂ ਘੱਟ']),
        ('ਮਧੂਮੱਖੀ ਦੇ ਡੰਗ ਵਿੱਚ ਕਿਹੜਾ ਤੇਜ਼ਾਬ ਹੁੰਦਾ ਹੈ ਜੋ ਦਰਦ ਅਤੇ ਜਲਣ ਪੈਦਾ ਕਰਦਾ ਹੈ?', 'ਮੈਥਾਨੋਇਕ ਐਸਿਡ / ਫਾਰਮਿਕ ਐਸਿਡ (Methanoic Acid)', ['ਮੈਥਾਨੋਇਕ ਐਸਿਡ / ਫਾਰਮਿਕ ਐਸਿਡ (Methanoic Acid)', 'ਐਸੀਟਿਕ ਐਸਿਡ', 'ਸਿਟ੍ਰਿਕ ਐਸਿਡ', 'ਟਾਰਟਰਿਕ ਐਸਿਡ'], 'Which acid is injected by a bee sting or nettle leaf hair causing burning irritation?', 'ਮੈਥਾਨੋਇਕ ਐਸਿਡ / ਫਾਰਮਿਕ ਐਸਿਡ (Methanoic Acid)', ['ਮੈਥਾਨੋਇਕ ਐਸਿਡ / ਫਾਰਮਿਕ ਐਸਿਡ (Methanoic Acid)', 'ਐਸੀਟਿਕ ਐਸਿਡ', 'ਸਿਟ੍ਰਿਕ ਐਸਿਡ', 'ਟਾਰਟਰਿਕ ਐਸਿਡ']),
        ('ਸੰਗਮਰਮਰ (Marble) ਅਤੇ ਚੂਨੇ ਦੇ ਪੱਥਰ ਦਾ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?', 'CaCO₃ (ਕੈਲਸ਼ੀਅਮ ਕਾਰਬੋਨੇਟ)', ['CaCO₃ (ਕੈਲਸ਼ੀਅਮ ਕਾਰਬੋਨੇਟ)', 'CaO', 'Ca(OH)₂', 'CaCl₂'], 'What is the chemical formula of limestone, chalk and marble?', 'CaCO₃ (ਕੈਲਸ਼ੀਅਮ ਕਾਰਬੋਨੇਟ)', ['CaCO₃ (ਕੈਲਸ਼ੀਅਮ ਕਾਰਬੋਨੇਟ)', 'CaO', 'Ca(OH)₂', 'CaCl₂']),
        ('ਅਣਬੁਝੇ ਚੂਨੇ (Quick lime) ਦਾ ਰਸਾਇਣਿਕ ਸੂਤਰ ਕੀ ਹੈ?', 'CaO (ਕੈਲਸ਼ੀਅਮ ਆਕਸਾਈਡ)', ['CaO (ਕੈਲਸ਼ੀਅਮ ਆਕਸਾਈਡ)', 'Ca(OH)₂', 'CaCO₃', 'CaCl₂'], 'What is the chemical formula of Quicklime?', 'CaO (ਕੈਲਸ਼ੀਅਮ ਆਕਸਾਈਡ)', ['CaO (ਕੈਲਸ਼ੀਅਮ ਆਕਸਾਈਡ)', 'Ca(OH)₂', 'CaCO₃', 'CaCl₂']),
    ]:
        exp_pa = f"ਅਧਿਕਾਰਤ PSEB ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to official PSEB Class 10 Science syllabus: {ans_en} is the correct answer."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch8_pa, "Heredity, Carbon Compounds & Electromagnetism"))

    # Science Subjectives (75 Qs)
    # 24 VSA (2 marks), 24 SA (3 marks), 12 Case (4 marks), 15 LA (5 marks)
    subjectives = []
    
    # 24 VSA
    vsa_specs = [
        ("ਸੰਤੁਲਿਤ ਰਸਾਇਣਿਕ ਸਮੀਕਰਨ ਕੀ ਹੁੰਦੀ ਹੈ? ਇੱਕ ਉਦਾਹਰਣ ਦਿਓ।", "What is a balanced chemical equation? Give an example.", ch1_pa),
        ("ਤੇਲ ਅਤੇ ਚਰਬੀ ਯੁਕਤ ਭੋਜਨ ਪਦਾਰਥਾਂ ਨੂੰ ਨਾਈਟ੍ਰੋਜਨ ਨਾਲ ਕਿਉਂ ਫਲੱਸ਼ ਕੀਤਾ ਜਾਂਦਾ ਹੈ?", "Why are oil and fat containing food items flushed with nitrogen?", ch1_pa),
        ("ਧਾਤਾਂ ਦੀ ਪ੍ਰਤੀਕਿਰਿਆਸ਼ੀਲਤਾ ਲੜੀ (Reactivity Series) ਕੀ ਹੈ?", "What is the reactivity series of metals?", ch3_pa),
        ("ਪਲਾਸਟਰ ਆਫ਼ ਪੈਰਿਸ ਨੂੰ ਨਮੀ-ਰੋਕੂ ਬਰਤਨ ਵਿੱਚ ਕਿਉਂ ਰੱਖਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ?", "Why should Plaster of Paris be stored in a moisture-proof container?", ch2_pa),
        ("ਧੋਣ ਵਾਲੇ ਸੋਡੇ ਦੇ ਦੋ ਮਹੱਤਵਪੂਰਨ ਉਪਯੋਗ ਲਿਖੋ।", "State two important uses of washing soda.", ch2_pa),
        ("ਆਕਸੀ-ਸਾਹ-ਕਿਰਿਆ ਅਤੇ ਅਣ-ਆਕਸੀ ਸਾਹ-ਕਿਰਿਆ ਵਿੱਚ ਦੋ ਅੰਤਰ ਲਿਖੋ।", "State two differences between aerobic and anaerobic respiration.", ch5_pa),
        ("ਧਮਨੀਆਂ (Arteries) ਅਤੇ ਸ਼ਿਰਾਵਾਂ (Veins) ਵਿੱਚ ਦੋ ਮੁੱਖ ਅੰਤਰ ਸਪੱਸ਼ਟ ਕਰੋ।", "Differentiate between arteries and veins with two key points.", ch5_pa),
        ("ਪੌਦਿਆਂ ਵਿੱਚ ਜ਼ਾਈਲਮ ਅਤੇ ਫਲੋਇਮ ਦਾ ਮੁੱਖ ਕੰਮ ਕੀ ਹੈ?", "What are the primary functions of xylem and phloem in plants?", ch5_pa),
        ("ਨਿਊਰੋਨ (ਤੰਤੂ ਸੈੱਲ) ਦੇ ਤਿੰਨ ਮੁੱਖ ਭਾਗ ਕਿਹੜੇ ਹਨ?", "Name the three main structural parts of a neuron.", ch6_pa),
        ("ਪ੍ਰਤੀਵਰਤੀ ਕਿਰਿਆ (Reflex Action) ਕੀ ਹੁੰਦੀ ਹੈ? ਇੱਕ ਉਦਾਹਰਣ ਦਿਓ।", "What is a reflex action? Give an example.", ch6_pa),
        ("ਡੀ.ਐਨ.ਏ. (DNA) ਦੀ ਨਕਲ ਬਣਨਾ ਪ੍ਰਜਣਨ ਲਈ ਕਿਉਂ ਜ਼ਰੂਰੀ ਹੈ?", "Why is DNA copying an essential part of reproduction?", ch6_pa),
        ("ਮਨੁੱਖੀ ਨਰ ਵਿੱਚ ਸ਼ੁਕਰਾਣੂਆਂ ਦੇ ਉਤਪਾਦਨ ਲਈ ਅੰਡਕੋਸ਼ ਪੇਟ ਖੋਲ੍ਹ ਤੋਂ ਬਾਹਰ ਕਿਉਂ ਹੁੰਦੇ ਹਨ?", "Why are testes located outside the abdominal cavity in human males?", ch6_pa),
        ("ਪ੍ਰਕਾਸ਼ ਦੇ ਪਰਾਵਰਤਨ ਦੇ ਦੋ ਨਿਯਮ ਲਿਖੋ।", "State the two laws of reflection of light.", ch7_pa),
        ("ਪ੍ਰਕਾਸ਼ ਦੇ ਅਪਵਰਤਨ ਦੇ ਦੋ ਨਿਯਮ (ਸਨੈੱਲ ਦਾ ਨਿਯਮ ਸਮੇਤ) ਲਿਖੋ।", "State the two laws of refraction of light including Snell's law.", ch7_pa),
        ("ਅਵਤਲ ਦਰਪਣ ਦੇ ਦੋ ਮੁੱਖ ਉਪਯੋਗ ਲਿਖੋ।", "State two primary practical uses of concave mirrors.", ch7_pa),
        ("ਤਾਰੇ ਕਿਉਂ ਟਿਮਟਿਮਾਉਂਦੇ ਹਨ ਪਰ ਗ੍ਰਹਿ ਕਿਉਂ ਨਹੀਂ ਟਿਮਟਿਮਾਉਂਦੇ?", "Why do stars twinkle while planets do not twinkle?", ch7_pa),
        ("ਸਵੱਛ ਅਸਮਾਨ ਦਾ ਰੰਗ ਨੀਲਾ ਕਿਉਂ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ?", "Why does the clear sky appear blue in colour?", ch7_pa),
        ("ਕਿਸੇ ਚਾਲਕ ਦਾ ਪ੍ਰਤੀਰੋਧ ਕਿਨ੍ਹਾਂ ਕਾਰਕਾਂ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ?", "On what factors does the electrical resistance of a conductor depend?", ch8_pa),
        ("ਓਹਮ ਦੇ ਨਿਯਮ ਦਾ ਕਥਨ ਲਿਖੋ।", "State Ohm's Law.", ch8_pa),
        ("ਜੂਲ ਦੇ ਤਾਪਣ ਨਿਯਮ ਦਾ ਕਥਨ ਅਤੇ ਗਣਿਤਿਕ ਸੂਤਰ ਲਿਖੋ।", "State Joule's Law of Heating and give its mathematical equation.", ch8_pa),
        ("ਫਲੇਮਿੰਗ ਦੇ ਖੱਬੇ ਹੱਥ ਦੇ ਨਿਯਮ ਦਾ ਕਥਨ ਲਿਖੋ।", "State Fleming's Left-Hand Rule.", ch8_pa),
        ("ਓਜ਼ੋਨ ਕੀ ਹੈ ਅਤੇ ਇਹ ਕਿਸੇ ਪਾਰਿਸਥਿਤਿਕ ਪ੍ਰਬੰਧ ਨੂੰ ਕਿਵੇਂ ਪ੍ਰਭਾਵਿਤ ਕਰਦੀ ਹੈ?", "What is ozone and how does it protect an ecosystem?", ch8_pa),
        ("ਜੈਵਿਕ ਵਧਾਓ (Biomagnification) ਕੀ ਹੈ?", "What is biological biomagnification?", ch8_pa),
        ("10 ਪ੍ਰਤੀਸ਼ਤ ਊਰਜਾ ਦਾ ਨਿਯਮ (Lindeman's 10% law) ਕੀ ਹੈ?", "State the 10 percent law of energy transfer in an ecosystem.", ch8_pa)
    ]
    for q_pa, q_en, ch in vsa_specs:
        ans_pa = f"ਪੜਾਅ 1: ਵਿਗਿਆਨਕ ਸਿਧਾਂਤ / ਪਰਿਭਾਸ਼ਾ (1 ਅੰਕ)\nਪੜਾਅ 2: ਸਟੀਕ ਉਦਾਹਰਣ ਜਾਂ ਰਸਾਇਣਿਕ ਸਮੀਕਰਨ/ਯੂਨਿਟ (1 ਅੰਕ)।"
        ans_en = f"Step 1: Scientific principle / definition (1 mark)\nStep 2: Concrete example or chemical equation/units (1 mark)."
        rubric = ["ਮੁੱਖ ਪਰਿਭਾਸ਼ਾ: 1 ਅੰਕ", "ਉਦਾਹਰਣ / ਸਮੀਕਰਨ: 1 ਅੰਕ"]
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": ans_pa, "ans_en": ans_en,
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": rubric, "keyPoints": ["ਵਿਗਿਆਨਕ ਸ਼ੁੱਧਤਾ", "ਸਹੀ ਉਦਾਹਰਣ"]
        })

    # 24 SA (3 marks)
    sa_specs = [
        ("ਵਿਸਥਾਪਨ ਅਤੇ ਦੋਹਰੇ ਵਿਸਥਾਪਨ ਕਿਰਿਆਵਾਂ ਵਿੱਚ ਅੰਤਰ ਸਪੱਸ਼ਟ ਕਰੋ। ਹਰੇਕ ਦੀ ਇੱਕ-ਇੱਕ ਰਸਾਇਣਿਕ ਸਮੀਕਰਨ ਲਿਖੋ।", "Differentiate between displacement and double displacement reactions with balanced equations.", ch1_pa),
        ("ਲੋਹੇ ਦੇ ਖੋਰਨ (ਜੰਗ ਲੱਗਣ) ਦੀਆਂ ਜ਼ਰੂਰੀ ਸ਼ਰਤਾਂ ਕੀ ਹਨ? ਇਸਨੂੰ ਰੋਕਣ ਦੇ ਦੋ ਤਰੀਕੇ ਲਿਖੋ।", "What are the essential conditions for rusting of iron? State two preventive methods.", ch1_pa),
        ("ਧਾਤਾਂ ਅਤੇ ਅਧਾਤਾਂ ਵਿੱਚ ਰਸਾਇਣਿਕ ਗੁਣਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਤਿੰਨ ਅੰਤਰ ਸਪੱਸ਼ਟ ਕਰੋ।", "Distinguish between metals and non-metals on the basis of chemical properties (3 points).", ch3_pa),
        ("ਰੋਸਟਿੰਗ (ਭੁੰਨਣਾ) ਅਤੇ ਕੈਲਸੀਨੇਸ਼ਨ (ਨਿਸਤਾਪਨ) ਵਿੱਚ ਕੀ ਅੰਤਰ ਹੈ? ਸਮੀਕਰਨਾਂ ਸਹਿਤ ਲਿਖੋ।", "Differentiate between roasting and calcination with relevant chemical equations.", ch3_pa),
        ("ਕਾਰਬਨ ਦੇ ਯੌਗਿਕਾਂ ਦੀ ਵੱਡੀ ਗਿਣਤੀ ਹੋਣ ਦੇ ਦੋ ਮੁੱਖ ਕਾਰਨ (ਕੈਟੀਨੇਸ਼ਨ ਅਤੇ ਟੈਟਰਾਵੈਲੈਂਸੀ) ਸਮਝਾਓ।", "Explain the two versatile properties of carbon (catenation and tetravalency) leading to millions of compounds.", ch4_pa),
        ("ਸਾਬਣ ਦੀ ਸਫ਼ਾਈ ਕਿਰਿਆ ਦੀ ਮਾਈਸੈੱਲ ਬਣਤਰ ਸਮੇਤ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the cleansing action of soap with micelle formation mechanism.", ch4_pa),
        ("ਮਨੁੱਖੀ ਪਾਚਨ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਛੋਟੀ ਆਂਦਰ ਵਿੱਚ ਭੋਜਨ ਦੇ ਪਾਚਨ ਅਤੇ ਸੋਖਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਸਮਝਾਓ।", "Explain the process of digestion and absorption of food in human small intestine.", ch5_pa),
        ("ਮਨੁੱਖੀ ਦਿਲ ਵਿੱਚ ਦੋਹਰਾ ਗੇੜ (Double Circulation) ਕੀ ਹੈ ਅਤੇ ਇਹ ਕਿਉਂ ਜ਼ਰੂਰੀ ਹੈ?", "What is double circulation in human heart and why is it necessary?", ch5_pa),
        ("ਗੁਰਦੇ ਵਿੱਚ ਨੈਫਰੋਨ ਦੁਆਰਾ ਪਿਸ਼ਾਬ ਬਣਨ ਦੀ ਪ੍ਰਕਿਰਿਆ (ਫਿਲਟਰੇਸ਼ਨ, ਮੁੜ-ਸੋਖਣ) ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Describe urine formation in human nephron highlighting ultrafiltration and selective reabsorption.", ch5_pa),
        ("ਪੌਦਿਆਂ ਵਿੱਚ ਟ੍ਰੋਪਿਕ ਹਰਕਤਾਂ (ਟ੍ਰੋਪਿਜ਼ਮ) ਕੀ ਹਨ? ਫੋਟੋਟ੍ਰੋਪਿਜ਼ਮ ਅਤੇ ਜੀਓਟ੍ਰੋਪਿਜ਼ਮ ਨੂੰ ਉਦਾਹਰਣ ਸਹਿਤ ਸਮਝਾਓ।", "What are tropic movements in plants? Explain phototropism and geotropism with examples.", ch6_pa),
        ("ਮਨੁੱਖੀ ਮਾਦਾ ਪ੍ਰਜਣਨ ਪ੍ਰਣਾਲੀ ਦੇ ਮੁੱਖ ਅੰਗਾਂ (ਅੰਡਕੋਸ਼, ਫੈਲੋਪੀਅਨ ਟਿਊਬ, ਬੱਚੇਦਾਨੀ) ਦੇ ਕੰਮ ਲਿਖੋ।", "State the functions of ovaries, fallopian tubes and uterus in human female reproduction.", ch6_pa),
        ("ਫੁੱਲ ਦੇ ਲੰਬਕਾਰੀ ਕੱਟ (L.S. of Flower) ਦੇ ਮੁੱਖ ਭਾਗਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the main parts of a longitudinal section of a bisexual flower.", ch6_pa),
        ("ਮੈਂਡਲ ਦੇ ਇੱਕ-ਸੰਕਰ ਕਰਾਸ (Monohybrid cross) ਦੁਆਰਾ ਪ੍ਰਭਾਵੀਤਾ ਦੇ ਨਿਯਮ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain Mendel's law of dominance using a monohybrid cross with phenotypic ratio.", ch6_pa),
        ("ਮਨੁੱਖ ਵਿੱਚ ਲਿੰਗ ਨਿਰਧਾਰਨ (Sex determination) ਕਿਵੇਂ ਹੁੰਦਾ ਹੈ? ਫਲੋਚਾਰਟ ਸਹਿਤ ਸਮਝਾਓ।", "How is sex determined in human beings? Explain with a genetic flowchart.", ch6_pa),
        ("ਇੱਕ ਅਵਤਲ ਦਰਪਣ ਦੇ ਸਾਹਮਣੇ ਵਸਤੂ C ਅਤੇ F ਦੇ ਵਿਚਕਾਰ ਰੱਖੀ ਗਈ ਹੈ। ਪ੍ਰਤੀਬਿੰਬ ਦੀ ਸਥਿਤੀ, ਆਕਾਰ ਅਤੇ ਪ੍ਰਕਿਰਤੀ ਕਿਰਨ-ਚਿੱਤਰ ਰਾਹੀਂ ਦਰਸਾਓ।", "Draw ray diagram for object placed between C and F of concave mirror and state nature of image.", ch7_pa),
        ("ਕੱਚ ਦੇ ਪ੍ਰਿਜ਼ਮ ਦੁਆਰਾ ਚਿੱਟੇ ਪ੍ਰਕਾਸ਼ ਦੇ ਵਰਣ-ਵਿਖੇਪਣ ਦਾ ਕਿਰਨ-ਚਿੱਤਰ ਬਣਾਓ ਅਤੇ ਸਪੈਕਟ੍ਰਮ ਦੇ ਰੰਗਾਂ ਦਾ ਕ੍ਰਮ ਲਿਖੋ।", "Draw a neat ray diagram showing dispersion of white light through a glass prism and list spectrum colours.", ch7_pa),
        ("ਨਿਕਟ ਦ੍ਰਿਸ਼ਟੀ ਦੋਸ਼ (Myopia) ਦੇ ਕਾਰਨ ਅਤੇ ਅਵਤਲ ਲੈਂਜ਼ ਦੁਆਰਾ ਇਸਦੇ ਨਿਵਾਰਨ ਦਾ ਕਿਰਨ-ਚਿੱਤਰ ਬਣਾਓ।", "State causes of myopia and draw ray diagram showing its correction using a concave lens.", ch7_pa),
        ("ਦੂਰ ਦ੍ਰਿਸ਼ਟੀ ਦੋਸ਼ (Hypermetropia) ਦੇ ਕਾਰਨ ਅਤੇ ਉੱਤਲ ਲੈਂਜ਼ ਦੁਆਰਾ ਨਿਵਾਰਨ ਦਾ ਕਿਰਨ-ਚਿੱਤਰ ਬਣਾਓ।", "State causes of hypermetropia and draw ray diagram showing correction with convex lens.", ch7_pa),
        ("ਤਿੰਨ ਪ੍ਰਤੀਰੋਧਕ R₁, R₂, R₃ ਲੜੀਬੱਧ ਜੋੜੇ ਗਏ ਹਨ। ਸਮਤੁੱਲ ਪ੍ਰਤੀਰੋਧ R = R₁ + R₂ + R₃ ਦੀ ਵਿਉਂਤਪਤੀ ਕਰੋ।", "Derive the expression for equivalent resistance of three resistors connected in series.", ch8_pa),
        ("ਤਿੰਨ ਪ੍ਰਤੀਰੋਧਕ R₁, R₂, R₃ ਸਮਾਂਤਰ ਜੋੜੇ ਗਏ ਹਨ। ਸਮਤੁੱਲ ਪ੍ਰਤੀਰੋਧ 1/R = 1/R₁ + 1/R₂ + 1/R₃ ਦੀ ਵਿਉਂਤਪਤੀ ਕਰੋ।", "Derive the formula for equivalent resistance of three resistors connected in parallel.", ch8_pa),
        ("ਇੱਕ ਧਾਰਾ-ਵਾਹਕ ਸਿੱਧੀ ਤਾਰ ਦੁਆਲੇ ਚੁੰਬਕੀ ਖੇਤਰ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਸੱਜੇ ਹੱਥ ਦੇ ਅੰਗੂਠੇ ਦੇ ਨਿਯਮ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Describe magnetic field lines around straight current-carrying wire and state right-hand thumb rule.", ch8_pa),
        ("ਸੋਲੇਨੋਇਡ (Solenoid) ਕੀ ਹੈ? ਇਸਦੇ ਅੰਦਰ ਚੁੰਬਕੀ ਖੇਤਰ ਕਿਹੋ ਜਿਹਾ ਹੁੰਦਾ ਹੈ ਅਤੇ ਇਸਦੀ ਵਰਤੋਂ ਇਲੈਕਟ੍ਰੋਮੈਗਨੇਟ ਬਣਾਉਣ ਲਈ ਕਿਵੇਂ ਹੁੰਦੀ ਹੈ?", "What is a solenoid? Describe magnetic field inside it and how it behaves as an electromagnet.", ch8_pa),
        ("ਘਰੇਲੂ ਬਿਜਲੀ ਸਰਕਟ ਵਿੱਚ ਅਰਥਿੰਗ (Earthing) ਕਿਉਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ ਅਤੇ ਓਵਰਲੋਡਿੰਗ ਤੇ ਸ਼ਾਰਟ ਸਰਕਟ ਵਿੱਚ ਕੀ ਅੰਤਰ ਹੈ?", "Why is earthing necessary in domestic circuits? Differentiate between overloading and short-circuiting.", ch8_pa),
        ("ਓਜ਼ੋਨ ਪਰਤ ਦਾ ਨਿਘਾਰ ਕਿਉਂ ਚਿੰਤਾ ਦਾ ਵਿਸ਼ਾ ਹੈ? ਇਸਨੂੰ ਰੋਕਣ ਲਈ ਅੰਤਰਰਾਸ਼ਟਰੀ ਪੱਧਰ 'ਤੇ ਕੀ ਕਦਮ ਚੁੱਕੇ ਗਏ ਹਨ?", "Why is depletion of ozone layer a cause of concern? What steps were taken internationally to limit CFCs?", ch8_pa)
    ]
    for q_pa, q_en, ch in sa_specs:
        ans_pa = f"ਪੜਾਅ 1: ਸੰਕਲਪ ਦਾ ਵਿਗਿਆਨਕ ਸਪੱਸ਼ਟੀਕਰਨ (1 ਅੰਕ)\nਪੜਾਅ 2: ਰਸਾਇਣਿਕ ਸਮੀਕਰਨ / ਕਿਰਨ-ਚਿੱਤਰ / ਸੂਤਰ (1.5 ਅੰਕ)\nਪੜਾਅ 3: ਨਤੀਜਾ ਅਤੇ ਵਿਹਾਰਕ ਮਹੱਤਤਾ (0.5 ਅੰਕ)।"
        ans_en = f"Step 1: Scientific explanation (1 mark)\nStep 2: Balanced equation / ray diagram / derivation (1.5 marks)\nStep 3: Conclusion and significance (0.5 mark)."
        rubric = ["ਸਿਧਾਂਤ: 1 ਅੰਕ", "ਸਮੀਕਰਨ/ਚਿੱਤਰ: 1.5 ਅੰਕ", "ਸਿੱਟਾ: 0.5 ਅੰਕ"]
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": ans_pa, "ans_en": ans_en,
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": rubric, "keyPoints": ["ਪੜਾਅਵਾਰ ਵਿਆਖਿਆ", "ਚਿੱਤਰ/ਸਮੀਕਰਨ ਸ਼ੁੱਧਤਾ", "ਮੁੱਖ ਨੁਕਤੇ"]
        })

    # 12 Case Study (4 marks)
    case_specs = [
        ("ਕੇਸ ਸਟੱਡੀ 1: ਇੱਕ ਵਿਦਿਆਰਥੀ ਨੇ ਪਰਖਨਲੀ ਵਿੱਚ ਲੈੱਡ ਨਾਈਟ੍ਰੇਟ ਪਾਊਡਰ ਲੈ ਕੇ ਬਰਨਰ 'ਤੇ ਗਰਮ ਕੀਤਾ। ਉਸਨੇ ਭੂਰੇ ਰੰਗ ਦਾ ਧੂੰਆਂ ਨਿਕਲਦਾ ਦੇਖਿਆ ਅਤੇ ਪਰਖਨਲੀ ਵਿੱਚ ਪੀਲੇ ਰੰਗ ਦਾ ਅਵਸ਼ੇਸ਼ ਬਚ ਗਿਆ। ਰਸਾਇਣਿਕ ਸਮੀਕਰਨ ਲਿਖੋ, ਗੈਸ ਦੀ ਪਛਾਣ ਕਰੋ ਅਤੇ ਕਿਰਿਆ ਦੀ ਕਿਸਮ ਦੱਸੋ।",
         "Case Study 1: A student took lead nitrate powder in a boiling tube and heated it over a burner. Brown fumes were evolved and yellow residue remained. Identify gas, write balanced equation and type of reaction.", ch1_pa),
        ("ਕੇਸ ਸਟੱਡੀ 2: ਦੰਦਾਂ ਦੇ ਖਰਾਬ ਹੋਣ (Tooth decay) ਦਾ ਮੁੱਖ ਕਾਰਨ ਮੂੰਹ ਵਿੱਚ ਤੇਜ਼ਾਬ ਦਾ ਬਣਨਾ ਹੈ। ਜਦੋਂ ਮੂੰਹ ਦਾ pH ਮੁੱਲ 5.5 ਤੋਂ ਘੱਟ ਜਾਂਦਾ ਹੈ ਤਾਂ ਦੰਦਾਂ ਦੀ ਇਨਾਮਲ ਖੁਰਨੀ ਸ਼ੁਰੂ ਹੋ ਜਾਂਦੀ ਹੈ। ਦੰਦਾਂ ਦੀ ਇਨਾਮਲ ਦਾ ਰਸਾਇਣਿਕ ਨਾਮ ਲਿਖੋ, ਤੇਜ਼ਾਬ ਬਣਨ ਦਾ ਕਾਰਨ ਸਮਝਾਓ ਅਤੇ ਟੂਥਪੇਸਟ ਦੀ ਪ੍ਰਕਿਰਤੀ ਦੱਸੋ।",
         "Case Study 2: Tooth decay begins when mouth pH falls below 5.5. Identify enamel chemical composition, explain why mouth pH decreases after eating sweets, and state nature and role of toothpaste.", ch2_pa),
        ("ਕੇਸ ਸਟੱਡੀ 3: ਲੋਹਾ ਕੁਦਰਤ ਵਿੱਚ ਆਕਸਾਈਡ ਦੇ ਰੂਪ ਵਿੱਚ ਮਿਲਦਾ ਹੈ। ਥਰਮਾਈਟ ਕਿਰਿਆ ਵਿੱਚ ਆਇਰਨ ਆਕਸਾਈਡ ਨੂੰ ਐਲੂਮੀਨੀਅਮ ਪਾਊਡਰ ਨਾਲ ਗਰਮ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਜਿਸ ਨਾਲ ਪਿਘਲਿਆ ਲੋਹਾ ਬਣਦਾ ਹੈ ਜੋ ਰੇਲਵੇ ਪਟੜੀਆਂ ਨੂੰ ਜੋੜਨ ਦੇ ਕੰਮ ਆਉਂਦਾ ਹੈ। ਸਮੀਕਰਨ ਲਿਖੋ, ਰਿਡਿਊਸਿੰਗ ਏਜੰਟ ਦੱਸੋ ਅਤੇ ਇਸਨੂੰ ਥਰਮਾਈਟ ਪ੍ਰਕਿਰਿਆ ਕਿਉਂ ਕਹਿੰਦੇ ਹਨ?",
         "Case Study 3: Thermite process is used to join railway tracks. Fe₂O₃ is reacted with aluminium powder. Write balanced equation, identify oxidizing/reducing agents, and explain why molten iron is produced.", ch3_pa),
        ("ਕੇਸ ਸਟੱਡੀ 4: ਸਾਬਣ ਅਤੇ ਡਿਟਰਜੈਂਟ ਦੋਵੇਂ ਸਫ਼ਾਈ ਏਜੰਟ ਹਨ। ਸਖ਼ਤ ਪਾਣੀ ਵਿੱਚ ਕੈਲਸ਼ੀਅਮ ਅਤੇ ਮੈਗਨੀਸ਼ੀਅਮ ਦੇ ਲੂਣ ਹੁੰਦੇ ਹਨ ਜੋ ਸਾਬਣ ਨਾਲ ਅਘੁਲਣਸ਼ੀਲ ਅਵਖੇਪ (ਸਕਮ - Scum) ਬਣਾਉਂਦੇ ਹਨ ਜਦੋਂ ਕਿ ਡਿਟਰਜੈਂਟ ਸਕਮ ਨਹੀਂ ਬਣਾਉਂਦੇ। ਮਾਈਸੈੱਲ ਬਣਤਰ ਸਮਝਾਓ ਅਤੇ ਡਿਟਰਜੈਂਟ ਦੇ ਲਾਭ ਲਿਖੋ।",
         "Case Study 4: Hard water contains Ca²⁺ and Mg²⁺ ions which react with soap to form insoluble scum. Explain cleansing action of soap via micelle formation, and justify why synthetic detergents work in hard water.", ch4_pa),
        ("ਕੇਸ ਸਟੱਡੀ 5: ਮਨੁੱਖ ਵਿੱਚ ਸਾਹ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਫੇਫੜਿਆਂ ਦੇ ਅੰਦਰ ਲੱਖਾਂ ਐਲਵੀਓਲੀ (Alveoli) ਹੁੰਦੀਆਂ ਹਨ ਜੋ ਜੇਕਰ ਫੈਲਾਈਆਂ ਜਾਣ ਤਾਂ ਲਗਭਗ 80 ਵਰਗ ਮੀਟਰ ਖੇਤਰਫਲ ਘੇਰਦੀਆਂ ਹਨ। ਐਲਵੀਓਲੀ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ, ਗੈਸਾਂ ਦੇ ਵਟਾਂਦਰੇ ਅਤੇ ਹੀਮੋਗਲੋਬਿਨ ਦੀ ਮਹੱਤਤਾ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।",
         "Case Study 5: Alveoli provide extensive surface area (~80 m²) for gaseous exchange. Analyze characteristics of respiratory surface, role of hemoglobin, and consequences of carbon monoxide inhalation.", ch5_pa),
        ("ਕੇਸ ਸਟੱਡੀ 6: ਇੱਕ ਵਿਅਕਤੀ ਦਾ ਐਕਸੀਡੈਂਟ ਹੋਣ ਤੋਂ ਬਾਅਦ ਉਸਨੂੰ ਸਰੀਰ ਦਾ ਸੰਤੁਲਨ ਬਣਾਈ ਰੱਖਣ ਅਤੇ ਸਿੱਧਾ ਤੁਰਨ ਵਿੱਚ ਮੁਸ਼ਕਿਲ ਆ ਰਹੀ ਹੈ, ਜਦੋਂ ਕਿ ਉਸਦੀ ਸੋਚਣ-ਸਮਝਣ ਦੀ ਸ਼ਕਤੀ ਠੀਕ ਹੈ। ਦੱਸੋ ਦਿਮਾਗ ਦਾ ਕਿਹੜਾ ਹਿੱਸਾ ਪ੍ਰਭਾਵਿਤ ਹੋਇਆ ਹੈ ਅਤੇ ਸੈਰੀਬ੍ਰਮ ਤੇ ਸੈਰੀਬੇਲਮ ਦੇ ਕੰਮਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ।",
         "Case Study 6: After a road accident, a patient experiences loss of body balance and motor precision, though speech and memory are intact. Identify the damaged brain region and contrast functions of cerebrum vs cerebellum.", ch6_pa),
        ("ਕੇਸ ਸਟੱਡੀ 7: ਇੱਕ ਕਲਾਸਰੂਮ ਵਿੱਚ ਆਖ਼ਰੀ ਬੈਂਚ 'ਤੇ ਬੈਠੇ ਵਿਦਿਆਰਥੀ ਨੂੰ ਬਲੈਕਬੋਰਡ 'ਤੇ ਲਿਖਿਆ ਸਾਫ਼ ਦਿਖਾਈ ਨਹੀਂ ਦਿੰਦਾ ਪਰ ਉਹ ਆਪਣੀ ਕਿਤਾਬ ਆਸਾਨੀ ਨਾਲ ਪੜ੍ਹ ਲੈਂਦਾ ਹੈ। ਦ੍ਰਿਸ਼ਟੀ ਦੋਸ਼ ਦਾ ਨਾਮ, ਇਸਦੇ ਦੋ ਸੰਭਵ ਕਾਰਨ ਅਤੇ ਇਸਦੇ ਨਿਵਾਰਨ ਲਈ ਲੈਂਜ਼ ਦੀ ਕਿਸਮ ਅਤੇ ਕਿਰਨ-ਚਿੱਤਰ ਬਣਾਓ।",
         "Case Study 7: A student sitting on last bench cannot read blackboard clearly but reads textbook comfortably. Identify eye defect, state two causes, and draw ray diagram showing correction with suitable lens.", ch7_pa),
        ("ਕੇਸ ਸਟੱਡੀ 8: ਇੱਕ ਬਿਜਲਈ ਹੀਟਰ ਦਾ ਤਾਰ ਐਲੀਮੈਂਟ ਨਾਈਕ੍ਰੋਮ (Nichrome) ਦਾ ਬਣਿਆ ਹੁੰਦਾ ਹੈ ਜਦੋਂ ਕਿ ਜੋੜਨ ਵਾਲੀਆਂ ਤਾਰਾਂ ਤਾਂਬੇ ਦੀਆਂ ਹੁੰਦੀਆਂ ਹਨ। ਹੀਟਰ ਦਾ ਐਲੀਮੈਂਟ ਲਾਲ ਗਰਮ ਹੋ ਕੇ ਚਮਕਦਾ ਹੈ ਪਰ ਜੋੜਨ ਵਾਲੀ ਤਾਰ ਗਰਮ ਨਹੀਂ ਹੁੰਦੀ। ਜੂਲ ਦੇ ਤਾਪਣ ਨਿਯਮ H = I²Rt ਦੇ ਆਧਾਰ 'ਤੇ ਇਸਦਾ ਵਿਗਿਆਨਕ ਕਾਰਨ ਸਮਝਾਓ।",
         "Case Study 8: An electric room heater's nichrome element glows red-hot while copper connecting cord does not. Explain this observation using Joule's law of heating H = I²Rt and differences in resistivity.", ch8_pa),
        ("ਕੇਸ ਸਟੱਡੀ 9: ਇੱਕ ਘਰ ਵਿੱਚ 100 ਵਾਟ ਦੇ 4 ਬਲਬ ਰੋਜ਼ਾਨਾ 5 ਘੰਟੇ ਅਤੇ 1500 ਵਾਟ ਦਾ ਗੀਜ਼ਰ ਰੋਜ਼ਾਨਾ 2 ਘੰਟੇ ਚੱਲਦਾ ਹੈ। 30 ਦਿਨਾਂ ਦੇ ਮਹੀਨੇ ਵਿੱਚ ਕੁੱਲ ਖਪਤ ਹੋਈ ਬਿਜਲੀ ਊਰਜਾ ਕਿਲੋਵਾਟ-ਘੰਟਾ (ਯੂਨਿਟਾਂ) ਵਿੱਚ ਪਤਾ ਕਰੋ ਅਤੇ ₹6 ਪ੍ਰਤੀ ਯੂਨਿਟ ਦੀ ਦਰ ਨਾਲ ਬਿੱਲ ਦੀ ਗਣਨਾ ਕਰੋ।",
         "Case Study 9: A house uses four 100W bulbs for 5 hours daily and a 1500W geyser for 2 hours daily. Calculate total electric energy consumed in 30 days in kWh and cost at ₹6 per unit.", ch8_pa),
        ("ਕੇਸ ਸਟੱਡੀ 10: ਇੱਕ ਭੋਜਨ ਲੜੀ ਵਿੱਚ: ਘਾਹ → ਟਿੱਡਾ → ਡੱਡੂ → ਸੱਪ → ਬਾਜ਼। ਜੇਕਰ ਘਾਹ ਦੁਆਰਾ 20,000 ਜੂਲ ਸੂਰਜੀ ਊਰਜਾ ਜਜ਼ਬ ਕੀਤੀ ਗਈ ਹੈ, ਤਾਂ ਲਿੰਡਮੈਨ ਦੇ 10% ਨਿਯਮ ਅਨੁਸਾਰ ਬਾਜ਼ (Hawk) ਨੂੰ ਕਿੰਨੀ ਊਰਜਾ ਮਿਲੇਗੀ? ਊਰਜਾ ਦੇ ਪ੍ਰਵਾਹ ਦਾ ਫਲੋਚਾਰਟ ਬਣਾਓ।",
         "Case Study 10: In food chain: Grass → Grasshopper → Frog → Snake → Hawk. If grass captures 20,000 J of solar energy, calculate energy reaching hawk using 10% law and draw energy pyramid flow.", ch8_pa),
        ("ਕੇਸ ਸਟੱਡੀ 11: ਕਿਸਾਨਾਂ ਵੱਲੋਂ ਫ਼ਸਲਾਂ 'ਤੇ ਵੱਡੀ ਮਾਤਰਾ ਵਿੱਚ ਕੀਟਨਾਸ਼ਕ (Pesticides) ਛਿੜਕੇ ਜਾਂਦੇ ਹਨ। ਇਹ ਕੀਟਨਾਸ਼ਕ ਮਿੱਟੀ ਅਤੇ ਪਾਣੀ ਰਾਹੀਂ ਭੋਜਨ ਲੜੀ ਵਿੱਚ ਦਾਖਲ ਹੋ ਕੇ ਮਨੁੱਖੀ ਸਰੀਰ ਵਿੱਚ ਸਭ ਤੋਂ ਵੱਧ ਮਾਤਰਾ ਵਿੱਚ ਜਮ੍ਹਾਂ ਹੋ ਜਾਂਦੇ ਹਨ। ਇਸ ਵਰਤਾਰੇ ਦਾ ਨਾਮ ਲਿਖੋ ਅਤੇ ਇਸਦੇ ਮਾੜੇ ਪ੍ਰਭਾਵਾਂ ਦੀ ਚਰਚਾ ਕਰੋ।",
         "Case Study 11: Pesticides applied to crops enter food chains through soil/water and accumulate in highest concentration in top predators including humans. Identify process (biomagnification) and explain toxic consequences.", ch8_pa),
        ("ਕੇਸ ਸਟੱਡੀ 12: ਇੱਕ ਵਿਗਿਆਨੀ ਨੇ ਮਟਰ ਦੇ ਪੌਦਿਆਂ 'ਤੇ ਪ੍ਰਯੋਗ ਕਰਦਿਆਂ ਗੋਲ-ਪੀਲੇ ਬੀਜਾਂ (RRYY) ਵਾਲੇ ਪੌਦੇ ਦਾ ਝੁਰੜੀਦਾਰ-ਹਰੇ ਬੀਜਾਂ (rryy) ਵਾਲੇ ਪੌਦੇ ਨਾਲ ਕਰਾਸ ਕਰਵਾਇਆ। F₁ ਪੀੜ੍ਹੀ ਵਿੱਚ ਸਾਰੇ ਪੌਦੇ ਗੋਲ-ਪੀਲੇ ਸਨ। F₂ ਪੀੜ੍ਹੀ ਦੇ ਲੱਛਣ ਪ੍ਰਰੂਪ (Phenotypic ratio) ਪਨੈਟ ਸੁਕੇਅਰ ਬਣਾ ਕੇ ਸਪੱਸ਼ਟ ਕਰੋ।",
         "Case Study 12: In a dihybrid cross between round yellow seeds (RRYY) and wrinkled green seeds (rryy), F₁ progeny is round yellow. Construct Punnett square for F₂ generation and determine phenotypic ratio 9:3:3:1.", ch6_pa)
    ]
    for q_pa, q_en, ch in case_specs:
        ans_pa = f"ਪੜਾਅ 1: ਕੇਸ ਪ੍ਰਸੰਗ ਦੀ ਪਛਾਣ ਅਤੇ ਵਿਗਿਆਨਕ ਸਿਧਾਂਤ (1 ਅੰਕ)\nਪੜਾਅ 2: ਭਾਗ (ੳ) ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ (1.5 ਅੰਕ)\nਪੜਾਅ 3: ਭਾਗ (ਅ) ਦਾ ਹੱਲ ਅਤੇ ਸਿੱਟਾ (1.5 ਅੰਕ)।"
        ans_en = f"Step 1: Case context identification and underlying principle (1 mark)\nStep 2: Sub-part (a) analytical deduction (1.5 marks)\nStep 3: Sub-part (b) quantitative solution / conclusion (1.5 marks)."
        rubric = ["ਪ੍ਰਸੰਗ ਪਛਾਣ: 1 ਅੰਕ", "ਹਿੱਸਾ (ੳ): 1.5 ਅੰਕ", "ਹਿੱਸਾ (ਅ): 1.5 ਅੰਕ"]
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": ans_pa, "ans_en": ans_en,
            "marks": 4, "type": "case_study", "chapter": ch,
            "rubric": rubric, "keyPoints": ["ਯੋਗਤਾ-ਆਧਾਰਿਤ ਵਿਸ਼ਲੇਸ਼ਣ", "ਪ੍ਰਯੋਗਿਕ ਮੁਲਾਂਕਣ", "ਵਿਗਿਆਨਕ ਸਿੱਟਾ"]
        })

    # 15 LA (5 marks)
    la_specs = [
        ("ਧਾਤਾਂ ਦੇ ਨਿਸ਼ਕਰਸ਼ਨ (Extraction of metals) ਦੀਆਂ ਵੱਖ-ਵੱਖ ਵਿਧੀਆਂ (ਘੱਟ, ਦਰਮਿਆਨੀ ਅਤੇ ਵੱਧ ਪ੍ਰਤੀਕਿਰਿਆਸ਼ੀਲ ਧਾਤਾਂ ਲਈ) ਰਸਾਇਣਿਕ ਸਮੀਕਰਨਾਂ ਸਹਿਤ ਸਮਝਾਓ। ਤਾਂਬੇ ਦੇ ਬਿਜਲਈ ਸ਼ੁੱਧੀਕਰਨ (Electrolytic refining) ਦਾ ਨਾਮਜ਼ਦ ਚਿੱਤਰ ਬਣਾਓ।",
         "Explain extraction of metals from ores across reactivity series with equations. Draw labeled diagram of electrolytic refining of copper.", ch3_pa),
        ("ਐਥੇਨੋਲ (Ethanol) ਅਤੇ ਐਥੇਨੋਇਕ ਐਸਿਡ (Ethanoic acid) ਦੇ ਭੌਤਿਕ ਅਤੇ ਰਸਾਇਣਿਕ ਗੁਣਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ। ਐਸਟਰੀਕਰਨ ਅਤੇ ਸਾਬਣੀਕਰਨ ਕਿਰਿਆਵਾਂ ਦੀਆਂ ਰਸਾਇਣਿਕ ਸਮੀਕਰਨਾਂ ਲਿਖੋ।",
         "Compare physical and chemical properties of ethanol and ethanoic acid. Write balanced chemical equations for esterification and saponification.", ch4_pa),
        ("ਮਨੁੱਖੀ ਪਾਚਨ ਪ੍ਰਣਾਲੀ ਦਾ ਸੁੰਦਰ ਅਤੇ ਨਾਮਜ਼ਦ ਚਿੱਤਰ ਬਣਾਓ। ਮਿਹਦੇ ਅਤੇ ਛੋਟੀ ਆਂਦਰ ਵਿੱਚ ਭੋਜਨ ਦੇ ਪਾਚਨ ਦੀ ਵਿਸਤ੍ਰਿਤ ਵਿਆਖਿਆ ਕਰੋ।",
         "Draw a neat, labeled diagram of human alimentary canal. Explain in detail the digestion of food in stomach and small intestine.", ch5_pa),
        ("ਮਨੁੱਖੀ ਦਿਲ ਦੀ ਅੰਦਰੂਨੀ ਬਣਤਰ ਦਾ ਨਾਮਜ਼ਦ ਚਿੱਤਰ ਬਣਾਓ ਅਤੇ ਖੂਨ ਦੇ ਦੋਹਰੇ ਗੇੜ (Double circulation) ਦੀ ਪੜਾਅਵਾਰ ਵਿਆਖਿਆ ਕਰੋ।",
         "Draw a labeled diagram of internal structure of human heart. Explain step-by-step mechanism of double circulation of blood in human body.", ch5_pa),
        ("ਮਨੁੱਖੀ ਗੁਰਦੇ ਦੀ ਕਾਰਜਸ਼ੀਲ ਇਕਾਈ ਨੈਫਰੋਨ (Nephron) ਦਾ ਨਾਮਜ਼ਦ ਚਿੱਤਰ ਬਣਾਓ ਅਤੇ ਪਿਸ਼ਾਬ ਨਿਰਮਾਣ ਦੇ ਤਿੰਨ ਪੜਾਵਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।",
         "Draw a neat labeled diagram of human nephron. Describe the three stages of urine formation: ultrafiltration, selective reabsorption and tubular secretion.", ch5_pa),
        ("ਮਨੁੱਖੀ ਦਿਮਾਗ ਦਾ ਨਾਮਜ਼ਦ ਚਿੱਤਰ ਬਣਾਓ। ਫੋਰਬ੍ਰੇਨ, ਮਿਡਬ੍ਰੇਨ ਅਤੇ ਹਿੰਡਬ੍ਰੇਨ ਦੇ ਮੁੱਖ ਭਾਗਾਂ (ਸੈਰੀਬ੍ਰਮ, ਸੈਰੀਬੇਲਮ, ਮੈਡੁਲਾ) ਦੇ ਕੰਮਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।",
         "Draw a labeled diagram of human brain. Elaborate on functions of cerebrum, cerebellum, and medulla oblongata.", ch6_pa),
        ("ਫੁੱਲ ਦੇ ਲੰਬਕਾਰੀ ਕੱਟ ਦਾ ਨਾਮਜ਼ਦ ਚਿੱਤਰ ਬਣਾਓ। ਪਰਾਗਣ ਅਤੇ ਨਿਸ਼ੇਚਨ ਵਿੱਚ ਅੰਤਰ ਸਪੱਸ਼ਟ ਕਰੋ ਅਤੇ ਬੀਜ ਨਿਰਮਾਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਸਮਝਾਓ।",
         "Draw labeled diagram of L.S. of a flower. Differentiate between pollination and fertilization, explaining post-fertilization changes leading to seed formation.", ch6_pa),
        ("ਮਨੁੱਖੀ ਮਾਦਾ ਪ੍ਰਜਣਨ ਪ੍ਰਣਾਲੀ ਦਾ ਨਾਮਜ਼ਦ ਚਿੱਤਰ ਬਣਾਓ। ਅੰਡਾਣੂ ਦੇ ਨਿਸ਼ੇਚਨ ਹੋਣ ਅਤੇ ਨਿਸ਼ੇਚਨ ਨਾ ਹੋਣ ਦੀ ਸੂਰਤ ਵਿੱਚ ਕੀ ਵਾਪਰਦਾ ਹੈ, ਸਪੱਸ਼ਟ ਕਰੋ।",
         "Draw labeled diagram of human female reproductive system. Explain what happens when egg is fertilized vs when fertilization does not occur (menstruation).", ch6_pa),
        ("ਮੈਂਡਲ ਦੇ ਦੋ-ਸੰਕਰ ਕਰਾਸ (Dihybrid cross) ਦੀ ਪਨੈਟ ਸਕੁਏਅਰ ਰਾਹੀਂ ਵਿਆਖਿਆ ਕਰੋ ਅਤੇ ਸੁਤੰਤਰ ਅਪਵਿਊਹਨ ਦੇ ਨਿਯਮ (Law of Independent Assortment) ਦਾ ਕਥਨ ਲਿਖੋ।",
         "Explain Mendel's dihybrid cross using Punnett square. State Law of Independent Assortment and derive phenotypic ratio 9:3:3:1.", ch6_pa),
        ("ਲੈਂਜ਼ ਸੂਤਰ 1/v - 1/u = 1/f ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ, 15 cm ਫੋਕਸ ਦੂਰੀ ਵਾਲੇ ਉੱਤਲ ਲੈਂਜ਼ ਦੇ ਸਾਹਮਣੇ 10 cm ਦੂਰੀ 'ਤੇ ਰੱਖੀ ਵਸਤੂ ਦੇ ਪ੍ਰਤੀਬਿੰਬ ਦੀ ਸਥਿਤੀ, ਪ੍ਰਕਿਰਤੀ ਅਤੇ ਵੱਡਦਰਸ਼ਨ (m) ਪਤਾ ਕਰੋ ਅਤੇ ਕਿਰਨ-ਚਿੱਤਰ ਬਣਾਓ।",
         "An object is placed at 10cm from convex lens of focal length 15cm. Calculate image distance, magnification and nature using lens formula, and draw ray diagram.", ch7_pa),
        ("ਮਨੁੱਖੀ ਅੱਖ ਦਾ ਸੁੰਦਰ ਨਾਮਜ਼ਦ ਚਿੱਤਰ ਬਣਾਓ। ਕਾਰਨੀਆ, ਆਇਰਿਸ, ਪੁਤਲੀ, ਨੇਤਰ ਲੈਂਜ਼, ਸਿਲਿਅਰੀ ਮਾਸਪੇਸ਼ੀਆਂ ਅਤੇ ਰੈਟੀਨਾ ਦੇ ਕਾਰਜਾਂ ਦਾ ਵਿਸਤ੍ਰਿਤ ਵਰਣਨ ਕਰੋ।",
         "Draw a neat, labeled diagram of human eye. Describe functions of cornea, iris, pupil, eye lens, ciliary muscles and retina.", ch7_pa),
        ("ਕਿਸੇ ਚਾਲਕ ਤਾਰ ਵਿੱਚ ਬਿਜਲਈ ਧਾਰਾ ਕਾਰਨ ਪੈਦਾ ਹੋਈ ਗਰਮੀ ਲਈ ਜੂਲ ਦੇ ਨਿਯਮ H = I²Rt ਦੀ ਵਿਉਂਤਪਤੀ ਕਰੋ। 220V 'ਤੇ 5A ਧਾਰਾ ਲੈਣ ਵਾਲੀ ਪ੍ਰੈੱਸ ਦੁਆਰਾ 30 ਸਕਿੰਟਾਂ ਵਿੱਚ ਪੈਦਾ ਹੋਈ ਗਰਮੀ ਪਤਾ ਕਰੋ।",
         "Derive Joule's law of heating H = I²Rt. An electric iron takes current of 5A from 220V source. Calculate heat developed in 30 seconds.", ch8_pa),
        ("ਇਲੈਕਟ੍ਰਿਕ ਮੋਟਰ ਦਾ ਸਿਧਾਂਤ, ਨਾਮਜ਼ਦ ਚਿੱਤਰ, ਬਣਤਰ ਅਤੇ ਕਾਰਜ-ਵਿਧੀ (ਫਲੇਮਿੰਗ ਦੇ ਖੱਬੇ ਹੱਥ ਦੇ ਨਿਯਮ ਸਹਿਤ) ਵਿਸਤਾਰ ਨਾਲ ਸਮਝਾਓ।",
         "State principle of electric motor. Draw its neat labeled diagram and explain its construction and working using Fleming's left-hand rule.", ch8_pa),
        ("ਇਲੈਕਟ੍ਰੋਮੈਗਨੈਟਿਕ ਇੰਡਕਸ਼ਨ ਕੀ ਹੈ? ਫੈਰਾਡੇ ਦੇ ਪ੍ਰਯੋਗ ਅਤੇ ਇਲੈਕਟ੍ਰਿਕ ਜਨਰੇਟਰ (AC Generator) ਦਾ ਸਿਧਾਂਤ, ਚਿੱਤਰ ਅਤੇ ਕਾਰਜ-ਵਿਧੀ ਸਮਝਾਓ।",
         "Explain electromagnetic induction. Describe principle, construction and working of an AC generator with a labeled diagram.", ch8_pa),
        ("ਘਰੇਲੂ ਬਿਜਲੀ ਸਰਕਟ ਦਾ ਇੱਕ ਯੋਜਨਾਬੱਧ ਰੇਖਾ-ਚਿੱਤਰ (Schematic diagram) ਬਣਾਓ ਜਿਸ ਵਿੱਚ ਲਾਈਵ, ਨਿਊਟਰਲ ਅਤੇ ਅਰਥ ਤਾਰਾਂ, ਮੀਟਰ, ਮੇਨ ਸਵਿੱਚ, ਫਿਊਜ਼ ਅਤੇ ਉਪਕਰਨ ਦਰਸਾਏ ਹੋਣ।",
         "Draw a schematic diagram of common domestic electric circuit showing live, neutral, earth wires, electric meter, distribution board, and appliance sockets.", ch8_pa)
    ]
    for q_pa, q_en, ch in la_specs:
        ans_pa = f"ਪੜਾਅ 1: ਸਿਧਾਂਤ, ਪਰਿਭਾਸ਼ਾ ਅਤੇ ਨਾਮਜ਼ਦ ਚਿੱਤਰ (2 ਅੰਕ)\nਪੜਾਅ 2: ਵਿਸਤ੍ਰਿਤ ਕਾਰਜ-ਵਿਧੀ / ਗਣਿਤਿਕ ਵਿਉਂਤਪਤੀ (2 ਅੰਕ)\nਪੜਾਅ 3: ਅੰਤਿਮ ਸਿੱਟਾ ਅਤੇ ਉਪਯੋਗ (1 ਅੰਕ)।"
        ans_en = f"Step 1: Scientific principle and neat labeled diagram (2 marks)\nStep 2: Detailed working mechanism / mathematical derivation (2 marks)\nStep 3: Final synthesis and practical applications (1 mark)."
        rubric = ["ਨਾਮਜ਼ਦ ਚਿੱਤਰ: 2 ਅੰਕ", "ਵਿਆਖਿਆ/ਵਿਉਂਤਪਤੀ: 2 ਅੰਕ", "ਸਿੱਟਾ/ਉਪਯੋਗ: 1 ਅੰਕ"]
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": ans_pa, "ans_en": ans_en,
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": rubric, "keyPoints": ["ਨਾਮਜ਼ਦ ਵਿਗਿਆਨਕ ਚਿੱਤਰ", "ਪੜਾਅਵਾਰ ਕਾਰਜ ਵਿਧੀ", "ਸਟੀਕ ਸਮੀਕਰਨਾਂ"]
        })

    return mcqs, subjectives
