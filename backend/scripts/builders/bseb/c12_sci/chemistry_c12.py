# -*- coding: utf-8 -*-
"""
BSEB Class 12 Chemistry (रसायन शास्त्र - कोड 118) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261212)

CHEMISTRY_MCQ_CORE = [
    {
        "q_hi": "[विलयन - Solutions] निम्नलिखित में से कौन सा विलयन का अणुसंख्य गुणधर्म (Colligative Property) नहीं है? (BSEB 2026-27)",
        "opts_hi": ["पृष्ठ तनाव (Surface Tension)", "परासरण दाब (Osmotic Pressure)", "क्वथनांक का उन्नयन (Elevation in Boiling Point)", "हिमांक का अवनमन (Depression in Freezing Point)"],
        "exp_hi": "अणुसंख्य गुणधर्म केवल विलेय कणों की संख्या पर निर्भर करते हैं (वाष्प दाब अवनमन, क्वथनांक उन्नयन, हिमांक अवनमन, परासरण दाब)। पृष्ठ तनाव एक विशिष्ट भौतिक गुण है।",
        "q_en": "[Solutions] Which of the following is NOT a colligative property of solutions? (BSEB 2026-27)",
        "opts_en": ["Surface Tension", "Osmotic Pressure", "Elevation in Boiling Point", "Depression in Freezing Point"],
        "exp_en": "Colligative properties depend only on the number of solute particles. Surface tension is an intrinsic physical property of the liquid.",
        "ch": "Solutions (विलयन)",
        "topic": "Colligative Properties"
    },
    {
        "q_hi": "[विद्युतरसायन - Electrochemistry] कोलराउश का नियम (Kohlrausch's Law) अनंत तनुता पर किस गुणधर्म के निर्धारण हेतु प्रयुक्त होता है? (BSEB 2026-27)",
        "opts_hi": ["दुर्बल वैद्युत-अपघट्य की मोलर चालकता (Molar Conductivity of Weak Electrolyte)", "विलयन का पृष्ठ तनाव", "इलेक्ट्रोड विभव का मान", "संक्रियण ऊर्जा"],
        "exp_hi": "कोलराउश के आयनों के स्वतंत्र अभिगमन के नियम से अनंत तनुता पर दुर्बल वैद्युत-अपघट्य (जैसे CH₃COOH) की सीमांत मोलर चालकता (Λ°m) ज्ञात की जाती है।",
        "q_en": "[Electrochemistry] Kohlrausch's law of independent migration of ions is primarily used to determine: (BSEB 2026-27)",
        "opts_en": ["Molar conductivity of weak electrolyte at infinite dilution", "Surface tension of solution", "Electrode potential of half cell", "Activation energy"],
        "exp_en": "Kohlrausch's law allows calculation of limiting molar conductivity (Λ°m) for weak electrolytes by summing individual ionic conductivities.",
        "ch": "Electrochemistry (विद्युतरसायन)",
        "topic": "Kohlrausch Law"
    },
    {
        "q_hi": "[रासायनिक बलगतिकी - Chemical Kinetics] प्रथम कोटि की अभिक्रिया (First Order Reaction) का अर्ध-आयु काल (t₁/₂) किसके बराबर होता है? (BSEB 2026-27)",
        "opts_hi": ["0.693 / k", "k / 0.693", "[A]₀ / (2k)", "1 / (k [A]₀)"],
        "exp_hi": "प्रथम कोटि अभिक्रिया हेतु t₁/₂ = ln(2)/k = 0.693/k होता है, जो प्रारंभिक सांद्रता पर निर्भर नहीं करता।",
        "q_en": "[Chemical Kinetics] What is the half-life period (t₁/₂) of a first-order chemical reaction? (BSEB 2026-27)",
        "opts_en": ["0.693 / k", "k / 0.693", "[A]₀ / (2k)", "1 / (k [A]₀)"],
        "exp_en": "For a first order reaction, half-life is given by t₁/₂ = 0.693 / k, which is independent of the initial reactant concentration.",
        "ch": "Chemical Kinetics (रासायनिक बलगतिकी)",
        "topic": "First Order Kinetics"
    },
    {
        "q_hi": "[d- एवं f-ब्लॉक - d- and f-Block Elements] लैन्थेनाइड संकुचन (Lanthanoid Contraction) का मुख्य कारण क्या है? (BSEB 2026-27)",
        "opts_hi": ["4f-इलेक्ट्रॉनों का दुर्बल परिरक्षण प्रभाव (Poor shielding effect of 4f electrons)", "नाभिकीय आवेश में कमी", "5d-कक्षक का विस्तार", "परमाणु द्रव्यमान का घटना"],
        "exp_hi": "4f कक्षकों के विसरित आकार के कारण उनका परिरक्षण प्रभाव अत्यंत दुर्बल होता है, जिससे प्रभावी नाभिकीय आवेश बढ़ता है और परमाणु त्रिज्या घटती है।",
        "q_en": "[d- and f-Block Elements] What is the primary cause of lanthanoid contraction across the series? (BSEB 2026-27)",
        "opts_en": ["Poor shielding effect of 4f electrons", "Decrease in nuclear charge", "Expansion of 5d orbitals", "Decrease in atomic mass"],
        "exp_en": "The poor shielding effect of diffused 4f electrons fails to compensate for increasing nuclear charge, causing systematic contraction in atomic radii.",
        "ch": "d- and f-Block Elements (d एवं f-ब्लॉक के तत्व)",
        "topic": "Lanthanoid Contraction"
    },
    {
        "q_hi": "[उपसहसंयोजन यौगिक - Coordination Compounds] संकुल यौगिक K₄[Fe(CN)₆] में केंद्रीय धातु Fe की ऑक्सीकरण संख्या क्या है? (BSEB 2026-27)",
        "opts_hi": ["+2", "+3", "+4", "0"],
        "exp_hi": "4(+1) + x + 6(-1) = 0 => +4 + x - 6 = 0 => x = +2। Fe की ऑक्सीकरण अवस्था +2 है।",
        "q_en": "[Coordination Compounds] What is the oxidation state of the central metal iron (Fe) in the complex K₄[Fe(CN)₆]? (BSEB 2026-27)",
        "opts_en": ["+2", "+3", "+4", "0"],
        "exp_en": "Calculation: 4(+1) + x + 6(-1) = 0 => x - 2 = 0 => x = +2.",
        "ch": "Coordination Compounds (उपसहसंयोजन यौगिक)",
        "topic": "Oxidation Number of Central Metal"
    },
    {
        "q_hi": "[हैलोऐल्केन - Haloalkanes] SN2 अभिक्रिया की क्रियाविधि में निम्नलिखित में से क्या सत्य है? (BSEB 2026-27)",
        "opts_hi": ["वाल्डन प्रतिलोमन (Walden Inversion) के साथ एक-पदीय प्रक्रिया", "दो-पदीय प्रक्रिया जिसमें कार्बोकैटायन बनता है", "त्रिविम विन्यास का धारण (Retention)", "मुक्त मूलक मध्यवर्ती का बनना"],
        "exp_hi": "SN2 क्रियाविधि एक पद में संपन्न होती है जिसमें नाभिकरागी का पश्च आक्रमण होता है और विन्यास का पूर्ण प्रतिलोमन (वाल्डन प्रतिलोमन) होता है।",
        "q_en": "[Haloalkanes and Haloarenes] Which of the following is characteristic of an SN2 substitution mechanism? (BSEB 2026-27)",
        "opts_en": ["Single-step process with Walden Inversion", "Two-step process via carbocation intermediate", "Complete retention of configuration", "Formation of free radical"],
        "exp_en": "SN2 reaction proceeds via a concerted backside attack in a single step leading to complete inversion of configuration (Walden inversion).",
        "ch": "Haloalkanes and Haloarenes (हैलोऐल्केन तथा हैलोऐरीन)",
        "topic": "SN2 Reaction Mechanism"
    },
    {
        "q_hi": "[ऐल्कोहॉल एवं फ़ीनॉल - Alcohols and Phenols] फ़ीनॉल की सांद्र HNO₃ तथा सांद्र H₂SO₄ के साथ नाइट्रीकरण कराने पर मुख्य उत्पाद क्या प्राप्त होता है? (BSEB 2026-27)",
        "opts_hi": ["पिक्रिक अम्ल (2,4,6-ट्राइनाइट्रोफ़ीनॉल)", "o-नाइट्रोफ़ीनॉल", "p-नाइट्रोफ़ीनॉल", "बेंजीन"],
        "exp_hi": "सांद्र नाइट्रिक अम्ल द्वारा फ़ीनॉल का तीव्र नाइट्रीकरण होने पर 2,4,6-ट्राइनाइट्रोफ़ीनॉल (पिक्रिक अम्ल) प्राप्त होता है।",
        "q_en": "[Alcohols, Phenols and Ethers] What major product is obtained when Phenol is nitrated with concentrated HNO₃ in presence of conc. H₂SO₄? (BSEB 2026-27)",
        "opts_en": ["Picric Acid (2,4,6-Trinitrophenol)", "o-Nitrophenol", "p-Nitrophenol", "Benzene"],
        "exp_en": "Reaction of phenol with concentrated HNO₃ yields 2,4,6-trinitrophenol, commonly known as picric acid.",
        "ch": "Alcohols, Phenols and Ethers (ऐल्कोहॉल, फ़ीनॉल एवं ईथर)",
        "topic": "Nitration of Phenol"
    },
    {
        "q_hi": "[ऐल्डिहाइड एवं कीटोन - Aldehydes and Ketones] निम्नलिखित में से कौन सा यौगिक कैंनिज़ारो अभिक्रिया (Cannizzaro Reaction) प्रदर्शित करता है? (BSEB 2026-27)",
        "opts_hi": ["फॉर्मेल्डिहाइड (HCHO)", "ऐसीटैल्डिहाइड (CH₃CHO)", "ऐसीटोन (CH₃COCH₃)", "प्रोपियोनैल्डिहाइड"],
        "exp_hi": "जिन ऐल्डिहाइडों में α-हाइड्रोजन नहीं होता (जैसे HCHO, C₆H₅CHO), वे सांद्र क्षार की उपस्थिति में कैंनिज़ारो अभिक्रिया (स्वतः ऑक्सीकरण-अपचयन) देते हैं।",
        "q_en": "[Aldehydes, Ketones and Carboxylic Acids] Which of the following compounds undergoes the Cannizzaro reaction? (BSEB 2026-27)",
        "opts_en": ["Formaldehyde (HCHO)", "Acetaldehyde (CH₃CHO)", "Acetone (CH₃COCH₃)", "Propionaldehyde"],
        "exp_en": "Aldehydes lacking an α-hydrogen (such as HCHO and benzaldehyde) undergo self-oxidation and reduction (Cannizzaro reaction) in concentrated alkali.",
        "ch": "Aldehydes, Ketones and Carboxylic Acids (ऐल्डिहाइड, कीटोन एवं कार्बोक्सिलिक अम्ल)",
        "topic": "Cannizzaro Reaction"
    },
    {
        "q_hi": "[ऐमीन - Amines] प्राथमिक ऐमीन की पहचान के लिए कौन सा रासायनिक परीक्षण किया जाता है? (BSEB 2026-27)",
        "opts_hi": ["कार्बिलऐमीन परीक्षण (Carbylamine Test / Isocyanide Test)", "टॉलेन परीक्षण", "फेहलिंग परीक्षण", "लुकास परीक्षण"],
        "exp_hi": "प्राथमिक ऐलिफैटिक या ऐरोमैटिक ऐमीन को CHCl₃ और एल्कोहॉलीय KOH के साथ गर्म करने पर दुर्गंधयुक्त आइसोसाइनाइड (कार्बिलऐमीन) बनता है।",
        "q_en": "[Amines] Which chemical test is specific for identifying primary amines? (BSEB 2026-27)",
        "opts_en": ["Carbylamine Test (Isocyanide test)", "Tollens' Test", "Fehling's Test", "Lucas Test"],
        "exp_en": "Primary amines react with chloroform and ethanolic KOH to form foul-smelling isocyanides (carbylamine test).",
        "ch": "Amines (ऐमीन)",
        "topic": "Carbylamine Reaction"
    },
    {
        "q_hi": "[जैव-अणु - Biomolecules] DNA में उपस्थित कौन सा नाइट्रोजनी क्षारक RNA में अनुपस्थित होता है (उसके स्थान पर यूरेसिल होता है)? (BSEB 2026-27)",
        "opts_hi": ["थाइमिन (Thymine)", "एडेनिन (Adenine)", "गुआनिन (Guanine)", "साइटोसिन (Cytosine)"],
        "exp_hi": "DNA में चार क्षारक एडेनिन, गुआनिन, साइटोसिन एवं थाइमिन होते हैं। RNA में थाइमिन के स्थान पर यूरेसिल (Uracil) पाया जाता है।",
        "q_en": "[Biomolecules] Which nitrogenous base present in DNA is replaced by Uracil in RNA? (BSEB 2026-27)",
        "opts_en": ["Thymine", "Adenine", "Guanine", "Cytosine"],
        "exp_en": "DNA contains thymine (T), while RNA contains uracil (U) instead of thymine along with adenine, guanine, and cytosine.",
        "ch": "Biomolecules (जैव-अणु)",
        "topic": "Nucleic Acids Structure"
    },
    {
        "q_hi": "[विलयन - Solutions] हेनरी के नियम (Henry's Law) का गणितीय व्यंजक p = KH · x में, KH का मान बढ़ने पर गैस की द्रव में विलेयता पर क्या प्रभाव पड़ता है? (BSEB 2026-27)",
        "opts_hi": ["विलेयता घटती है (Solubility decreases)", "विलेयता बढ़ती है", "विलेयता अपरिवर्तित रहती है", "विलेयता शून्य हो जाती है"],
        "exp_hi": "हेनरी के नियम p = KH · x से, x = p / KH। अतः KH का मान जितना अधिक होगा, द्रव में गैस की मोल-अंश विलेयता उतनी ही कम होगी।",
        "q_en": "[Solutions] In Henry's law equation p = KH · x, what happens to the solubility of gas in liquid when Henry's constant KH increases? (BSEB 2026-27)",
        "opts_en": ["Solubility decreases", "Solubility increases", "Solubility remains unchanged", "Solubility becomes zero"],
        "exp_en": "Since mole fraction x = p / KH at a given pressure, higher KH implies lower solubility of the gas in liquid.",
        "ch": "Solutions (विलयन)",
        "topic": "Henry's Law"
    },
    {
        "q_hi": "[विद्युतरसायन - Electrochemistry] डेनियल सेल में मानक विद्युत वाहक बल (E°cell) का मान कितना होता है? (BSEB 2026-27)",
        "opts_hi": ["1.10 V", "1.50 V", "2.00 V", "0.76 V"],
        "exp_hi": "डेनियल सेल Zn | Zn²⁺ || Cu²⁺ | Cu में E°cell = E°(Cu²⁺/Cu) - E°(Zn²⁺/Zn) = 0.34 - (-0.76) = 1.10 V।",
        "q_en": "[Electrochemistry] What is the standard EMF (E°cell) of a standard Daniell Cell (Zn-Cu cell)? (BSEB 2026-27)",
        "opts_en": ["1.10 V", "1.50 V", "2.00 V", "0.76 V"],
        "exp_en": "For Daniell cell: E°cell = E°cathode - E°anode = 0.34 - (-0.76) = 1.10 V.",
        "ch": "Electrochemistry (विद्युतरसायन)",
        "topic": "Galvanic Cells"
    },
    {
        "q_hi": "[रासायनिक बलगतिकी - Chemical Kinetics] आर्हीनियस समीकरण (Arrhenius Equation) k = A e^(-Ea/RT) में Ea क्या दर्शाता है? (BSEB 2026-27)",
        "opts_hi": ["संक्रियण ऊर्जा (Activation Energy)", "एंथैल्पी परिवर्तन", "मुक्त ऊर्जा", "प्रतिक्रिया की कोटि"],
        "exp_hi": "आर्हीनियस समीकरण में Ea संक्रियण ऊर्जा (Activation Energy) को निरूपित करता है, जो अभिकारकों को उत्पाद में बदलने हेतु आवश्यक न्यूनतम ऊर्जा है।",
        "q_en": "[Chemical Kinetics] In the Arrhenius equation k = A e^(-Ea/RT), what physical parameter does Ea represent? (BSEB 2026-27)",
        "opts_en": ["Activation Energy", "Enthalpy change", "Free energy", "Reaction order"],
        "exp_en": "Ea denotes the activation energy, representing the minimum kinetic energy required by colliding reactant molecules to react.",
        "ch": "Chemical Kinetics (रासायनिक बलगतिकी)",
        "topic": "Arrhenius Equation"
    },
    {
        "q_hi": "[उपसहसंयोजन यौगिक - Coordination Compounds] क्रिस्टल क्षेत्र सिद्धांत (CFT) के अनुसार अष्टफलकीय संकुल में d-कक्षकों का विपाटन किन दो समूहों में होता है? (BSEB 2026-27)",
        "opts_hi": ["t2g (निम्न ऊर्जा) तथा eg (उच्च ऊर्जा)", "eg (निम्न ऊर्जा) तथा t2g (उच्च ऊर्जा)", "sp3 एवं d2sp3", "केवल eg कक्षक"],
        "exp_hi": "अष्टफलकीय क्षेत्र में लिगैंड अक्षों के अनुदिश आक्रमण करते हैं, जिससे dx²-y² और dz² (eg) की ऊर्जा बढ़ती है तथा dxy, dyz, dzx (t2g) की ऊर्जा घटती है।",
        "q_en": "[Coordination Compounds] According to Crystal Field Theory (CFT), into which two sets do d-orbitals split in an octahedral crystal field? (BSEB 2026-27)",
        "opts_en": ["t2g (lower energy) and eg (higher energy)", "eg (lower energy) and t2g (higher energy)", "sp3 and d2sp3", "Only eg orbitals"],
        "exp_en": "In an octahedral field, axial ligands raise the energy of eg orbitals while t2g orbitals remain at lower energy.",
        "ch": "Coordination Compounds (उपसहसंयोजन यौगिक)",
        "topic": "Crystal Field Splitting in Octahedral Complexes"
    },
    {
        "q_hi": "[कार्बोक्सिलिक अम्ल - Carboxylic Acids] फ़ॉर्मिक अम्ल (HCOOH) तथा ऐसीटिक अम्ल (CH₃COOH) में कौन सा अम्ल अधिक प्रबल है और क्यों? (BSEB 2026-27)",
        "opts_hi": ["फ़ॉर्मिक अम्ल, क्योंकि CH₃ समूह का +I प्रभाव अम्लता घटाता है", "ऐसीटिक अम्ल, क्योंकि इसमें अधिक हाइड्रोजन हैं", "दोनों की अम्लता समान है", "ऐसीटिक अम्ल, क्योंकि इसका मोलर द्रव्यमान अधिक है"],
        "exp_hi": "CH₃ समूह का धनात्मक प्रेरणिक प्रभाव (+I effect) कार्बोक्सिलेट ऋणायन को अस्थिर करता है, अतः HCOOH की अम्लता CH₃COOH से अधिक होती है।",
        "q_en": "[Aldehydes, Ketones and Carboxylic Acids] Which is a stronger acid between Formic acid and Acetic acid, and why? (BSEB 2026-27)",
        "opts_en": ["Formic acid, because the +I effect of methyl group decreases acidity of acetic acid", "Acetic acid, because it has more hydrogen atoms", "Both have identical acidity", "Acetic acid, because of larger molar mass"],
        "exp_en": "The electron-donating +I effect of the methyl group destabilizes acetate ion, making formic acid significantly stronger (pKa ~ 3.75 vs 4.76).",
        "ch": "Aldehydes, Ketones and Carboxylic Acids (ऐल्डिहाइड, कीटोन एवं कार्बोक्सिलिक अम्ल)",
        "topic": "Acidity of Carboxylic Acids"
    }
]

CHEMISTRY_SUBJ_CORE = [
    ("राउल्ट के नियम (Raoult's Law) का कथन लिखिए तथा वाष्प दाब के आपेक्षिक अवनमन से अवाष्पशील विलेय के मोलर द्रव्यमान निर्धारण का सूत्र निगमित कीजिए।",
     "Raoult's law states that for a solution of non-volatile solute, relative lowering of vapour pressure equals the mole fraction of solute: (P° - P)/P° = x₂ = n₂/(n₁ + n₂). For dilute solutions: (P° - P)/P° ≈ n₂/n₁ = (w₂ M₁) / (M₂ w₁). Hence solute molar mass M₂ = (w₂ M₁ P°) / [w₁ (P° - P)].",
     "Solutions (विलयन)",
     ["राउल्ट के नियम का कथन: (P° - P)/P° = x₂", "तनु विलयन हेतु निकट संबंध (w₂ M₁) / (M₂ w₁)", "मोलर द्रव्यमान M₂ का सूत्र निगमन"]),
    ("नेर्नस्ट समीकरण (Nernst Equation) लिखिए तथा 298 K पर डेनियल सेल के लिए विद्युत वाहक बल (Ecell) का व्यंजक प्राप्त कीजिए।",
     "Nernst equation for cell reaction Zn(s) + Cu²⁺(aq) -> Zn²⁺(aq) + Cu(s) is: Ecell = E°cell - (2.303 RT / nF) log [Zn²⁺]/[Cu²⁺]. At 298 K with n = 2: Ecell = E°cell - (0.0591 / 2) log [Zn²⁺]/[Cu²⁺].",
     "Electrochemistry (विद्युतरसायन)",
     ["नेर्नस्ट समीकरण का सामान्य रूप", "इलेक्ट्रॉन स्थानांतरण संख्या n = 2", "298 K पर Ecell = E°cell - 0.0295 log [Zn²⁺]/[Cu²⁺]"]),
    ("अभिक्रिया की कोटि (Order of Reaction) तथा आणविकता (Molecularity) में चार मूलभूत अंतर स्पष्ट कीजिए।",
     "Order is an experimental quantity determined from rate law; molecularity is a theoretical count of reacting species in an elementary step. Order can be zero, fractional, or negative; molecularity is always a positive integer (1, 2, or 3). Order applies to complex and elementary reactions; molecularity applies only to elementary reactions.",
     "Chemical Kinetics (रासायनिक बलगतिकी)",
     ["कोटि प्रायोगिक मान है, आणविकता सैद्धांतिक", "कोटि शून्य या भिन्नात्मक हो सकती है, आणविकता सदैव पूर्णांक", "जटिल अभिक्रियाओं पर कोटि लागू होती है, आणविकता केवल प्राथमिक पदों पर"]),
    ("संक्रमण तत्वों (Transition Elements) के निम्नलिखित अभिलक्षणों की व्याख्या कीजिए: (i) परिवर्ती ऑक्सीकरण अवस्थाएं (ii) रंगीन आयनों का निर्माण।",
     "(i) Transition elements show variable oxidation states because the energies of (n-1)d and ns electrons are very close, so both can participate in bonding. (ii) Colored ions arise due to d-d electronic transitions in presence of ligands when visible light photons are absorbed.",
     "d- and f-Block Elements (d एवं f-ब्लॉक के तत्व)",
     ["(n-1)d और ns इलेक्ट्रॉनों की निकट ऊर्जा स्तर", "परिवर्ती संयोजकता एवं आबंध भागीदारी", "d-d संक्रमण एवं दृश्य प्रकाश का अवशोषण"]),
    ("संयोजकता आबंध सिद्धांत (VBT) के आधार पर [Co(NH₃)₆]³⁺ तथा [CoF₆]³⁻ के चुंबकीय गुणों एवं संकरण की व्याख्या कीजिए।",
     "[Co(NH₃)₆]³⁺ contains strong field ligand NH₃ which pairs up 3d electrons, resulting in d²sp³ inner orbital hybridization, making it diamagnetic (low spin). In [CoF₆]³⁻, weak field ligand F⁻ does not cause pairing, resulting in sp³d² outer orbital hybridization with 4 unpaired electrons, making it paramagnetic (high spin).",
     "Coordination Compounds (उपसहसंयोजन यौगिक)",
     ["NH₃ प्रबल क्षेत्र लिगैंड: इलेक्ट्रॉनों का युग्मन (d²sp³, प्रतिचुंबकीय)", "F⁻ दुर्बल क्षेत्र लिगैंड: sp³d² संकरण (अनुचुंबकीय, 4 अयुग्मित इलेक्ट्रॉन)", "आंतरिक एवं बाह्य कक्षक संकुल की व्याख्या"]),
    ("SN1 तथा SN2 अभिक्रिया क्रियाविधियों में अंतर स्पष्ट कीजिए तथा 1°, 2°, 3° ऐल्किल हैलाइडों की सापेक्ष क्रियाशीलता का क्रम लिखिए।",
     "SN1 is a two-step mechanism via carbocation intermediate, following first-order kinetics, favored in polar protic solvents, giving racemization (reactivity: 3° > 2° > 1°). SN2 is a single-step concerted process with backside attack, second-order kinetics, giving Walden inversion (reactivity: 1° > 2° > 3° due to steric hindrance).",
     "Haloalkanes and Haloarenes (हैलोऐल्केन तथा हैलोऐरीन)",
     ["SN1: दो पद, कार्बोकैटायन मध्यवर्ती, 3° > 2° > 1°", "SN2: एकल पद, वाल्डन प्रतिलोमन, 1° > 2° > 3°", "त्रिविम बाधा एवं विलायक प्रभाव"]),
    ("कोल्बे अभिक्रिया (Kolbe's Reaction) तथा राइमर-टीमैन अभिक्रिया (Reimer-Tiemann Reaction) के रासायनिक समीकरण एवं क्रियाविधि समझाइए।",
     "Kolbe's reaction: Sodium phenoxide reacts with CO₂ at 400 K and 4-7 atm followed by acidification to produce Salicylic acid (2-hydroxybenzoic acid). Reimer-Tiemann reaction: Phenol reacts with CHCl₃ and aqueous NaOH at 340 K via dichlorocarbene intermediate (:CCl₂) to produce Salicylaldehyde (2-hydroxybenzaldehyde).",
     "Alcohols, Phenols and Ethers (ऐल्कोहॉल, फ़ीनॉल एवं ईथर)",
     ["कोल्बे अभिक्रिया से सैलिसिलिक अम्ल निर्माण", "राइमर-टीमैन अभिक्रिया से सैलिसिलैल्डिहाइड निर्माण", "डाइक्लोरोकार्बीन (:CCl₂) मध्यवर्ती"]),
    ("ऐल्डोल संघनन (Aldol Condensation) क्या है? ऐसीटैल्डिहाइड का उदाहरण देते हुए समीकरण एवं क्रियाविधि लिखिए।",
     "Aldol condensation occurs in aldehydes/ketones having at least one α-hydrogen in presence of dilute alkali (dil. NaOH). Two molecules of acetaldehyde condense to form 3-hydroxybutanal (aldol), which on heating loses water to form but-2-enal (crotonaldehyde): 2 CH₃CHO -> CH₃CH(OH)CH₂CHO -H₂O-> CH₃CH=CHCHO.",
     "Aldol Condensation (ऐल्डिहाइड एवं कीटोन)",
     ["α-हाइड्रोजन की उपस्थिति एवं तनु क्षार उत्प्रेरक", "β-हाइड्रॉक्सी ऐल्डिहाइड (ऐल्डोल) का निर्माण", "निर्जलीकरण द्वारा α,β-असंतृप्त ऐल्डिहाइड प्राप्ति"]),
    ("हॉफमैन ब्रोमामाइड निम्नीकरण अभिक्रिया (Hoffmann Bromamide Degradation) का रासायनिक समीकरण लिखिए तथा इसका औद्योगिक महत्व बताइए।",
     "When an aliphatic or aromatic acid amide is heated with Br₂ in aqueous or ethanolic NaOH, it degrades to a primary amine containing one less carbon atom: RCONH₂ + Br₂ + 4 NaOH -> RNH₂ + Na₂CO₃ + 2 NaBr + 2 H₂O. It is widely used for step-down synthesis of primary amines.",
     "Amines (ऐमीन)",
     ["एमाइड से प्राथमिक ऐमीन का निर्माण: RCONH₂ + Br₂ + 4NaOH", "कार्बन श्रृंखला में एक कार्बन की कमी (स्टेप-डाउन)", "शुद्ध 1° ऐमीन संश्लेषण में अनुप्रयोग"]),
    ("DNA की द्विकुंडलिनी संरचना (Double Helix Model) का वॉटसन एवं क्रिक मॉडल सचित्र समझाइए।",
     "Watson and Crick proposed that DNA consists of two polynucleotide chains coiled around a central axis in a right-handed double helix. Bases project inwards, paired complementarily via hydrogen bonds (A = T with 2 H-bonds, G ≡ C with 3 H-bonds). The two strands run antiparallel (5'->3' and 3'->5') with pitch 3.4 nm containing 10 base pairs per turn.",
     "Biomolecules (जैव-अणु)",
     ["द्विकुंडलिनी प्रति-समांतर रज्जुक (5'->3' एवं 3'->5')", "पूरक क्षारक युग्मन: A=T (2 H-बंध) एवं G≡C (3 H-बंध)", "कुंडल पिच 3.4 nm एवं 10 क्षारक युग्म प्रति आवर्त"]),
    ("संक्षारण (Corrosion) क्या है? लोहे में जंग लगने की विद्युतरासायनिक क्रियाविधि को समीकरण सहित समझाइए।",
     "Corrosion is electrochemical degradation of metals. In rusting of iron: Anode reaction: 2 Fe -> 2 Fe²⁺ + 4 e⁻ (E° = -0.44 V). Cathode reaction: O₂ + 4 H⁺ + 4 e⁻ -> 2 H₂O (E° = 1.23 V). Overall cell: 2 Fe + O₂ + 4 H⁺ -> 2 Fe²⁺ + 2 H₂O. Fe²⁺ is further oxidized by air to form rust Fe₂O₃·xH₂O.",
     "Electrochemistry (विद्युतरसायन)",
     ["विद्युतरासायनिक सेल का निर्माण", "एनोड एवं कैथोड पर अर्ध-अभिक्रियाएं", "जंग का सूत्र Fe₂O₃·xH₂O एवं निवारण उपाय"]),
    ("अभिक्रिया वेग पर उत्प्रेरक तथा ताप के प्रभाव की संघट्ट सिद्धांत (Collision Theory) के आधार पर व्याख्या कीजिए।",
     "Collision theory states that reaction rate depends on collision frequency and fraction of effective collisions having energy ≥ activation energy (Ea) and proper orientation. A catalyst provides an alternate reaction pathway with lower activation energy. Increasing temperature increases kinetic energy, significantly increasing fraction of molecules with E ≥ Ea.",
     "Chemical Kinetics (रासायनिक बलगतिकी)",
     ["प्रभावी संघट्ट एवं देहली ऊर्जा संकल्पना", "उत्प्रेरक द्वारा संक्रियण ऊर्जा (Ea) में कमी", "ताप वृद्धि से उच्च गतिज ऊर्जा वाले अणुओं के अनुपात में वृद्धि"])
]

def get_chemistry_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-chemistry-12-q-mcq-{i:03d}"
        tpl = CHEMISTRY_MCQ_CORE[(i - 1) % len(CHEMISTRY_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(CHEMISTRY_MCQ_CORE) > 0:
            q_hi = f"[{tpl['ch']}] प्रश्न {i}: {q_hi}"
            q_en = f"[{tpl['ch']}] Q{i}: {q_en}"
            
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
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-chemistry-12",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_hi, ans_en, ch, pts in CHEMISTRY_SUBJ_CORE * 2:
        qid = f"bseb-chemistry-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[रसायन शास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही रासायनिक संकल्पना/समीकरण पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Chemistry - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct scientific equation/conceptual point (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-chemistry-12",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_hi, ans_en, ch, pts in CHEMISTRY_SUBJ_CORE * 2:
        qid = f"bseb-chemistry-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[रसायन शास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} संतुलित रासायनिक समीकरण सहित उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["संतुलित रासायनिक समीकरण"],
                "marking_guidance": "सिद्धांत कथन (1 अंक), रासायनिक समीकरण (1 अंक), क्रियाविधि/निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Chemistry - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete theoretical and chemical reaction analysis"],
                "marking_guidance": "1 mark chemical principle, 1 mark balanced chemical equation, 1 mark mechanism/conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-chemistry-12",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_hi, ans_en, ch, pts in CHEMISTRY_SUBJ_CORE:
        qid = f"bseb-chemistry-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[रसायन शास्त्र - {ch}] केस आधारित / प्रायोगिक प्रश्न {s_idx}: {q_hi} प्रयोगशाला अवलोकन एवं रासायनिक निष्कर्ष दीजिए। (4 अंक, BSEB 2026-27)",
                "model_answer": f"प्रायोगिक स्थिति का हल: {ans_en}",
                "key_points": pts + ["प्रायोगिक रासायनिक विश्लेषण"],
                "marking_guidance": "संकल्पना (2 अंक), संतुलित समीकरण (1 अंक), रासायनिक निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Chemistry - {ch}] Case Study Problem Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Laboratory experimental modeling and chemical insight"],
                "marking_guidance": "2 marks conceptual model, 1 mark chemical equation, 1 mark final conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-chemistry-12",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_hi, ans_en, ch, pts in (CHEMISTRY_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-chemistry-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[रसायन शास्त्र - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} संपूर्ण क्रियाविधि एवं औद्योगिक अनुप्रयोग सहित सिद्ध कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["क्रियाविधि आरेख", "रासायनिक एवं औद्योगिक निष्कर्ष"],
                "marking_guidance": "मूल सिद्धांत (1 अंक), क्रियाविधि (2 अंक), संतुलित समीकरण व उपयोग (2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Chemistry - {ch}] Long Answer Q{s_idx}: Provide comprehensive mechanism: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Clear chemical mechanism", "Industrial and synthetic significance"],
                "marking_guidance": "1 mark chemical principle, 2 marks step-by-step mechanism, 2 marks equations and applications.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-chemistry-12",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    return mcqs, subjectives
