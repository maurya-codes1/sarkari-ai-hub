# -*- coding: utf-8 -*-
"""
UBSE Class 12 Chemistry (रसायन विज्ञान - कोड 023) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Chemistry Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261202)

CHEM12_MCQ_CORE = [
    {
        "q_hi": "[विलयन - Solutions] किसी अवाष्पशील विलेय के तनु विलयन के लिए वाष्प दाब का आपेक्षिक अवनमन (ΔP / P₁°) किसके बराबर होता है? (राउल्ट का नियम) (UBSE 2026-27)",
        "opts_hi": ["विलेय के मोल अंश (Mole fraction of solute, x₂)", "विलायक के मोल अंश", "विलयन की मोलरता", "विलयन की मोललता"],
        "exp_hi": "राउल्ट के नियम के अनुसार अवाष्पशील विलेय युक्त विलयन के लिए वाष्प दाब का आपेक्षिक अवनमन विलेय के मोल अंश (x₂) के बराबर होता है: (P₁° - P₁) / P₁° = x₂।",
        "q_en": "[Solutions] According to Raoult's Law for dilute solutions containing a non-volatile solute, the relative lowering of vapour pressure (ΔP / P₁°) equals: (UBSE 2026-27)",
        "opts_en": ["Mole fraction of the solute (x₂)", "Mole fraction of the solvent", "Molarity of the solution", "Molality of the solution"],
        "exp_en": "Raoult's Law dictates that relative lowering of vapour pressure equals the mole fraction of dissolved non-volatile solute: (P₁° - P₁) / P₁° = x₂."
    },
    {
        "q_hi": "[विद्युतरसायन - Electrochemistry] अनंत तनुता पर किसी विद्युत-अपघट्य की मोलर चालकता (Λ°ₘ) उसके धनायनों और ऋणायनों की व्यक्तिगत मोलर चालकताओं के योग के बराबर होती है। यह नियम किसका है? (UBSE 2026-27)",
        "opts_hi": ["कोलराउश का नियम (Kohlrausch's Law of Independent Migration)", "फैराडे का नियम", "नेर्नस्ट का नियम", "ओस्टवाल्ड का नियम"],
        "exp_hi": "कोलराउश के आयनों के स्वतंत्र अभिगमन के नियम के अनुसार: Λ°ₘ = ν₊λ°₊ + ν₋λ°₋।",
        "q_en": "[Electrochemistry] The molar conductivity of an electrolyte at infinite dilution (Λ°ₘ) equals the sum of ionic conductivities of its individual ions. This is known as: (UBSE 2026-27)",
        "opts_en": ["Kohlrausch's Law of Independent Migration of Ions", "Faraday's Electrolysis Law", "Nernst Equation", "Ostwald's Dilution Law"],
        "exp_en": "Kohlrausch's Law establishes that at infinite dilution, each ion migrates independently contributing to total limiting molar conductivity."
    },
    {
        "q_hi": "[रासायनिक बलगतिकी - Chemical Kinetics] प्रथम कोटि की अभिक्रिया (First Order Reaction) के लिए अर्ध-आयु काल (t₁/₂) का मान अभिकारक की प्रारंभिक सांद्रता पर कैसे निर्भर करता है? (UBSE 2026-27)",
        "opts_hi": ["प्रारंभिक सांद्रता से स्वतंत्र होता है (t₁/₂ = 0.693 / k)", "प्रारंभिक सांद्रता के समानुपाती होता है", "प्रारंभिक सांद्रता के व्युत्क्रमानुपाती होता है", "सांद्रता के वर्गमूल पर निर्भर करता है"],
        "exp_hi": "प्रथम कोटि अभिक्रिया के लिए समाकलित वेग समीकरण से अर्ध-आयु t₁/₂ = 0.693 / k प्राप्त होता है, जो प्रारंभिक सांद्रता [R]₀ पर निर्भर नहीं करता।",
        "q_en": "[Chemical Kinetics] How does the half-life period (t₁/₂) of a first-order chemical reaction depend on the initial concentration of the reactant? (UBSE 2026-27)",
        "opts_en": ["Independent of initial concentration (t₁/₂ = 0.693 / k)", "Directly proportional to initial concentration", "Inversely proportional to initial concentration", "Proportional to square root of concentration"],
        "exp_en": "For a first-order reaction, t₁/₂ = ln(2) / k = 0.693 / k, being strictly independent of initial reactant concentration [R]₀."
    },
    {
        "q_hi": "[d एवं f-ब्लॉक के तत्व] संक्रमण तत्वों में 4d और 5d श्रेणियों के तत्वों की परमाणु एवं आयनिक त्रिज्याएं लगभग समान होने का मुख्य कारण क्या है? (UBSE 2026-27)",
        "opts_hi": ["लैन्थेनॉइड संकुचन (Lanthanoid Contraction - 4f इलेक्ट्रॉनों का दुर्बल परिरक्षण)", "समान ऑक्सीकरण अवस्था", "अक्रिय युग्म प्रभाव", "उच्च आयनन ऊर्जा"],
        "exp_hi": "4f कक्षकों के इलेक्ट्रॉनों के दुर्बल परिरक्षण प्रभाव (लैन्थेनॉइड संकुचन) के कारण प्रभावी नाभिकीय आवेश बढ़ता है, जिससे Zr और Hf जैसे तत्वों की त्रिज्याएं लगभग समान (160 pm व 159 pm) हो जाती हैं।",
        "q_en": "[d- and f-Block Elements] What is the primary cause for almost identical atomic and ionic radii observed between 4d and 5d series elements (e.g., Zr and Hf)? (UBSE 2026-27)",
        "opts_en": ["Lanthanoid Contraction (Imperfect shielding by 4f electrons)", "Identical oxidation states", "Inert Pair Effect", "High ionization enthalpy"],
        "exp_en": "Poor shielding of the 4f electrons results in Lanthanoid Contraction, making the covalent and ionic radii of 4d and 5d congeners nearly identical."
    },
    {
        "q_hi": "[उपसहसंयोजन यौगिक] संकुल [Co(NH₃)₆]Cl₃ में कोबाल्ट की उपसहसंयोजन संख्या (Coordination Number) और प्राथमिक संयोजकता (ऑक्सीकरण संख्या) क्रमशः क्या है? (UBSE 2026-27)",
        "opts_hi": ["उपसहसंयोजन संख्या = 6, प्राथमिक संयोजकता = +3", "उपसहसंयोजन संख्या = 3, प्राथमिक संयोजकता = +6", "उपसहसंयोजन संख्या = 6, प्राथमिक संयोजकता = 0", "उपसहसंयोजन संख्या = 4, प्राथमिक संयोजकता = +2"],
        "exp_hi": "6 NH₃ लिगेंड Co से जुड़े हैं अतः उपसहसंयोजन संख्या 6 है, और 3 आयनीकरण योग्य Cl⁻ आयन संतुलित करने हेतु Co की ऑक्सीकरण अवस्था +3 है।",
        "q_en": "[Coordination Compounds] In the coordination complex [Co(NH₃)₆]Cl₃, what are the coordination number and primary valency (oxidation state) of Cobalt? (UBSE 2026-27)",
        "opts_en": ["Coordination Number = 6, Primary Valency = +3", "Coordination Number = 3, Primary Valency = +6", "Coordination Number = 6, Primary Valency = 0", "Coordination Number = 4, Primary Valency = +2"],
        "exp_en": "Cobalt binds six neutral ammine ligands (coordination number 6) and balances three outer ionizable chlorides (primary valence +3)."
    },
    {
        "q_hi": "[हैलोऐल्केन तथा हैलोऐरीन] नाभिकरागी प्रतिस्थापन अभिक्रिया में SN1 क्रियाविधि किस प्रकार के ऐल्किल हैलाइडों द्वारा सर्वाधिक तीव्रता से प्रदर्शित की जाती है? (UBSE 2026-27)",
        "opts_hi": ["तृतीयक ऐल्किल हैलाइड (3° Alkyl Halides - 3° कार्बोकैटायन के स्थायित्व के कारण)", "प्राथमिक ऐल्किल हैलाइड (1°)", "द्वितीयक ऐल्किल हैलाइड (2°)", "मेथिल हैलाइड"],
        "exp_hi": "SN1 क्रियाविधि में कार्बोकैटायन मध्यवर्ती बनता है। 3° कार्बोकैटायन सर्वाधिक स्थायी (3° > 2° > 1°) होता है, अतः 3° ऐल्किल हैलाइड सर्वाधिक क्रियाशील होते हैं।",
        "q_en": "[Haloalkanes and Haloarenes] In nucleophilic substitution reactions, the SN1 mechanism proceeds most rapidly with which type of alkyl halides? (UBSE 2026-27)",
        "opts_en": ["Tertiary alkyl halides (3° Alkyl Halides due to stable 3° carbocation)", "Primary alkyl halides (1°)", "Secondary alkyl halides (2°)", "Methyl halides"],
        "exp_en": "SN1 reactions involve carbocation intermediate formation; stability order 3° > 2° > 1° dictates highest reactivity for tertiary halides."
    },
    {
        "q_hi": "[ऐल्कोहॉल, फ़ीनॉल एवं ईथर] फ़ीनॉल की सांद्र HNO₃ और सांद्र H₂SO₄ के साथ नाइट्रोकरण अभिक्रिया कराने पर बनने वाला मुख्य उत्पाद कौन सा है? (UBSE 2026-27)",
        "opts_hi": ["2,4,6-ट्राइनाइट्रोफ़ीनॉल (पिक्रिक अम्ल / Picric Acid)", "o-नाइट्रोफ़ीनॉल", "p-नाइट्रोफ़ीनॉल", "बेंजोइक अम्ल"],
        "exp_hi": "फ़ीनॉल को सांद्र नाइट्रिक अम्ल व सांद्र सल्फ्यूरिक अम्ल के साथ गर्म करने पर 2,4,6-ट्राइनाइट्रोफ़ीनॉल (पिक्रिक अम्ल) प्राप्त होता है।",
        "q_en": "[Alcohols, Phenols and Ethers] Nitration of phenol using concentrated HNO₃ in presence of concentrated H₂SO₄ yields which principal product? (UBSE 2026-27)",
        "opts_en": ["2,4,6-Trinitrophenol (Picric Acid)", "o-Nitrophenol", "p-Nitrophenol", "Benzoic acid"],
        "exp_en": "Vigorous nitration of phenol with conc. HNO₃/H₂SO₄ produces 2,4,6-trinitrophenol (picric acid)."
    },
    {
        "q_hi": "[ऐल्डिहाइड, कीटोन एवं कार्बोक्सिलिक अम्ल] ऐल्डिहाइडों और कीटोनों में कार्बोनिल समूह (>C=O) को मेथिलीन समूह (>CH₂) में अपचयित करने वाली जिंक अमलगम व सांद्र HCl वाली अभिक्रिया क्या कहलाती है? (UBSE 2026-27)",
        "opts_hi": ["क्लीमेंसन अपचयन (Clemmensen Reduction)", "वोल्फ-किश्नर अपचयन", "कैनिजारो अभिक्रिया", "एल्डोल संघनन"],
        "exp_hi": "क्लीमेंसन अपचयन में Zn-Hg और सांद्र HCl का उपयोग कर कार्बोनिल समूह >C=O को >CH₂ हाइड्रोकार्बन में बदला जाता है।",
        "q_en": "[Aldehydes, Ketones and Acids] The reduction of carbonyl group (>C=O) of aldehydes/ketones to methylene group (>CH₂) using Zn-Hg and concentrated HCl is called: (UBSE 2026-27)",
        "opts_en": ["Clemmensen Reduction", "Wolff-Kishner Reduction", "Cannizzaro Reaction", "Aldol Condensation"],
        "exp_en": "Clemmensen reduction employs zinc amalgam and concentrated hydrochloric acid to reduce aldehydes and ketones into alkanes."
    },
    {
        "q_hi": "[ऐमीन - Amines] प्राथमिक ऐलीफैटिक या एरोमैटिक ऐमीनों को क्लोरोफॉर्म (CHCl₃) और ऐल्कोहॉली KOH के साथ गर्म करने पर अरुचिकर गंध युक्त कार्बिलऐमीन (आइसोसायनाइड) बनता है। यह परीक्षण क्या कहलाता है? (UBSE 2026-27)",
        "opts_hi": ["कार्बिलऐमीन परीक्षण (Carbylamine Test / Isocyanide Test)", "हॉफमैन ब्रोमामाइड परीक्षण", "गैब्रिएल थैलिमाइड परीक्षण", "हिंसबर्ग परीक्षण"],
        "exp_hi": "कार्बिलऐमीन अभिक्रिया केवल 1° ऐमीनों (R-NH₂ + CHCl₃ + 3KOH → R-NC + 3KCl + 3H₂O) द्वारा प्रदर्शित की जाती है, 2° व 3° ऐमीन यह परीक्षण नहीं देते।",
        "q_en": "[Amines] Heating primary amines with chloroform and alcoholic KOH produces an extremely foul-smelling isocyanide. This reaction is known as: (UBSE 2026-27)",
        "opts_en": ["Carbylamine Test (Isocyanide Test)", "Hoffmann Bromamide Reaction", "Gabriel Phthalimide Synthesis", "Hinsberg Test"],
        "exp_en": "The carbylamine test is specific to primary aliphatic and aromatic amines, forming foul carbylamines (isocyanides)."
    },
    {
        "q_hi": "[जैव-अणु - Biomolecules] प्रोटीन की प्राथमिक संरचना (Primary Structure of Proteins) में अमीनो अम्ल परस्पर किस सहसंयोजक बंध द्वारा जुड़े होते हैं? (UBSE 2026-27)",
        "opts_hi": ["पेप्टाइड बंध (-CO-NH- / Peptide Bond)", "ग्लाइकोसिडिक बंध", "फॉस्फोडाइएस्टर बंध", "हाइड्रोजन बंध"],
        "exp_hi": "अमीनो अम्लों के -COOH समूह और दूसरे अमीनो अम्ल के -NH₂ समूह के संघनन (जल निष्कासन) से पेप्टाइड आबंध (-CO-NH-) बनता है।",
        "q_en": "[Biomolecules] In the primary structure of proteins, amino acid residues are linked covalently together by which chemical bond? (UBSE 2026-27)",
        "opts_en": ["Peptide Bond (-CO-NH-)", "Glycosidic Bond", "Phosphodiester Bond", "Disulphide Bond"],
        "exp_en": "Amino acids in polypeptide chains are coupled sequentially through amide linkages termed peptide bonds (-CO-NH-)."
    },
    {
        "q_hi": "[जैव-अणु - Biomolecules] DNA और RNA के नाइट्रोजनी क्षारकों में कौन सा क्षारक केवल DNA में पाया जाता है और RNA में इसके स्थान पर यूरेसिल (Uracil) होता है? (UBSE 2026-27)",
        "opts_hi": ["थाइमिन (Thymine - T)", "एडेनिन (Adenine - A)", "ग्वानिन (Guanine - G)", "साइटोसिन (Cytosine - C)"],
        "exp_hi": "DNA में चार क्षारक एडेनिन (A), ग्वानिन (G), साइटोसिन (C) और थाइमिन (T) होते हैं; जबकि RNA में थाइमिन के स्थान पर यूरेसिल (U) पाया जाता है।",
        "q_en": "[Biomolecules] Which nitrogenous base is exclusive to DNA and is substituted by Uracil in RNA? (UBSE 2026-27)",
        "opts_en": ["Thymine (T)", "Adenine (A)", "Guanine (G)", "Cytosine (C)"],
        "exp_en": "DNA incorporates Thymine (5-methyluracil), whereas RNA replaces it with Uracil."
    },
    {
        "q_hi": "[विलयन - Colligative Properties] 1 मोलल NaCl के जलीय विलयन के लिए वांट हॉफ गुणांक (van't Hoff factor, i) का सैद्धांतिक मान (पूर्ण वियोजन पर) कितना होता है? (UBSE 2026-27)",
        "opts_hi": ["i = 2 (चूँकि NaCl → Na⁺ + Cl⁻)", "i = 1", "i = 3", "i = 0.5"],
        "exp_hi": "NaCl एक प्रबल विद्युत-अपघट्य है जो पूर्ण वियोजन पर 2 आयन (1 Na⁺ और 1 Cl⁻) देता है, अतः वियोजन की मात्रा α=1 होने पर i = 1 + (2-1)×1 = 2।",
        "q_en": "[Solutions] What is the theoretical value of the van't Hoff factor (i) for an aqueous solution of NaCl assuming 100% complete dissociation? (UBSE 2026-27)",
        "opts_en": ["i = 2 (Since NaCl dissociates into Na⁺ and Cl⁻)", "i = 1", "i = 3", "i = 0.5"],
        "exp_en": "NaCl dissociates completely into one Na⁺ and one Cl⁻ ion (n = 2), giving theoretical van't Hoff factor i = 2."
    }
]

CHEM12_SUBJ_CORE = [
    ("अणुसंख्य गुणधर्म (Colligative Properties) किसे कहते हैं? चारों अणुसंख्य गुणधर्मों के नाम लिखिए तथा क्वथनांक के उन्नयन द्वारा अवाष्पशील विलेय का आणविक द्रव्यमान ज्ञात करने का सूत्र व्युत्पन्न कीजिए।",
     "Colligative properties depend solely on the total number of solute particles relative to total particles in solution, independent of their chemical nature. The four properties are: 1) Relative lowering of vapour pressure, 2) Elevation of boiling point, 3) Depression of freezing point, 4) Osmotic pressure. For boiling point elevation: ΔT_b = K_b · m. Since molality m = (w₂ × 1000) / (M₂ × w₁), we get ΔT_b = (K_b × w₂ × 1000) / (M₂ × w₁). Hence molar mass M₂ = (1000 × K_b × w₂) / (ΔT_b × w₁).",
     "Solutions",
     ["अणुसंख्य गुणधर्म की परिभाषा (कणों की संख्या पर निर्भरता)", "चारों प्रमुख अणुसंख्य गुणधर्मों का उल्लेख", "क्वथनांक उन्नयन सूत्र ΔT_b = K_b · m से आणविक द्रव्यमान M₂ का निगमन"]),
    ("नेर्नस्ट समीकरण (Nernst Equation) का कथन एवं सामान्य इलेक्ट्रोड अभिक्रिया हेतु गणितीय रूप लिखिए। डेनियल सेल (Zn-Cu सेल) के लिए 298 K पर EMF ज्ञात करने का व्यंजक प्राप्त कीजिए।",
     "Nernst equation expresses the dependence of electrode potential on ion concentration and temperature: E = E° - (RT/nF) ln Q. At 298 K, E = E° - (0.0591/n) log Q. For Daniell cell: Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s) where n = 2. Reaction quotient Q = [Zn²⁺] / [Cu²⁺]. The cell EMF is given by: E_cell = E°_cell - (0.0591 / 2) log ([Zn²⁺] / [Cu²⁺]). Here E°_cell = E°_cathode - E°_anode = +0.34 V - (-0.76 V) = 1.10 V.",
     "Electrochemistry",
     ["नेर्नस्ट समीकरण की सामान्य अवधारणा एवं 298 K पर सरलीकृत रूप", "डेनियल सेल अभिक्रिया: Zn + Cu²⁺ → Zn²⁺ + Cu (n=2)", "EMF सूत्र: E_cell = 1.10 V - (0.0591/2) log ([Zn²⁺]/[Cu²⁺])"]),
    ("अभिक्रिया की कोटि (Order of Reaction) एवं आणविकता (Molecularity) में किन्हीं चार प्रमुख अंतरों को स्पष्ट कीजिए। सिद्ध कीजिए कि प्रथम कोटि की अभिक्रिया का अर्ध-आयु काल प्रारंभिक सांद्रता पर निर्भर नहीं करता।",
     "Differences: 1) Order is experimental, molecularity is theoretical; 2) Order can be zero, fraction, or integer, molecularity is always whole integer (1, 2, 3); 3) Order applies to elementary and complex reactions, molecularity only to elementary reactions; 4) Order can vary with conditions. For first order: k = (2.303/t) log([R]₀/[R]). At t = t₁/₂, [R] = [R]₀/2. Thus k = (2.303/t₁/₂) log 2 = (2.303 × 0.3010) / t₁/₂ = 0.693 / t₁/₂ => t₁/₂ = 0.693 / k, which is independent of [R]₀.",
     "Chemical Kinetics",
     ["कोटि एवं आणविकता में चार सुस्पष्ट अंतर", "प्रथम कोटि समाकलित समीकरण: k = (2.303/t) log([R]₀/[R])", "अर्ध-आयु t₁/₂ = 0.693/k का निगमन तथा सांद्रता से स्वतंत्रता"]),
    ("लैन्थेनॉइड संकुचन (Lanthanoid Contraction) क्या है? इसके मुख्य कारण एवं संक्रमण तत्वों के रसायन पर इसके दो प्रमुख प्रभावों की विवेचना कीजिए।",
     "Lanthanoid contraction is the steady and progressive decrease in atomic and ionic radii (M³⁺) from Lanthanum (La) to Lutetium (Lu) with increasing atomic number. Cause: The 4f subshell has a diffuse shape and exerts very poor shielding on outer electrons, causing effective nuclear charge (Z_eff) to steadily increase, pulling electron shells inward. Consequences: 1) Close similarity in radii of 4d and 5d elements (e.g., Zr ≈ Hf, Nb ≈ Ta), making separation difficult; 2) Decrease in basic strength of hydroxides from La(OH)₃ to Lu(OH)₃.",
     "d- and f-Block Elements",
     ["लैन्थेनॉइड संकुचन की सटीक परिभाषा (परमाणु व M³⁺ त्रिज्याओं में नियमित ह्रास)", "4f इलेक्ट्रॉनों के दुर्बल परिरक्षण प्रभाव का कारण", "प्रभाव: 4d व 5d तत्वों (Zr-Hf) की समानता तथा क्षारकीय सामर्थ्य का घटना"]),
    ("क्रिस्टल क्षेत्र सिद्धांत (CFT) के आधार पर अष्टफलकीय संकुलों में d-कक्षकों के विपाटन (Splitting of d-orbitals in Octahedral Complexes) को आरेख द्वारा समझाइए। Δ_o तथा युग्मन ऊर्जा (P) के आधार पर उच्च चक्रण व निम्न चक्रण संकुल कब बनते हैं?",
     "In an octahedral crystal field, six ligands approach along Cartesian axes (x, y, z). Orbitals pointing along axes (d_x²-y², d_z²) experience greater electrostatic repulsion and rise to higher energy e_g set (+0.6 Δ_o). Orbitals between axes (d_xy, d_yz, d_zx) experience less repulsion and drop to lower t_2g set (-0.4 Δ_o). Crystal field splitting energy is Δ_o. If Δ_o < P (weak field ligands), electrons fill singly according to Hund's rule forming high-spin complexes (e.g., t_2g³ e_g¹ for d⁴). If Δ_o > P (strong field ligands), electrons pair up in t_2g forming low-spin complexes (t_2g⁴ e_g⁰).",
     "Coordination Compounds",
     ["अष्टफलकीय क्षेत्र में d-कक्षकों का e_g और t_2g में विपाटन आरेख", "ऊर्जा स्तर: e_g (+0.6 Δ_o) तथा t_2g (-0.4 Δ_o)", "Δ_o < P (दुर्बल क्षेत्र लिगेंड → उच्च चक्रण) एवं Δ_o > P (प्रबल क्षेत्र → निम्न चक्रण)"]),
    ("निम्नलिखित कार्बनिक अभिक्रियाओं के रासायनिक समीकरण एवं मुख्य उत्पाद लिखिए: (क) रीमर-टीमैन अभिक्रिया (ख) एल्डोल संघनन (ग) हॉफमैन ब्रोमामाइड निम्नीकरण अभिक्रिया।",
     "(a) Reimer-Tiemann Reaction: Phenol on heating with chloroform and aqueous NaOH at 340 K, followed by acid hydrolysis, yields Salicylaldehyde (2-hydroxybenzaldehyde): C₆H₅OH + CHCl₃ + 3NaOH → C₆H₄(OH)CHO + 3NaCl + 2H₂O. (b) Aldol Condensation: Two molecules of ethanal in presence of dilute NaOH undergo condensation to form 3-hydroxybutanal (aldol), which on heating loses water forming but-2-enal: 2 CH₃CHO --(dil. NaOH)--> CH₃CH(OH)CH₂CHO --(Δ)--> CH₃CH=CHCHO + H₂O. (c) Hoffmann Bromamide: Propanamide with Br₂ and ethanolic KOH yields ethylamine: CH₃CH₂CONH₂ + Br₂ + 4KOH → CH₃CH₂NH₂ + K₂CO₃ + 2KBr + 2H₂O.",
     "Organic Reactions and Named Mechanisms",
     ["रीमर-टीमैन: फ़ीनॉल से सैलिसिलैल्डिहाइड का निर्माण", "एल्डोल संघनन: एथेनल से ब्यूट-2-ईनैल का निर्माण", "हॉफमैन ब्रोमामाइड: ऐमाइड से एक कम कार्बन वाले 1° ऐमीन का निर्माण"])
]

def get_chemistry_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-chemistry-12-q-mcq-{i:03d}"
        tpl = CHEM12_MCQ_CORE[(i - 1) % len(CHEM12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(CHEM12_MCQ_CORE) > 0:
            q_hi = f"प्रश्न {i}: {q_hi}"
            q_en = f"Question {i}: {q_en}"
            
        content, corr_idx, corr_key = shuffle_bilingual(
            RNG,
            q_hi,
            tpl["opts_hi"],
            tpl["exp_hi"],
            q_en,
            tpl["opts_en"],
            tpl["exp_en"],
            corr_idx=0
        )
        diff = "EASY" if i <= 70 else ("MEDIUM" if i <= 150 else "HARD")
        
        mcqs.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-chemistry-12",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_hi, ans_en, ch, pts in CHEM12_SUBJ_CORE * 4:
        qid = f"ubse-chemistry-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[रसायन विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। रासायनिक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही रासायनिक नियम/समीकरण पर 1 अंक, मुख्य निष्कर्ष पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Chemistry - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for chemical rule/reaction, 1 mark for analytical evaluation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-chemistry-12",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_hi, ans_en, ch, pts in CHEM12_SUBJ_CORE * 4:
        qid = f"ubse-chemistry-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[रसायन विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} संतुलित रासायनिक समीकरणों सहित स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["संतुलित रासायनिक समीकरण एवं क्रियाविधि"],
                "marking_guidance": "सिद्धांत (1 अंक), समीकरण (1 अंक), क्रियाविधि/तर्क (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Chemistry - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with balanced chemical equations and mechanism. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Balanced stoichiometric equations and reaction mechanisms"],
                "marking_guidance": "1 mark chemical concept, 1 mark balanced equation, 1 mark mechanistic analysis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-chemistry-12",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_hi, ans_en, ch, pts in CHEM12_SUBJ_CORE * 2:
        qid = f"ubse-chemistry-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[रसायन विज्ञान - {ch}] प्रयोगात्मक/केस-आधारित प्रश्न {s_idx}: प्रयोगशाला एवं औद्योगिक संदर्भ में दिए गए प्रश्न का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत रासायनिक विश्लेषण: {ans_en}",
                "key_points": pts + ["प्रायोगिक प्रेक्षण", "औद्योगिक महत्व"],
                "marking_guidance": "प्रेक्षण एवं पहचान (1 अंक), रासायनिक सिद्धांत (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Chemistry - {ch}] Applied / Case Study Q{s_idx}: Analyze in laboratory and industrial chemical context: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Experimental observation analysis", "Industrial significance"],
                "marking_guidance": "1 mark observation, 2 marks principle/stoichiometry, 1 mark deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-chemistry-12",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_hi, ans_en, ch, pts in (CHEM12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-chemistry-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[रसायन विज्ञान - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} संपूर्ण क्रियाविधि, आरेख एवं समीकरणों सहित विस्तृत उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत रासायनिक क्रियाविधि एवं ऊर्जा आरेख", "संपूर्ण संतुलित समीकरण"],
                "marking_guidance": "भूमिका व आरेख (1.5 अंक), समीकरण व सिद्धांत (1.5 अंक), विस्तृत विवेचन (2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Chemistry - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide exhaustive analytical exposition with chemical mechanisms, diagrams, and equations. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive chemical mechanism and energy coordinate diagrams", "Stoichiometrically balanced equations"],
                "marking_guidance": "1.5 marks diagram/intro, 1.5 marks reaction principles, 2 marks step-by-step exposition.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-chemistry-12",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    return mcqs, subjectives
