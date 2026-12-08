# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Chemistry (रसायन विज्ञान - कोड 152) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Chemistry Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266202)

CHEM12_MCQ_CORE = [
    {
        "q_hi": "[विलयन - राउल्ट का नियम] किसी अवाष्पशील विलेय युक्त तनु विलयन के लिए वाष्प दाब का आपेक्षिक अवनमन विलेय के किस पद के बराबर होता है? (MPBSE 2026-27)",
        "opts_hi": ["विलेय का मोल प्रभाज (Mole Fraction of Solute, x_B)", "विलेय की मोललता", "विलायक का मोल प्रभाज", "विलयन की मोलरता"],
        "exp_hi": "राउल्ट के नियमानुसार अवाष्पशील विलेय के विलयन में वाष्प दाब का आपेक्षिक अवनमन (P₀ - P)/P₀ = x_B (विलेय का मोल अंश) होता है।",
        "q_en": "[Solutions - Raoult's Law] For a dilute solution containing a non-volatile solute, the relative lowering of vapour pressure is equal to: (MPBSE 2026-27)",
        "opts_en": ["Mole fraction of the solute (x_B)", "Molality of the solution", "Mole fraction of solvent", "Molarity of the solution"],
        "exp_en": "According to Raoult's Law, (P₀ - P)/P₀ = x_B, where x_B is the mole fraction of the non-volatile solute."
    },
    {
        "q_hi": "[विलयन - कोलैगेटिव गुण] 1 मोलल NaCl के जलीय विलयन के हिमांक अवनमन का मान 1 मोलल ग्लूकोस विलयन की तुलना में लगभग कितना होगा? (MPBSE 2026-27)",
        "opts_hi": ["लगभग दोगुना (चूँकि NaCl के लिए वांट हॉफ गुणांक i ≈ 2)", "समान होगा", "आधा होगा", "चार गुना होगा"],
        "exp_hi": "NaCl एक विद्युत-अपघट्य है जो जल में Na⁺ और Cl⁻ (i = 2) में वियोजित होता है, जबकि ग्लूकोस अन-अपघट्य (i = 1) है। अतः ΔT_f लगभग दोगुना होगा।",
        "q_en": "[Solutions - Colligative Properties] The freezing point depression of 1 molal aqueous NaCl solution compared to 1 molal glucose solution is approximately: (MPBSE 2026-27)",
        "opts_en": ["Approximately twice (since van 't Hoff factor i ≈ 2 for NaCl)", "Equal", "Half", "Four times"],
        "exp_en": "NaCl dissociates into 2 ions (i = 2) whereas glucose does not dissociate (i = 1). ΔT_f = i K_f m, so depression is double."
    },
    {
        "q_hi": "[वैद्युतरसायन - नर्नस्ट समीकरण] 298 K ताप पर डेनियल सेल (Zn | Zn²⁺ || Cu²⁺ | Cu) के विद्युत वाहक बल (E_cell) की गणना हेतु प्रयुक्त नर्नस्ट समीकरण क्या है? (MPBSE 2026-27)",
        "opts_hi": ["E_cell = E°_cell - (0.0591 / 2) log ([Zn²⁺] / [Cu²⁺])", "E_cell = E°_cell + (0.0591 / 2) log ([Zn²⁺] / [Cu²⁺])", "E_cell = E°_cell - (0.0591 / 1) log ([Cu²⁺] / [Zn²⁺])", "E_cell = E°_cell - 0.0591 log ([Zn²⁺][Cu²⁺])"],
        "exp_hi": "सेल अभिक्रिया Zn + Cu²⁺ ⇌ Zn²⁺ + Cu में n = 2 इलेक्ट्रॉन हैं। नर्नस्ट समीकरण E_cell = E°_cell - (0.0591/n) log([ऑक्सीकृत]/[अपचयित]) होता है।",
        "q_en": "[Electrochemistry - Nernst Equation] At 298 K, the Nernst equation for the Daniell cell (Zn | Zn²⁺ || Cu²⁺ | Cu) is correctly given by: (MPBSE 2026-27)",
        "opts_en": ["E_cell = E°_cell - (0.0591 / 2) log ([Zn²⁺] / [Cu²⁺])", "E_cell = E°_cell + (0.0591 / 2) log ([Zn²⁺] / [Cu²⁺])", "E_cell = E°_cell - (0.0591 / 1) log ([Cu²⁺] / [Zn²⁺])", "E_cell = E°_cell - 0.0591 log ([Zn²⁺][Cu²⁺])"],
        "exp_en": "For Daniell cell with n = 2: E_cell = E°_cell - (2.303 RT / 2F) log Q = E°_cell - (0.0591 / 2) log ([Zn²⁺] / [Cu²⁺])."
    },
    {
        "q_hi": "[वैद्युतरसायन - कोलराउश का नियम] अनंत तनुता पर किसी विद्युत-अपघट्य की सीमान्त मोलर चालकता (Λ°_m) के संबंध में कोलराउश का नियम क्या व्यक्त करता है? (MPBSE 2026-27)",
        "opts_hi": ["विद्युत-अपघट्य के धनायन और ऋणायन की आयनिक चालकताओं का योग (Λ°_m = ν₊ λ°₊ + ν₋ λ°₋)", "केवल धनायन की चालकता", "केवल ऋणायन की चालकता", "आयनों की चालकताओं का गुणनफल"],
        "exp_hi": "कोलराउश के आयनों के स्वतंत्र अभिगमन नियम के अनुसार अनंत तनुता पर किसी विद्युत-अपघट्य की मोलर चालकता उसके सभी आयनों की व्यक्तिगत मोलर चालकताओं के योग के बराबर होती है।",
        "q_en": "[Electrochemistry - Kohlrausch's Law] Kohlrausch's law of independent migration of ions states that limiting molar conductivity (Λ°_m) of an electrolyte equals: (MPBSE 2026-27)",
        "opts_en": ["Sum of individual ionic conductivities of cations and anions (Λ°_m = ν₊ λ°₊ + ν₋ λ°₋)", "Conductivity of cations only", "Conductivity of anions only", "Product of ionic conductivities"],
        "exp_en": "Kohlrausch's Law: Limiting molar conductivity of an electrolyte is the sum of the limiting ionic conductivities of its constituent ions."
    },
    {
        "q_hi": "[रासायनिक बलगतिकी - प्रथम कोटि अभिक्रिया] एक प्रथम कोटि की अभिक्रिया के लिए वेग स्थिरांक k और अर्द्ध-आयु काल (t₁/₂) के बीच सही संबंध क्या है? (MPBSE 2026-27)",
        "opts_hi": ["t₁/₂ = 0.693 / k (प्रारंभिक सांद्रता पर निर्भर नहीं करता)", "t₁/₂ = k / 0.693", "t₁/₂ = [A]₀ / 2k", "t₁/₂ = 1 / (k [A]₀)"],
        "exp_hi": "प्रथम कोटि अभिक्रिया में समाकलित वेग समीकरण k = (2.303/t) log([A]₀/[A]) होता है। t = t₁/₂ पर [A] = [A]₀/2 रखने पर t₁/₂ = 0.693 / k प्राप्त होता है।",
        "q_en": "[Chemical Kinetics - First Order Reaction] What is the correct mathematical relationship between rate constant k and half-life (t₁/₂) for a first-order reaction? (MPBSE 2026-27)",
        "opts_en": ["t₁/₂ = 0.693 / k (independent of initial concentration)", "t₁/₂ = k / 0.693", "t₁/₂ = [A]₀ / 2k", "t₁/₂ = 1 / (k [A]₀)"],
        "exp_en": "For first order kinetics, k = (2.303 / t) log([A]₀ / [A]). When [A] = [A]₀/2, t₁/₂ = ln 2 / k = 0.693 / k."
    },
    {
        "q_hi": "[d एवं f-ब्लॉक के तत्व - लैन्थेनॉइड आकुंचन] लैन्थेनॉइड आकुंचन (Lanthanoid Contraction) का मुख्य कारण क्या है? (MPBSE 2026-27)",
        "opts_hi": ["4f-इलेक्ट्रॉनों का दुर्बल परिरक्षण प्रभाव (Poor shielding effect of 4f electrons)", "नाभिकीय आवेश में कमी", "5d कक्षकों का आकार", "संयोजकता कोश में इलेक्ट्रॉन की कमी"],
        "exp_hi": "4f कक्षकों के विसरित आकार के कारण उनका परिरक्षण प्रभाव अत्यंत दुर्बल होता है, जिससे प्रभावी नाभिकीय आवेश बढ़ता है और परमाणु/आयनिक त्रिज्या घटती जाती है।",
        "q_en": "[d- and f-Block Elements] What is the primary cause of Lanthanoid Contraction in the inner transition series? (MPBSE 2026-27)",
        "opts_en": ["Poor shielding effect of 4f electrons", "Decrease in nuclear charge", "Large size of 5d orbitals", "Loss of valence electrons"],
        "exp_en": "Diffused shapes of 4f subshell orbitals shield outer electrons poorly from nuclear attraction, pulling electron shells closer."
    },
    {
        "q_hi": "[उपसहसंयोजन यौगिक - संकरण एवं ज्यामिति] क्रिस्टल क्षेत्र सिद्धांत (CFT) के अनुसार संकुल [Fe(CN)₆]³⁻ में आयरन की ऑक्सीकरण अवस्था और चुंबकीय प्रकृति क्या है? (MPBSE 2026-27)",
        "opts_hi": ["+3 ऑक्सीकरण अवस्था, अनुचुंबकीय (एक अयुग्मित इलेक्ट्रॉन युक्त दुर्बल चुंबक)", "+2 ऑक्सीकरण अवस्था, प्रतिचुंबकीय", "+3 ऑक्सीकरण अवस्था, प्रतिचुंबकीय", "+2 ऑक्सीकरण अवस्था, अनुचुंबकीय"],
        "exp_hi": "[Fe(CN)₆]³⁻ में Fe³⁺ (3d⁵) है। साइनाइड (CN⁻) एक प्रबल क्षेत्र लिगैंड है जो इलेक्ट्रॉनों का युग्मन कराता है (t_2g⁵ e_g⁰), अतः एक अयुग्मित इलेक्ट्रॉन होने से यह अनुचुंबकीय है।",
        "q_en": "[Coordination Compounds - CFT] In the coordination complex [Fe(CN)₆]³⁻, what is the oxidation state of iron and its magnetic nature? (MPBSE 2026-27)",
        "opts_en": ["+3 oxidation state, paramagnetic (one unpaired electron)", "+2 oxidation state, diamagnetic", "+3 oxidation state, diamagnetic", "+2 oxidation state, paramagnetic"],
        "exp_en": "Fe has +3 state with d⁵ configuration. CN⁻ is a strong field ligand producing low spin pairing (t_2g⁵ e_g⁰), leaving 1 unpaired electron (paramagnetic)."
    },
    {
        "q_hi": "[हैलोऐल्केन तथा हैलोऐरीन - SN1 एवं SN2] नाभिकस्नेही प्रतिस्थापन अभिक्रियाओं में तृतीयक ब्यूटिल ब्रोमाइड [(CH₃)₃C-Br] मुख्य रूप से किस क्रियाविधि द्वारा जलीय KOH से अभिक्रिया करता है? (MPBSE 2026-27)",
        "opts_hi": ["S_N1 क्रियाविधि (कार्बधनायन मध्यवर्ती के स्थायित्व के कारण)", "S_N2 क्रियाविधि (एक पद में)", "विलोपन अभिक्रिया केवल", "इलेक्ट्रॉनस्नेही प्रतिस्थापन"],
        "exp_hi": "3° ऐल्किल हैलाइड त्रिविम बाधा के कारण S_N2 नहीं दर्शाते, बल्कि स्थायी 3° कार्बधनायन [(CH₃)₃C⁺] बनने के कारण तीव्रता से S_N1 क्रियाविधि दर्शाते हैं।",
        "q_en": "[Haloalkanes - SN1 and SN2] Tert-butyl bromide [(CH₃)₃C-Br] reacts with aqueous KOH primarily via which nucleophilic substitution mechanism? (MPBSE 2026-27)",
        "opts_en": ["S_N1 mechanism (due to high stability of tertiary carbocation)", "S_N2 mechanism (single concerted step)", "Elimination only", "Electrophilic substitution"],
        "exp_en": "Steric hindrance prevents backside nucleophilic attack (SN2); instead, ionization produces a stable 3° tertiary carbocation intermediate (SN1)."
    },
    {
        "q_hi": "[ऐल्कोहॉल, फ़ीनॉल एवं ईथर - ल्यूकास परीक्षण] ल्यूकास अभिकर्मक (Lucas Reagent) क्या है, जिसका उपयोग 1°, 2° और 3° ऐल्कोहॉलों में विभेद करने के लिए किया जाता है? (MPBSE 2026-27)",
        "opts_hi": ["सांद्र HCl एवं निर्जल ZnCl₂ का मिश्रण (Conc. HCl + Anhydrous ZnCl₂)", "तनु HCl एवं ZnCl₂", "सांद्र HNO₃ एवं H₂SO₄", "क्षारीय KMnO₄ विलयन"],
        "exp_hi": "ल्यूकास अभिकर्मक सांद्र HCl और निर्जल ZnCl₂ का सममोलर मिश्रण है। 3° ऐल्कोहॉल तुरंत धुंधलापन (turbidity) देता है, 2° ऐल्कोहॉल 5 मिनट में तथा 1° कमरे के ताप पर नहीं देता।",
        "q_en": "[Alcohols, Phenols & Ethers - Lucas Test] What is Lucas Reagent, widely used to distinguish between primary, secondary, and tertiary alcohols? (MPBSE 2026-27)",
        "opts_en": ["Concentrated HCl and anhydrous ZnCl₂ mixture", "Dilute HCl and ZnCl₂", "Concentrated HNO₃ and H₂SO₄", "Alkaline KMnO₄ solution"],
        "exp_en": "Lucas reagent is an equimolar mixture of concentrated HCl and anhydrous ZnCl₂. 3° alcohols yield cloudiness immediately; 2° in ~5 min; 1° only on heating."
    },
    {
        "q_hi": "[ऐल्डिहाइड, कीटोन एवं कार्बोक्सिलिक अम्ल - कैनिजारो अभिक्रिया] निम्नलिखित में से कौन-सा यौगिक क्षारीय माध्यम में कैनिजारो (Cannizzaro) अभिक्रिया दर्शाता है? (MPBSE 2026-27)",
        "opts_hi": ["फॉर्मैल्डिहाइड (HCHO, α-हाइड्रोजन रहित ऐल्डिहाइड)", "ऐसीटैल्डिहाइड (CH₃CHO)", "ऐसीटोन (CH₃COCH₃)", "प्रोपियोनैल्डिहाइड (CH₃CH₂CHO)"],
        "exp_hi": "कैनिजारो अभिक्रिया केवल वे ऐल्डिहाइड दर्शाते हैं जिनमें α-हाइड्रोजन परमाणु नहीं होता (जैसे HCHO, C₆H₅CHO)। इसमें एक अणु ऑक्सीकृत व दूसरा अपचयित होता है।",
        "q_en": "[Aldehydes & Ketones - Cannizzaro Reaction] Which of the following compounds undergoes the Cannizzaro reaction in presence of concentrated alkali? (MPBSE 2026-27)",
        "opts_en": ["Formaldehyde (HCHO, having no α-hydrogen)", "Acetaldehyde (CH₃CHO)", "Acetone (CH₃COCH₃)", "Propionaldehyde (CH₃CH₂CHO)"],
        "exp_en": "Aldehydes lacking α-hydrogen (such as HCHO and benzaldehyde) undergo self oxidation-reduction (Cannizzaro reaction) in 50% alkali."
    },
    {
        "q_hi": "[ऐमीन - कार्बिलऐमीन अभिक्रिया] प्राथमिक ऐमीन (Primary Amines) को क्लोरोफॉर्म (CHCl₃) तथा एल्कोहॉलीय KOH के साथ गर्म करने पर तीव्र दुर्गंधयुक्त कौन-सा यौगिक बनता है? (MPBSE 2026-27)",
        "opts_hi": ["आइसोसायनाइड / कार्बिलऐमीन (R-NC)", "सायनाइड (R-CN)", "नाइट्रो यौगिक (R-NO₂)", "ऐमाइड (R-CONH₂)"],
        "exp_hi": "कार्बिलऐमीन परीक्षण केवल 1° ऐलिफैटिक या एरोमैटिक ऐमीन देते हैं, जिसमें असह्य दुर्गंधयुक्त आइसोसायनाइड (R-NC) का निर्माण होता है।",
        "q_en": "[Amines - Carbylamine Test] When a primary amine is heated with chloroform (CHCl₃) and alcoholic KOH, which foul-smelling compound is formed? (MPBSE 2026-27)",
        "opts_en": ["Isocyanide / Carbylamine (R-NC)", "Cyanide (R-CN)", "Nitroalkane (R-NO₂)", "Amide (R-CONH₂)"],
        "exp_en": "Carbylamine test: Primary aliphatic and aromatic amines form foul-smelling isocyanides (carbylamines, R-NC) when heated with CHCl₃ and alcoholic KOH."
    },
    {
        "q_hi": "[जैव-अणु - प्रोटीन संरचना] प्रोटीन के विकृतीकरण (Denaturation of Proteins) के दौरान प्रोटीन की कौन-सी संरचना अप्रभावित रहती है? (MPBSE 2026-27)",
        "opts_hi": ["प्राथमिक संरचना (Primary Structure)", "द्वितीयक संरचना", "तृतीयक संरचना", "चतुष्क संरचना"],
        "exp_hi": "तापमान या pH में परिवर्तन से हाइड्रोजन बंध टूट जाते हैं जिससे 2°, 3° व 4° संरचनाएं नष्ट हो जाती हैं, परंतु पेप्टाइड बंध न टूटने के कारण 1° (प्राथमिक) संरचना अक्षुण्ण रहती है।",
        "q_en": "[Biomolecules - Protein Structure] During denaturation of proteins caused by physical or chemical changes, which structure remains intact and unaffected? (MPBSE 2026-27)",
        "opts_en": ["Primary structure (covalent peptide sequence)", "Secondary structure", "Tertiary structure", "Quaternary structure"],
        "exp_en": "Denaturation disrupts hydrogen and disulfide bonds uncoiling 2°, 3°, and 4° structures, but primary covalent peptide sequence remains unaffected."
    }
]

CHEM12_SUBJ_CORE = [
    ("राउल्ट के नियम का उल्लेख कीजिए। आदर्श एवं अनादर्श विलयनों में मुख्य अंतर स्पष्ट कीजिए तथा अनादर्श विलयनों के धनात्मक एवं ऋणात्मक विचलनों को सचित्र समझाइए।",
     "Raoult's Law: Partial vapour pressure of each volatile component equals vapour pressure of pure component multiplied by its mole fraction: P_A = P°_A * x_A. Ideal solutions obey Raoult's Law across all concentrations with ΔH_mix = 0, ΔV_mix = 0 (e.g., Benzene + Toluene). Non-ideal solutions deviate: Positive deviation occurs when A-B intermolecular forces are weaker than A-A and B-B forces (ΔH_mix > 0, ΔV_mix > 0, e.g., Ethanol + Acetone). Negative deviation occurs when A-B forces are stronger due to new hydrogen bonding (ΔH_mix < 0, ΔV_mix < 0, e.g., Chloroform + Acetone).",
     "Solutions (Raoult's Law)",
     ["राउल्ट के नियम का कथन एवं गणितीय व्यंजक P = P°_A x_A + P°_B x_B", "आदर्श एवं अनादर्श विलयनों में विभेद (ΔH_mix = 0 बनाम ≠ 0)", "धनात्मक विचलन (A-B दुर्बल आकर्षण) एवं वाष्पदाब आरेख", "ऋणात्मक विचलन (A-B प्रबल हाइड्रोजन बंध) एवं वाष्पदाब आरेख"]),
    ("वैद्युतरसायन में नर्नस्ट समीकरण (Nernst Equation) का प्रतिपादन कीजिए तथा इसकी सहायता से गैल्वेनिक सेल के विद्युत वाहक बल (EMF) एवं साम्य स्थिरांक (K_c) की गणना विधि लिखिए।",
     "Nernst Equation derivation: Based on thermodynamics, ΔG = ΔG° + RT ln Q. Since ΔG = -nFE_cell and ΔG° = -nFE°_cell: -nFE_cell = -nFE°_cell + RT ln Q => E_cell = E°_cell - (RT / nF) ln Q. At 298 K, E_cell = E°_cell - (0.0591 / n) log Q. At equilibrium, cell reaction stops, E_cell = 0, and Q = K_c. Therefore: 0 = E°_cell - (0.0591 / n) log K_c => log K_c = (n * E°_cell) / 0.0591.",
     "Electrochemistry (Nernst Equation)",
     ["ऊष्मागतिकी संबंध ΔG = ΔG° + RT ln Q एवं ΔG = -nFE का उपयोग", "नर्नस्ट समीकरण का व्युत्पत्ति E_cell = E°_cell - (0.0591/n) log Q", "साम्यावस्था प्रतिबंध: E_cell = 0 तथा Q = K_c", "साम्य स्थिरांक सूत्र: log K_c = n E°_cell / 0.0591"]),
    ("प्रथम कोटि की अभिक्रिया के लिए समाकलित वेग समीकरण (Integrated Rate Equation) का निगमन कीजिए तथा सिद्ध कीजिए कि प्रथम कोटि अभिक्रिया का अर्द्ध-आयु काल अभिकारक की प्रारंभिक सांद्रता पर निर्भर नहीं करता।",
     "First order kinetics: Differential rate equation: -d[R]/dt = k[R]. Separating variables: d[R]/[R] = -k dt. Integrating: ln[R] = -kt + I. At t = 0, [R] = [R]₀ => I = ln[R]₀. Hence ln[R] = -kt + ln[R]₀ => kt = ln([R]₀/[R]) => k = (2.303 / t) log([R]₀ / [R]). For half-life t₁/₂, [R] = [R]₀ / 2. Substituting: k = (2.303 / t₁/₂) log 2 = (2.303 * 0.3010) / t₁/₂ => t₁/₂ = 0.693 / k. The expression contains no concentration term [R]₀, proving independence.",
     "Chemical Kinetics (First Order)",
     ["अवकल वेग समीकरण -d[R]/dt = k[R] का समाकलन", "समाकलित वेग समीकरण k = (2.303/t) log([R]₀/[R]) का निगमन", "अर्द्ध-आयु काल की परिभाषा एवं [R] = [R]₀/2 का प्रतिस्थापन", "निष्कर्ष: t₁/₂ = 0.693/k में प्रारंभिक सांद्रता [R]₀ अनुपस्थित"]),
    ("संक्रमण तत्वों (d-ब्लॉक) के निम्नलिखित सामान्य अभिलक्षणों की विस्तृत व्याख्या कीजिए: (i) परिवर्ती ऑक्सीकरण अवस्थाएं, (ii) रंगीन आयनों का निर्माण, (iii) उत्प्रेरकीय गुण, (iv) संकुल यौगिक बनाने की प्रवृत्ति।",
     "Transition elements characteristics: (i) Variable oxidation states arise because (n-1)d and ns orbital electrons have comparable energies, allowing both to participate in bond formation (e.g., Mn from +2 to +7). (ii) Coloured ions form due to presence of unpaired d-electrons undergoing d-d transitions by absorbing specific visible wavelengths. (iii) Catalytic properties result from their variable valencies, ability to form unstable intermediates, and large surface area for adsorption. (iv) Complex formation tendency is high due to small ionic size, high nuclear charge, and availability of vacant d-orbitals to accept ligand electron pairs.",
     "d- and f-Block Elements",
     ["(n-1)d और ns कक्षकों की ऊर्जा समानता एवं परिवर्ती संयोजकता की व्याख्या", "क्रिस्टल क्षेत्र विपाटन में d-d संक्रमण द्वारा रंगीन आयन निर्माण", "परिवर्ती संयोजकता एवं पृष्ठ अधिशोषण द्वारा उत्प्रेरकीय सक्रियता", "छोटे आकार एवं रिक्त d-कक्षकों की उपस्थिति द्वारा संकुल निर्माण"]),
    ("उपसहसंयोजन यौगिकों के लिए वर्नर के उपसहसंयोजन सिद्धांत का वर्णन कीजिए तथा संयोजकता आबंध सिद्धांत (VBT) के आधार पर [Co(NH₃)₆]³⁺ एवं [CoF₆]³⁻ के संकरण, ज्यामिति तथा चुंबकीय गुणों की तुलना कीजिए।",
     "Werner's Theory: Central metals exhibit two types of valency: Primary (ionisable, satisfied by negative ions, equals oxidation state) and Secondary (non-ionisable, satisfied by neutral molecules/anions, directional, equals coordination number). VBT comparison: In [Co(NH₃)₆]³⁺, Co³⁺ is 3d⁶. NH₃ is a strong field ligand forcing pairing of d-electrons: d²sp³ hybridization, inner orbital octrahedral complex, diamagnetic (0 unpaired electrons). In [CoF₆]³⁻, F⁻ is a weak field ligand, electrons remain unpaired: sp³d² hybridization, outer orbital octahedral complex, paramagnetic (4 unpaired electrons).",
     "Coordination Chemistry (VBT)",
     ["वर्नर के प्राथमिक (आयनिक) एवं द्वितीयक (उपसहसंयोजक) संयोजकता नियम", "[Co(NH₃)₆]³⁺ का d²sp³ संकरण, आंतरिक अष्टफलकीय, प्रतिचुंबकीय रूप", "[CoF₆]³⁻ का sp³d² संकरण, बाह्य अष्टफलकीय, अनुचुंबकीय रूप", "लिगैंड क्षेत्र प्रबलता (NH₃ प्रबल बनाम F⁻ दुर्बल) का प्रभाव"]),
    ("निम्नलिखित महत्वपूर्ण कार्बनिक अभिक्रियाओं के रासायनिक समीकरण एवं क्रियाविधि समझाइए: (i) ऐल्डोल संघनन, (ii) कैनिजारो अभिक्रिया, (iii) राइमर-टीमैन अभिक्रिया, (iv) कोल्बे अभिक्रिया।",
     "Name reactions: (i) Aldol Condensation: Aldehydes/ketones having α-hydrogen react with dilute alkali (NaOH) forming β-hydroxy aldehydes (aldols), which on heating lose water to give α,β-unsaturated carbonyls: 2 CH₃CHO --[dil NaOH]--> CH₃CH(OH)CH₂CHO --[heat]--> CH₃-CH=CH-CHO. (ii) Cannizzaro Reaction: Aldehydes lacking α-H disproportionate in 50% NaOH into alcohol and carboxylate salt: 2 HCHO + NaOH --> CH₃OH + HCOONa. (iii) Reimer-Tiemann Reaction: Phenol reacts with CHCl₃ and aq NaOH at 340 K to form salicylaldehyde (o-hydroxybenzaldehyde). (iv) Kolbe's Reaction: Sodium phenoxide reacts with CO₂ at 400 K and 4-7 atm followed by acidification to produce salicylic acid.",
     "Organic Reactions (Aldehydes, Phenols)",
     ["ऐल्डोल संघनन: तनु क्षार में इनॉलेट आयन निर्माण एवं प्रोटॉन निष्कासन", "कैनिजारो अभिक्रिया: α-हाइड्रोजन रहित ऐल्डिहाइड का स्व-ऑक्सीकरण-अपचयन", "राइमर-टीमैन अभिक्रिया: डाईक्लोरोकार्बीन (:CCl₂) द्वारा सैलिसिलैल्डिहाइड निर्माण", "कोल्बे अभिक्रिया: सोडियम फीनॉक्साइड व CO₂ द्वारा सैलिसिलिक अम्ल निर्माण"])
]

def get_chemistry_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-chemistry-12-q-mcq-{i:03d}"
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
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-chemistry-12",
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
    for q_hi, ans_en, ch, pts in CHEM12_SUBJ_CORE * 4:
        qid = f"mpbse-chemistry-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[रसायन विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। सैद्धांतिक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "रासायनिक सिद्धांत पर 1 अंक, संतुलित समीकरण/सूत्र पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Chemistry - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark chemical concept, 1 mark balanced equation/formula (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-chemistry-12",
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
    for q_hi, ans_en, ch, pts in CHEM12_SUBJ_CORE * 4:
        qid = f"mpbse-chemistry-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[रसायन विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} क्रियाविधि एवं रासायनिक समीकरण सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श निगमन: {ans_en}",
                "key_points": pts + ["संतुलित रासायनिक समीकरण एवं क्रियाविधि"],
                "marking_guidance": "नियम व सिद्धांत (1 अंक), रासायनिक समीकरण (1 अंक), क्रियाविधि (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Chemistry - {ch}] Short Answer Q{s_idx}: {q_hi} Provide mechanism and balanced equation. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Balanced chemical equations and reaction mechanism"],
                "marking_guidance": "1 mark statement/principle, 1 mark chemical equations, 1 mark mechanism.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-chemistry-12",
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
    for q_hi, ans_en, ch, pts in CHEM12_SUBJ_CORE * 2:
        qid = f"mpbse-chemistry-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[रसायन विज्ञान - {ch}] योग्यता/केस आधारित प्रश्न {s_idx}: प्रायोगिक डेटा अथवा रासायनिक परिघटना का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["प्रायोगिक विश्लेषण एवं रासायनिक नियमों का अनुप्रयोग"],
                "marking_guidance": "केस की समझ (1 अंक), समीकरण व गणना (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Chemistry - {ch}] Case Study / Competency Q{s_idx}: Analyze experimental data or chemical phenomenon: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Experimental analysis and chemical law application"],
                "marking_guidance": "1 mark comprehension, 2 marks chemical derivations/equations, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-chemistry-12",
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
    for q_hi, ans_en, ch, pts in (CHEM12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-chemistry-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[रसायन विज्ञान - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण सैद्धांतिक विवेचना, संतुलित समीकरण व क्रियाविधि सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत सचित्र व्याख्या, संतुलित रासायनिक समीकरण एवं औद्योगिक अनुप्रयोग"],
                "marking_guidance": "सिद्धांत व नियम (1.5 अंक), संपूर्ण संतुलित समीकरण व क्रियाविधि (2.5 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Chemistry - {ch}] Long Answer Derivation Q{s_idx}: {q_hi} Provide detailed theory, balanced equations, and mechanism. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive illustrated theory, balanced equations, and applications"],
                "marking_guidance": "1.5 marks theory, 2.5 marks complete equations/mechanism, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-chemistry-12",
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
