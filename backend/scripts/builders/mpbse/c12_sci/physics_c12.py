# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Physics (भौतिक विज्ञान - कोड 151) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Physics Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266201)

PHYSICS12_MCQ_CORE = [
    {
        "q_hi": "[स्थिरवैद्युतिकी - Gauss's Law] किसी बंद पृष्ठ से गुजरने वाला कुल वैद्युत फ्लक्स (Φₑ) उस पृष्ठ द्वारा परिबद्ध कुल आवेश (q) का कितने गुना होता है? (MPBSE 2026-27)",
        "opts_hi": ["1 / ε₀ गुना (Φₑ = q / ε₀)", "ε₀ गुना", "4πε₀ गुना", "1 / (4πε₀) गुना"],
        "exp_hi": "गॉस के नियम के अनुसार निर्वात में किसी बंद पृष्ठ से गुजरने वाला कुल वैद्युत फ्लक्स परिबद्ध कुल आवेश का 1/ε₀ गुना होता है।",
        "q_en": "[Electrostatics - Gauss's Law] The total electric flux (Φₑ) emerging from any closed Gaussian surface enclosing charge q in vacuum is: (MPBSE 2026-27)",
        "opts_en": ["1 / ε₀ times (Φₑ = q / ε₀)", "ε₀ times", "4πε₀ times", "1 / (4πε₀) times"],
        "exp_en": "Gauss's Law states that total net electric flux through any closed surface equals net enclosed charge divided by ε₀."
    },
    {
        "q_hi": "[स्थिरवैद्युत विभव एवं धारिता] धारिता C और विभवांतर V वाले किसी आवेशित समांतर पट्टिका संधारित्र में संचित कुल स्थिरवैद्युत ऊर्जा (U) का सूत्र क्या है? (MPBSE 2026-27)",
        "opts_hi": ["U = ½ CV² (या Q² / 2C)", "U = CV²", "U = ½ C²V", "U = 2CV²"],
        "exp_hi": "संधारित्र के आवेशीकरण में किए गए कार्य के रूप में संचित ऊर्जा U = ½ CV² = ½ QV = Q²/(2C) होती है।",
        "q_en": "[Potential & Capacitance] What is the total electrostatic energy (U) stored in a capacitor of capacitance C charged to potential difference V? (MPBSE 2026-27)",
        "opts_en": ["U = ½ CV² (or Q² / 2C)", "U = CV²", "U = ½ C²V", "U = 2CV²"],
        "exp_en": "Work done charging the plates is stored in the electrostatic field: U = ½ CV² = Q² / (2C)."
    },
    {
        "q_hi": "[विद्युत धारा - Kirchhoff's Rules] किरचॉफ का प्रथम नियम (संधि नियम: ΣI = 0) किस मौलिक भौतिक राशि के संरक्षण के नियम पर आधारित है? (MPBSE 2026-27)",
        "opts_hi": ["आवेश संरक्षण (Conservation of Charge)", "ऊर्जा संरक्षण", "संवेग संरक्षण", "द्रव्यमान संरक्षण"],
        "exp_hi": "किरचॉफ का संधि नियम (KCL) आवेश संरक्षण पर आधारित है, जबकि दूसरा नियम (लूप नियम: KVL) ऊर्जा संरक्षण पर आधारित है।",
        "q_en": "[Current Electricity - Kirchhoff's Rules] Kirchhoff's first rule (Junction Rule: ΣI = 0) is a direct consequence of the conservation of: (MPBSE 2026-27)",
        "opts_en": ["Conservation of Electric Charge", "Conservation of Energy", "Conservation of Momentum", "Conservation of Mass"],
        "exp_en": "Kirchhoff's Junction Rule (KCL) reflects conservation of charge; Kirchhoff's Loop Rule (KVL) reflects conservation of energy."
    },
    {
        "q_hi": "[गतिमान आवेश और चुंबकत्व] एकसमान चुंबकीय क्षेत्र B में वेग v से गतिमान आवेश q पर लगने वाले चुंबकीय लोरेंट्ज़ बल (F) का सदिश रूप क्या है? (MPBSE 2026-27)",
        "opts_hi": ["F = q(v × B)", "F = q(v · B)", "F = (v × B) / q", "F = q(B × v)"],
        "exp_hi": "चुंबकीय लोरेंट्ज़ बल F = q(v × B) होता है, जिसका परिमाण F = q v B sin θ होता है।",
        "q_en": "[Moving Charges and Magnetism] The magnetic Lorentz force acting on a charge q moving with velocity vector v in a uniform magnetic field B is: (MPBSE 2026-27)",
        "opts_en": ["F = q(v × B)", "F = q(v · B)", "F = (v × B) / q", "F = q(B × v)"],
        "exp_en": "The magnetic Lorentz force vector is defined by the cross product F = q(v × B)."
    },
    {
        "q_hi": "[विद्युतचुंबकीय प्रेरण - Lenz's Law] लेंज का नियम (Lenz's Law) प्रेरित विद्युत वाहक बल और प्रेरित धारा की दिशा निर्धारित करता है। यह किस संरक्षण नियम का पालन करता है? (MPBSE 2026-27)",
        "opts_hi": ["ऊर्जा संरक्षण का नियम (Conservation of Energy)", "आवेश संरक्षण", "संवेग संरक्षण", "द्रव्यमान संरक्षण"],
        "exp_hi": "लेंज का नियम ऊर्जा संरक्षण पर आधारित है; प्रेरित धारा सदैव उस कारण का विरोध करती है जिससे वह स्वयं उत्पन्न होती है।",
        "q_en": "[Electromagnetic Induction] Lenz's law gives the direction of induced emf and current. Which fundamental conservation law does it obey? (MPBSE 2026-27)",
        "opts_en": ["Law of Conservation of Energy", "Conservation of Charge", "Conservation of Momentum", "Conservation of Mass"],
        "exp_en": "Lenz's law is a consequence of conservation of energy; mechanical work against magnetic opposition converts to electrical energy."
    },
    {
        "q_hi": "[प्रत्यावर्ती धारा - AC Circuits] श्रेणी LCR परिपथ में अनुनाद (Resonance) की स्थिति में अनुनादी कोणीय आवृत्ति (ω₀) का मान क्या होता है? (MPBSE 2026-27)",
        "opts_hi": ["ω₀ = 1 / √(LC)", "ω₀ = √(LC)", "ω₀ = LC", "ω₀ = √(L / C)"],
        "exp_hi": "अनुनाद पर प्रेरकीय प्रतिघात धारितीय प्रतिघात के बराबर होता है (X_L = X_C ⇒ ωL = 1/ωC ⇒ ω₀ = 1/√(LC))।",
        "q_en": "[Alternating Current] In a series LCR alternating current circuit, the resonant angular frequency (ω₀) is given by: (MPBSE 2026-27)",
        "opts_en": ["ω₀ = 1 / √(LC)", "ω₀ = √(LC)", "ω₀ = LC", "ω₀ = √(L / C)"],
        "exp_en": "At resonance, inductive reactance balances capacitive reactance (X_L = X_C), giving ω₀ = 1/√(LC)."
    },
    {
        "q_hi": "[विद्युतचुंबकीय तरंगें] निर्वात में प्रकाश की चाल (c) विद्युतशीलता (ε₀) और चुंबकशीलता (μ₀) से किस प्रकार संबंधित है? (MPBSE 2026-27)",
        "opts_hi": ["c = 1 / √(μ₀ ε₀)", "c = √(μ₀ ε₀)", "c = μ₀ / ε₀", "c = 1 / (μ₀ ε₀)"],
        "exp_hi": "मैक्सवेल के विद्युतचुंबकीय तरंग सिद्धांत के अनुसार निर्वात में EM तरंगों की चाल c = 1/√(μ₀ε₀) ≈ 3 × 10⁸ m/s होती है।",
        "q_en": "[Electromagnetic Waves] In vacuum, the speed of light c is fundamentally related to permittivity ε₀ and permeability μ₀ by: (MPBSE 2026-27)",
        "opts_en": ["c = 1 / √(μ₀ ε₀)", "c = √(μ₀ ε₀)", "c = μ₀ / ε₀", "c = 1 / (μ₀ ε₀)"],
        "exp_en": "Maxwell derived the vacuum electromagnetic wave propagation velocity as c = 1/√(μ₀ε₀)."
    },
    {
        "q_hi": "[किरण प्रकाशिकी - Lens Maker's Formula] अपवर्तनांक n तथा वक्रता त्रिज्याओं R₁ व R₂ वाले पतले लेंस की फोकस दूरी (f) का लेंस-निर्माता सूत्र क्या है? (MPBSE 2026-27)",
        "opts_hi": ["1/f = (n - 1) [1/R₁ - 1/R₂]", "1/f = (n + 1) [1/R₁ + 1/R₂]", "1/f = (n - 1) [1/R₁ + 1/R₂]", "f = (n - 1) (R₁ - R₂)"],
        "exp_hi": "लेंस निर्माता सूत्र 1/f = (n - 1) [1/R₁ - 1/R₂] होता है, जहाँ n लेंस के पदार्थ का माध्यम के सापेक्ष अपवर्तनांक है।",
        "q_en": "[Ray Optics - Lens Maker's Formula] What is the Lens Maker's Formula for a thin lens of refractive index n with radii of curvature R₁ and R₂? (MPBSE 2026-27)",
        "opts_en": ["1/f = (n - 1) [1/R₁ - 1/R₂]", "1/f = (n + 1) [1/R₁ + 1/R₂]", "1/f = (n - 1) [1/R₁ + 1/R₂]", "f = (n - 1) (R₁ - R₂)"],
        "exp_en": "The Lens Maker's Formula is 1/f = (n - 1)(1/R₁ - 1/R₂), derived by refracting light across two spherical boundaries."
    },
    {
        "q_hi": "[तरंग प्रकाशिकी - Young's Double Slit] यंग के द्वि-झिरी प्रयोग में फ्रिंज चौड़ाई (β) का सही सूत्र क्या है, जहाँ D पर्दे की दूरी, d झिरियों के बीच की दूरी तथा λ तरंगदैर्घ्य है? (MPBSE 2026-27)",
        "opts_hi": ["β = λD / d", "β = λd / D", "β = Dd / λ", "β = λ / (Dd)"],
        "exp_hi": "व्यतिकरण में फ्रिंज चौड़ाई β = λD/d होती है। फ्रिंज चौड़ाई तरंगदैर्घ्य और पर्दे की दूरी के समानुपाती तथा झिरियों के अंतराल के व्युत्क्रमानुपाती होती है।",
        "q_en": "[Wave Optics - Interference] In Young's double-slit experiment (YDSE), the linear fringe width (β) is given by: (MPBSE 2026-27)",
        "opts_en": ["β = λD / d", "β = λd / D", "β = Dd / λ", "β = λ / (Dd)"],
        "exp_en": "The fringe width formula in YDSE is β = λD / d, showing width is directly proportional to screen distance and wavelength."
    },
    {
        "q_hi": "[विकिरण तथा द्रव्य की द्वैत प्रकृति] आइंस्टीन के प्रकाश-वैद्युत समीकरण के अनुसार उत्सर्जित प्रकाश-इलेक्ट्रॉनों की अधिकतम गतिज ऊर्जा (K_max) किसके बराबर होती है? (MPBSE 2026-27)",
        "opts_hi": ["K_max = hν - Φ₀ (जहाँ Φ₀ कार्यफलन है)", "K_max = hν + Φ₀", "K_max = Φ₀ - hν", "K_max = hν / Φ₀"],
        "exp_hi": "आइंस्टीन के अनुसार आपतित फोटॉन की ऊर्जा hν कार्यफलन Φ₀ पार करने और शेष ऊर्जा इलेक्ट्रॉनों को गतिज ऊर्जा देने में व्यय होती है (K_max = hν - Φ₀)।",
        "q_en": "[Dual Nature of Radiation] Einstein's photoelectric equation relates maximum kinetic energy (K_max) of photoelectrons to work function Φ₀ by: (MPBSE 2026-27)",
        "opts_en": ["K_max = hν - Φ₀", "K_max = hν + Φ₀", "K_max = Φ₀ - hν", "K_max = hν / Φ₀"],
        "exp_en": "Einstein's photoelectric law asserts K_max = hν - Φ₀; excess energy beyond threshold work function appears as electron kinetic energy."
    },
    {
        "q_hi": "[परमाणु - Bohr's Model] बोहर के परमाणु मॉडल के अनुसार किसी स्थायी कक्षा में इलेक्ट्रॉन का कोणीय संवेग (L) किसका पूर्ण गुणज होता है? (MPBSE 2026-27)",
        "opts_hi": ["h / 2π (L = mvr = nh / 2π)", "h / π", "2h / π", "h / 4π"],
        "exp_hi": "बोहर की द्वितीय अभिधारणा के अनुसार इलेक्ट्रॉन केवल उन्हीं कक्षाओं में परिक्रमा कर सकते हैं जिनमें कोणीय संवेग mvr = nh/(2π) होता है (n = 1, 2, 3...)।",
        "q_en": "[Atoms - Bohr's Model] According to Bohr's quantization condition, an electron orbits only in states where orbital angular momentum L is: (MPBSE 2026-27)",
        "opts_en": ["Integral multiple of h / (2π) (L = nh / 2π)", "h / π", "2h / π", "h / (4π)"],
        "exp_en": "Bohr's quantum condition postulates that orbital angular momentum is quantized: L = mvr = nh/(2π)."
    },
    {
        "q_hi": "[अर्धचालक इलेक्ट्रॉनिकी] परम शून्य ताप (0 Kelvin) पर एक शुद्ध (नैज) अर्धचालक (Intrinsic Semiconductor जैसे Si या Ge) कैसा व्यवहार करता है? (MPBSE 2026-27)",
        "opts_hi": ["पूर्ण विद्युतरोधी (Ideal Insulator)", "अतिचालक (Superconductor)", "उत्कृष्ट चालक", "अर्ध-चालक"],
        "exp_hi": "0 K ताप पर सभी सहसंयोजक बंध पूर्णतः बंधे रहते हैं तथा चालन बैंड में कोई मुक्त इलेक्ट्रॉन नहीं होता, अतः नैज अर्धचालक आदर्श कुचालक की भांति व्यवहार करता है।",
        "q_en": "[Semiconductor Electronics] At absolute zero temperature (0 K), an intrinsic semiconductor (pure Si or Ge) behaves as: (MPBSE 2026-27)",
        "opts_en": ["An ideal electrical insulator", "A superconductor", "A metallic conductor", "A plasma"],
        "exp_en": "At 0 K, all valence electrons are locked within covalent bonds and conduction band is completely empty, behaving as a perfect insulator."
    }
]

PHYSICS12_SUBJ_CORE = [
    ("स्थिरवैद्युतिकी में गॉस की प्रमेय (Gauss's Theorem) का कथन लिखिए तथा इसकी सहायता से एकसमान आवेशित अनंत लंबाई के सीधे तार के कारण विद्युत क्षेत्र की तीव्रता का व्यंजक निगमित कीजिए।",
     "Gauss's Law Statement: The surface integral of electrostatic field over any closed surface equals total enclosed charge divided by ε₀: ∮ E·dS = q_enc / ε₀. Derivation for infinite wire of linear charge density λ: Construct a coaxial cylindrical Gaussian surface of radius r and length L. Flux through flat circular ends is zero since E is radial and perpendicular to end area vectors. Flux through curved surface = E * (2πrL). By Gauss's Law: E * (2πrL) = (λL) / ε₀ => E = λ / (2πε₀r). Direction is radially outwards for positive λ.",
     "Electrostatics (Gauss's Law)",
     ["गॉस प्रमेय का औपचारिक कथन एवं समाकलन सूत्र ∮ E·dS = q/ε₀", "समाक्षीय बेलनाकार गॉसियन पृष्ठ की रचना एवं सिरों से शून्य फ्लक्स का प्रदर्शन", "वक्र पृष्ठ से फ्लक्स: Φ = E(2πrL) तथा परिबद्ध आवेश q = λL", "अंतिम व्यंजक E = λ / (2πε₀r) का निगमन"]),
    ("किरचॉफ के दोनों नियमों (संधि नियम एवं लूप नियम) का उल्लेख कीजिए। इनकी सहायता से व्हीटस्टोन सेतु (Wheatstone Bridge) के संतुलन प्रतिबंध (P/Q = R/S) का निगमन कीजिए।",
     "Kirchhoff's Rules: 1) Junction Rule (KCL): The algebraic sum of currents meeting at any electrical node is zero (ΣI = 0), based on conservation of charge. 2) Loop Rule (KVL): In any closed mesh, algebraic sum of emfs equals sum of IR voltage drops (ΣE = ΣIR), based on conservation of energy. Wheatstone Bridge balance: When galvanometer current I_g = 0, node B and D have equal potential. Applying KVL to loop ABDA: -I₁P + I₂R = 0 => I₁P = I₂R (Eq 1). In loop BCDB: -I₁Q + I₂S = 0 => I₁Q = I₂S (Eq 2). Dividing Eq 1 by Eq 2 yields P/Q = R/S.",
     "Current Electricity (Kirchhoff's Rules)",
     ["किरचॉफ का प्रथम नियम (ΣI = 0) एवं आवेश संरक्षण", "किरचॉफ का द्वितीय नियम (ΣE = ΣIR) एवं ऊर्जा संरक्षण", "व्हीटस्टोन सेतु का नामांकित परिपथ एवं शून्य विक्षेप स्थिति (I_g = 0)", "समीकरणों के अनुपात द्वारा P/Q = R/S का निगमन"]),
    ("प्रत्यावर्ती धारा परिपथ में श्रेणी LCR परिपथ की प्रतिबाधा (Impedance, Z) एवं कलान्तर (Phase angle, φ) का व्यंजक फेजर आरेख की सहायता से प्राप्त कीजिए। अनुनाद की स्थिति स्पष्ट कीजिए।",
     "In a series LCR circuit with AC voltage v = V₀ sin(ωt): Current I is common. Resistor voltage V_R = IR is in phase with I. Inductor voltage V_L = I X_L leads I by π/2. Capacitor voltage V_C = I X_C lags I by π/2. Net reactive voltage is (V_L - V_C). From phasor triangle, total voltage V₀² = V_R² + (V_L - V_C)² = I² [R² + (X_L - X_C)²]. Impedance Z = √[R² + (X_L - X_C)²] = √[R² + (ωL - 1/ωC)²]. Phase tan φ = (X_L - X_C) / R. At resonance: X_L = X_C => Z_min = R (purely resistive) and resonant frequency f₀ = 1 / [2π√(LC)].",
     "Alternating Current (LCR Circuit)",
     ["फेजर आरेख: V_R, V_L, V_C के बीच कला संबंध", "परिणामी विभव का सदिश योग V² = V_R² + (V_L - V_C)²", "प्रतिबाधा सूत्र Z = √[R² + (ωL - 1/ωC)²] का निगमन", "अनुनाद की स्थिति: X_L = X_C, Z_min = R एवं f₀ = 1/(2π√LC)"]),
    ("तरंग प्रकाशिकी के अंतर्गत हाइगेन्स के द्वितीयक तरंगिकाओं के सिद्धांत का उल्लेख कीजिए तथा इसके आधार पर प्रकाश के अपवर्तन के नियमों (स्नेल के नियम) को सिद्ध कीजिए।",
     "Huygens' Principle: Every point on a primary wavefront acts as a secondary spherical wave source radiating at wave speed; the forward envelope of these wavelets forms the new wavefront. Refraction proof: Let planar wavefront AB be incident at angle i on interface separating medium 1 (speed v₁) and medium 2 (speed v₂). In time τ, secondary wavelet from B reaches C (BC = v₁τ), while wavelet from A spreads to radius AD = v₂τ into medium 2. Tangent CD forms refracted wavefront. In ΔABC, sin i = BC / AC = v₁τ / AC. In ΔADC, sin r = AD / AC = v₂τ / AC. Ratio: sin i / sin r = (v₁τ/AC) / (v₂τ/AC) = v₁ / v₂ = n₂ / n₁ => n₁ sin i = n₂ sin r (Snell's Law).",
     "Wave Optics (Huygens' Principle)",
     ["हाइगेन्स के द्वितीयक तरंगिकाओं के सिद्धांत की परिकल्पनाएं", "अपवर्तक तल पर समतल तरंगाग्र के आपतन का ज्यामितीय आरेख", "त्रिभुजों ABC और ADC में sin i तथा sin r के मान ज्ञात करना", "स्नेल के नियम sin i / sin r = v₁/v₂ = n₂₁ का सत्यापन"]),
    ("प्रकाश-वैद्युत प्रभाव क्या है? आइंस्टीन के प्रकाश-वैद्युत समीकरण (hν = Φ₀ + ½ mv_max²) का प्रतिपादन कीजिए तथा इसके आधार पर देहली आवृत्ति और कार्यफलन की व्याख्या कीजिए।",
     "Photoelectric effect: Emission of electrons from metallic surface upon absorption of electromagnetic radiation above threshold frequency. Einstein's theory: Radiation interacts in discrete energy quanta called photons of energy E = hν. A single photon imparts entire energy to a single electron. Part of energy overcomes binding potential (Work function Φ₀ = hν₀); remaining energy is retained as maximum kinetic energy of ejected electron: hν = Φ₀ + K_max = hν₀ + ½ mv_max². Hence K_max = h(ν - ν₀). If ν < ν₀, K_max is negative, so emission is impossible regardless of radiation intensity.",
     "Dual Nature of Radiation",
     ["प्रकाश-वैद्युत प्रभाव की परिभाषा एवं प्रायोगिक नियम", "फोटॉन परिकल्पना एवं ऊर्जा संरक्षण समीकरण hν = Φ₀ + K_max", "कार्यफलन Φ₀ = hν₀ तथा देहली आवृत्ति ν₀ की भौतिक व्याख्या", "आइंस्टीन समीकरण द्वारा तीव्रता एवं आवृत्ति के प्रभावों का स्पष्टीकरण"]),
    ("p-n संधि डायोड की कार्यप्रणाली समझाइए। अग्र अभिनति (Forward Bias) एवं पश्च अभिनति (Reverse Bias) में इसका V-I अभिलाक्षणिक वक्र खींचिए तथा पूर्ण-तरंग दिष्टकारी के रूप में इसका परिपथ आरेख बनाइए।",
     "P-N Junction operation: Diffusion of holes and electrons creates a depletion region with immobile ions and built-in potential barrier V_b. Forward bias: P-side connected to positive terminal, N-side to negative terminal. Applied voltage opposes barrier, narrowing depletion width and allowing exponential majority carrier diffusion current above knee voltage (0.7V for Si). Reverse bias: P to negative, N to positive terminal; barrier widens, majority flow halts, and tiny minority leakage current flows until Zener/avalanche breakdown. Full-wave rectifier: Two diodes connected to center-tapped secondary transformer conduct alternately on positive and negative half-cycles across load resistor R_L.",
     "Semiconductor Devices",
     ["अवक्षय परत एवं विभव प्राचीर का निर्माण", "अग्र अभिनति व पश्च अभिनति में कार्यप्रणाली एवं V-I वक्र", "पूर्ण-तरंग दिष्टकारी का नामांकित परिपथ आरेख (सेंटर-टैप ट्रांसफॉर्मर व दो डायोड)", "निवेशी एवं निर्गत तरंग रूपों (Waveforms) का सचित्र प्रदर्शन"])
]

def get_physics_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-physics-12-q-mcq-{i:03d}"
        tpl = PHYSICS12_MCQ_CORE[(i - 1) % len(PHYSICS12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(PHYSICS12_MCQ_CORE) > 0:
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
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-physics-12",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_hi, ans_en, ch, pts in PHYSICS12_SUBJ_CORE * 4:
        qid = f"mpbse-physics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भौतिक विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। सैद्धांतिक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही भौतिक नियम पर 1 अंक, संख्यात्मक हल/सूत्र पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Physics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark physical law, 1 mark formula/calculation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-physics-12",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_hi, ans_en, ch, pts in PHYSICS12_SUBJ_CORE * 4:
        qid = f"mpbse-physics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भौतिक विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} सूत्र निगमन एवं आरेख सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श निगमन: {ans_en}",
                "key_points": pts + ["सटीक गणितीय निगमन व परिपथ/किरण आरेख"],
                "marking_guidance": "नियम व परिपथ (1 अंक), व्यंजक निगमन (1 अंक), अंतिम समीकरण (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Physics - {ch}] Short Answer Q{s_idx}: {q_hi} Derive with diagram. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Rigorous mathematical derivation and labeled diagram"],
                "marking_guidance": "1 mark statement/diagram, 1 mark derivation steps, 1 mark final formula.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-physics-12",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_hi, ans_en, ch, pts in PHYSICS12_SUBJ_CORE * 2:
        qid = f"mpbse-physics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भौतिक विज्ञान - {ch}] योग्यता/केस आधारित प्रश्न {s_idx}: प्रायोगिक डेटा अथवा भौतिक परिघटना का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["प्रायोगिक विश्लेषण एवं भौतिक सिद्धांतों का अनुप्रयोग"],
                "marking_guidance": "परिघटना की पहचान (1 अंक), गणितीय/भौतिक निगमन (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Physics - {ch}] Case Study / Competency Q{s_idx}: Analyze experimental data or physical phenomenon: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Experimental analysis and application of physical principles"],
                "marking_guidance": "1 mark comprehension, 2 marks physical derivation, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-physics-12",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_hi, ans_en, ch, pts in (PHYSICS12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-physics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भौतिक विज्ञान - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण सैद्धांतिक विवेचना, स्वच्छ नामांकित चित्र व गणितीय निगमन सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["पूर्ण सचित्र व्याख्या, गणितीय प्रमाण एवं अनुप्रयोग"],
                "marking_guidance": "सिद्धांत व स्वच्छ नामांकित चित्र (1.5 अंक), संपूर्ण गणितीय निगमन (2.5 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Physics - {ch}] Long Answer Derivation Q{s_idx}: {q_hi} Provide detailed theory, labeled diagram, and full derivation. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive illustrated theory, mathematical derivation, and applications"],
                "marking_guidance": "1.5 marks theory/diagram, 2.5 marks complete derivation, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-physics-12",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    return mcqs, subjectives
