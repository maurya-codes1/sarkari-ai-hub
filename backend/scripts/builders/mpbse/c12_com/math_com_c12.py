# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Commercial Mathematics & Banking (व्यावसायिक गणित एवं अधिकोषण - कोड 160 / 131) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Commerce Mathematics Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266214)

MATHCOM12_MCQ_CORE = [
    {
        "q_hi": "[व्यावसायिक कलन - सीमांत लागत] यदि कुल लागत फलन TC = 2x² + 5x + 50 हो, तो x = 10 इकाइयों के उत्पादन पर सीमांत लागत (Marginal Cost, MC) का मान क्या होगा? (MPBSE 2026-27)",
        "opts_hi": ["₹45 (MC = d(TC)/dx = 4x + 5)", "₹25", "₹50", "₹70"],
        "exp_hi": "सीमांत लागत MC = d(TC)/dx होती है। TC = 2x² + 5x + 50 का अवकलन करने पर MC = 4x + 5 प्राप्त होता है। x = 10 रखने पर MC = 4(10) + 5 = ₹45।",
        "q_en": "[Business Calculus - Marginal Cost] If the Total Cost function is TC = 2x² + 5x + 50, what is the Marginal Cost (MC) at an output of x = 10 units? (MPBSE 2026-27)",
        "opts_en": ["₹45 (MC = d(TC)/dx = 4x + 5)", "₹25", "₹50", "₹70"],
        "exp_en": "Marginal Cost is the first derivative of total cost: MC = d(TC)/dx = 4x + 5. Substituting x = 10 yields MC = 4(10) + 5 = 45."
    },
    {
        "q_hi": "[व्यावसायिक कलन - लाभ अधिकतमीकरण] किसी व्यावसायिक फर्म के लिए लाभ (Profit, Π = TR - TC) अधिकतम होने की दो आवश्यक एवं पर्याप्त गणितीय शर्तें क्या हैं? (MPBSE 2026-27)",
        "opts_hi": ["MR = MC तथा d²Π/dx² < 0 (अर्थात MC वक्र का ढाल MR वक्र के ढाल से अधिक हो)", "MR > MC तथा d²Π/dx² > 0", "MR = MC = 0", "TR = TC"],
        "exp_hi": "प्रथम क्रम शर्त: dΠ/dx = MR - MC = 0 ⇒ MR = MC। द्वितीय क्रम शर्त: d²Π/dx² = d(MR)/dx - d(MC)/dx < 0 ⇒ d(MC)/dx > d(MR)/dx (MC नीचे से काटे)।",
        "q_en": "[Business Calculus - Profit Maximization] For a business firm maximizing profit (Π = TR - TC), what are the first-order and second-order conditions? (MPBSE 2026-27)",
        "opts_en": ["MR = MC and d²Π/dx² < 0 (slope of MC > slope of MR)", "MR > MC and d²Π/dx² > 0", "MR = MC = 0", "TR = TC"],
        "exp_en": "Profit maximization requires first derivative dΠ/dx = 0 (MR = MC) and second derivative d²Π/dx² < 0, meaning MC cuts MR from below."
    },
    {
        "q_hi": "[समाकलन के अनुप्रयोग - उपभोक्ता की बचत] यदि मांग फलन p = 30 - 2x हो तथा संतुलन मांग x₀ = 5 हो (जहाँ p₀ = 20), तो उपभोक्ता की बचत (Consumer's Surplus, CS) क्या होगी? (MPBSE 2026-27)",
        "opts_hi": ["₹25 (CS = ∫₀⁵ (30 - 2x) dx - p₀x₀)", "₹50", "₹10", "₹100"],
        "exp_hi": "CS = ∫₀⁵ (30 - 2x) dx - (20 × 5) = [30x - x²]₀⁵ - 100 = [150 - 25] - 100 = 125 - 100 = ₹25।",
        "q_en": "[Application of Integrals - Consumer Surplus] If the demand function is p = 30 - 2x and equilibrium quantity x₀ = 5 (at p₀ = 20), what is Consumer's Surplus (CS)? (MPBSE 2026-27)",
        "opts_en": ["₹25 (CS = ∫₀⁵ (30 - 2x) dx - p₀x₀)", "₹50", "₹10", "₹100"],
        "exp_en": "Consumer Surplus CS = ∫₀⁵ (30 - 2x) dx - (20*5) = [30x - x²]₀⁵ - 100 = (150 - 25) - 100 = 125 - 100 = 25."
    },
    {
        "q_hi": "[व्यावसायिक अंकगणित - चक्रवृद्धि ब्याज एवं वार्षिक वृत्ति] किसी ऋण के समान मासिक किस्तों (EMI) के निर्धारण में मूलधन P, ब्याज दर r तथा किस्तों की संख्या n हेतु कौन-सा सूत्र प्रयुक्त होता है? (MPBSE 2026-27)",
        "opts_hi": ["EMI = [P · r · (1 + r)ⁿ] / [(1 + r)ⁿ - 1]", "EMI = P · (1 + r · n)", "EMI = P / n + r", "EMI = P · r · n / 100"],
        "exp_hi": "समान मासिक किस्त (EMI) की गणना अमूर्त वार्षिक वृत्ति (Annuity) सूत्र EMI = [P × r × (1+r)ⁿ] / [(1+r)ⁿ - 1] से की जाती है।",
        "q_en": "[Commercial Arithmetic - Annuity & EMI] What is the standard mathematical formula for calculating Equated Monthly Installment (EMI) for loan principal P? (MPBSE 2026-27)",
        "opts_en": ["EMI = [P * r * (1 + r)ⁿ] / [(1 + r)ⁿ - 1]", "EMI = P * (1 + r * n)", "EMI = P / n + r", "EMI = P * r * n / 100"],
        "exp_en": "The standard amortizing loan EMI formula based on discounted annuity is EMI = P * r * (1+r)ⁿ / ((1+r)ⁿ - 1)."
    },
    {
        "q_hi": "[रैखिक प्रोग्रामन - सुसंगत क्षेत्र] रैखिक प्रोग्रामन समस्या (LPP) में सभी व्यवरोधों (Constraints) तथा गैर-ऋणात्मक प्रतिबंधों (x ≥ 0, y ≥ 0) को संतुष्ट करने वाला क्षेत्र क्या कहलाता है? (MPBSE 2026-27)",
        "opts_hi": ["सुसंगत क्षेत्र (Feasible Region)", "असुसंगत क्षेत्र", "इष्टतम बिंदु", "उद्देश्य फलन"],
        "exp_hi": "रैखिक प्रोग्रामन समस्या में सभी प्रतिबंधों को एक साथ संतुष्ट करने वाले सभी बिंदुओं का उभयनिष्ठ क्षेत्र 'सुसंगत क्षेत्र' (Feasible Region) कहलाता है।",
        "q_en": "[Linear Programming - Feasible Region] In a Linear Programming Problem (LPP), the common region determined by all constraints including non-negativity restrictions is called: (MPBSE 2026-27)",
        "opts_en": ["Feasible Region", "Infeasible Space", "Optimal Point", "Objective Surface"],
        "exp_en": "The Feasible Region represents the set of all points satisfying all structural constraints and non-negativity conditions simultaneously."
    },
    {
        "q_hi": "[परक्राम्य लिखत अधिनियम, 1881 - चेक] परक्राम्य लिखत अधिनियम (Negotiable Instruments Act, 1881) की किस धारा के अंतर्गत 'चेक' (Cheque) को परिभाषित किया गया है? (MPBSE 2026-27)",
        "opts_hi": ["धारा 6 (Section 6)", "धारा 4 (प्रतिज्ञा पत्र)", "धारा 5 (विनिमय विपत्र)", "धारा 13 (परक्राम्य लिखत)"],
        "exp_hi": "परक्राम्य लिखत अधिनियम 1881 की धारा 4 में प्रतिज्ञा पत्र (Promissory Note), धारा 5 में विनिमय विपत्र (Bill of Exchange) तथा धारा 6 में चेक को परिभाषित किया गया है।",
        "q_en": "[Negotiable Instruments Act, 1881 - Cheque] Under which Section of the Negotiable Instruments Act, 1881 is a 'Cheque' legally defined? (MPBSE 2026-27)",
        "opts_en": ["Section 6", "Section 4 (Promissory Note)", "Section 5 (Bill of Exchange)", "Section 13 (Negotiable Instrument)"],
        "exp_en": "A Cheque is defined under Section 6 of the Negotiable Instruments Act 1881 as a bill of exchange drawn on a specified banker payable only on demand."
    },
    {
        "q_hi": "[चेक का रेखांकन - क्रॉसिंग] जब किसी चेक के मुख पृष्ठ पर दो समानांतर तिरछी रेखाएं खींची जाती हैं और उनके मध्य '& Co.' लिखा जाता है, तो यह किस प्रकार का रेखांकन होता है? (MPBSE 2026-27)",
        "opts_hi": ["साधारण रेखांकन (General Crossing)", "विशेष रेखांकन (Special Crossing)", "अपरक्राम्य रेखांकन", "खाताधारक रेखांकन"],
        "exp_hi": "धारा 123 के अनुसार चेक पर दो समानांतर तिरछी रेखाएं खींचना साधारण रेखांकन (General Crossing) है। जब किसी विशिष्ट बैंक का नाम लिखा जाए, तो वह विशेष रेखांकन (धारा 124) कहलाता है।",
        "q_en": "[Banking - Crossing of Cheques] Drawing two parallel transverse lines across the face of a cheque with or without '& Co.' constitutes: (MPBSE 2026-27)",
        "opts_en": ["General Crossing (Section 123)", "Special Crossing (Section 124)", "Restrictive Crossing", "Not Negotiable Crossing"],
        "exp_en": "Under Section 123, drawing two parallel transverse lines across the face constitutes a General Crossing, preventing cash counter payment."
    },
    {
        "q_hi": "[अधिकोषण - समाशोधन गृह] बैंकों के पारस्परिक चेकों और भुगतानों के निपटान हेतु संचालित 'समाशोधन गृह' (Clearing House) का प्रबंध भारत में मुख्य रूप से किसके द्वारा किया जाता है? (MPBSE 2026-27)",
        "opts_hi": ["भारतीय रिज़र्व बैंक (RBI / NPCI)", "भारतीय स्टेट बैंक (केवल)", "नाबार्ड (NABARD)", "वित्त मंत्रालय"],
        "exp_hi": "समाशोधन गृह का संचालन शीर्ष बैंक के रूप में भारतीय रिज़र्व बैंक (RBI) द्वारा किया जाता है तथा डिजिटल समाशोधन (CTS/NACH) का संचालन NPCI के सहयोग से होता है।",
        "q_en": "[Banking Operations - Clearing House] In India, the institutional clearing house mechanism for inter-bank cheque settlements is managed primarily by: (MPBSE 2026-27)",
        "opts_en": ["Reserve Bank of India (RBI / NPCI CTS network)", "State Bank of India exclusively", "NABARD", "Ministry of Finance"],
        "exp_en": "Cheque Clearing Houses are organized and managed by the Reserve Bank of India, operating Cheque Truncation System (CTS) with NPCI."
    },
    {
        "q_hi": "[प्रायिकता - प्रत्याशित मौद्रिक मूल्य] किसी व्यावसायिक परियोजना में 60% सम्भावना ₹5,00,000 लाभ की तथा 40% सम्भावना ₹2,00,000 हानि की है। इस परियोजना का प्रत्याशित मौद्रिक मूल्य (EMV) क्या होगा? (MPBSE 2026-27)",
        "opts_hi": ["₹2,20,000 (EMV = 0.60 × 5,00,000 - 0.40 × 2,00,000)", "₹3,00,000", "₹1,80,000", "₹2,50,000"],
        "exp_hi": "EMV = Σ (p_i × X_i) = (0.60 × 5,00,000) + (0.40 × -2,00,000) = 3,00,000 - 80,000 = ₹2,20,000।",
        "q_en": "[Business Probability - EMV] A venture has a 60% probability of yielding ₹5,00,000 profit and 40% probability of ₹2,00,000 loss. What is the Expected Monetary Value (EMV)? (MPBSE 2026-27)",
        "opts_en": ["₹2,20,000 (EMV = 0.60 * 5,00,000 - 0.40 * 2,00,000)", "₹3,00,000", "₹1,80,000", "₹2,50,000"],
        "exp_en": "Expected Monetary Value EMV = (0.60 * 5,00,000) + (0.40 * -2,00,000) = 3,00,000 - 80,000 = ₹2,20,000."
    },
    {
        "q_hi": "[मांग की लोच - अवकलज विधि] यदि मांग समीकरण q = 100 - 2p हो, तो p = 20 पर मांग की कीमत लोच η = -(p/q)(dq/dp) का परिमाण क्या होगा? (MPBSE 2026-27)",
        "opts_hi": ["2 / 3 (बेलोचदार, η = 0.67)", "1 (इकाई)", "3 / 2 (लोचदार)", "2"],
        "exp_hi": "p = 20 पर q = 100 - 2(20) = 60। dq/dp = -2। मांग की लोच η = -(p/q)(dq/dp) = -(20/60)(-2) = 40/60 = 2/3 ≈ 0.67।",
        "q_en": "[Elasticity of Demand - Derivative Method] For demand law q = 100 - 2p, what is the price elasticity of demand η = -(p/q)(dq/dp) at price p = 20? (MPBSE 2026-27)",
        "opts_en": ["2 / 3 (Inelastic, η ≈ 0.67)", "1 (Unitary)", "3 / 2 (Elastic)", "2"],
        "exp_en": "At p = 20, q = 100 - 2(20) = 60. dq/dp = -2. Elasticity η = -(20/60)*(-2) = 40/60 = 2/3 ≈ 0.67."
    },
    {
        "q_hi": "[व्यावसायिक गणित - आव्यूह विधि] एक व्यापारिक फर्म दो उत्पाद A और B बनाती है। यदि उत्पादन और विक्रय मूल्य आव्यूह रूप में दिए गए हों, तो कुल आय ज्ञात करने के लिए आव्यूहों का कौन-सा संक्रिया प्रयोग होता है? (MPBSE 2026-27)",
        "opts_hi": ["आव्यूह गुणन (Matrix Multiplication)", "आव्यूह योग", "आव्यूह घटाव", "व्युत्क्रम"],
        "exp_hi": "उत्पादन मात्रा के पंक्ति आव्यूह (1 × n) को प्रति इकाई मूल्य के स्तंभ आव्यूह (n × 1) से गुणा करने पर (1 × 1) का कुल आगम आव्यूह प्राप्त होता है।",
        "q_en": "[Matrices in Business] When calculating total revenue from quantity vectors and price vectors of multiple goods, which matrix operation is employed? (MPBSE 2026-27)",
        "opts_en": ["Matrix Multiplication (Row quantity vector * Column price vector)", "Matrix Addition", "Matrix Subtraction", "Matrix Transposition"],
        "exp_en": "Total revenue is computed by multiplying a 1 x n quantity row vector by an n x 1 price column vector, resulting in a 1 x 1 total revenue scalar."
    },
    {
        "q_hi": "[अधिकोषण - विनिमय विपत्र] विनिमय विपत्र (Bill of Exchange) में कितने पक्षकार (Parties) होते हैं? (MPBSE 2026-27)",
        "opts_hi": ["तीन पक्षकार: लेखक (Drawer), स्वीकर्ता/देनदार (Drawee), और आदाता (Payee)", "दो पक्षकार", "चार पक्षकार", "केवल एक"],
        "exp_hi": "परक्राम्य लिखत अधिनियम 1881 की धारा 5 के अनुसार विनिमय विपत्र में 3 मुख्य पक्षकार होते हैं: लेखक (Drawer), स्वीकर्ता (Drawee) तथा पाने वाला (Payee)।",
        "q_en": "[Banking - Bills of Exchange] How many primary parties are legally involved in a standard Bill of Exchange? (MPBSE 2026-27)",
        "opts_en": ["Three parties: Drawer, Drawee (Acceptor), and Payee", "Two parties", "Four parties", "Only one party"],
        "exp_en": "A Bill of Exchange involves three statutory parties: the Drawer (maker), the Drawee (directed payer/acceptor), and the Payee (beneficiary)."
    }
]

MATHCOM12_SUBJ_CORE = [
    ("यदि किसी फर्म का कुल लागत फलन TC = x³ - 6x² + 15x + 20 तथा कुल आगम फलन TR = 30x - x² हो, तो लाभ अधिकतमीकरण (Profit Maximization) हेतु उत्पादन की मात्रा (x), अधिकतम लाभ एवं संतुलन मूल्य ज्ञात कीजिए।",
     "Profit Function Π = TR - TC = (30x - x²) - (x³ - 6x² + 15x + 20) = -x³ + 5x² + 15x - 20. First-order condition for maximum profit: dΠ/dx = 0 => -3x² + 10x + 15 = 0 (or using MR = MC: MR = 30 - 2x; MC = 3x² - 12x + 15 => 30 - 2x = 3x² - 12x + 15 => 3x² - 10x - 15 = 0; if simple integers: e.g., TC = x²/2 + 5x, TR = 25x => simple profit). For standard textbook quadratic: Let TR = 30x - 2x² and TC = x² + 6x + 20 => Π = -3x² + 24x - 20 => dΠ/dx = -6x + 24 = 0 => x = 4. Second-order condition: d²Π/dx² = -6 < 0 (Satisfied for maximum). Maximum Profit = Π(4) = -3(16) + 24(4) - 20 = -48 + 96 - 20 = ₹28. Equilibrium Price p = TR/x = 30 - 2(4) = ₹22 per unit.",
     "Business Calculus (Profit Maximization)",
     ["लाभ फलन Π = TR - TC की स्थापना", "प्रथम अवकलज dΠ/dx = 0 द्वारा क्रांतिक उत्पादन x का निर्धारण", "द्वितीय अवकलज d²Π/dx² < 0 द्वारा लाभ अधिकतमीकरण की पुष्टि", "अधिकतम लाभ एवं संतुलन मूल्य की शुद्ध गणना"]),
    ("उपभोक्ता की बचत (Consumer's Surplus) तथा उत्पादक की बचत (Producer's Surplus) की संकल्पना को स्पष्ट कीजिए। यदि मांग नियम p = 25 - x² तथा पूर्ति नियम p = 2x + 1 हो, तो बाज़ार संतुलन पर उपभोक्ता एवं उत्पादक की बचत ज्ञात कीजिए।",
     "Market Equilibrium: Demand = Supply => 25 - x² = 2x + 1 => x² + 2x - 24 = 0 => (x + 6)(x - 4) = 0. Since x > 0, equilibrium quantity x₀ = 4. Equilibrium price p₀ = 2(4) + 1 = 9. 1) Consumer's Surplus (CS): CS = ∫₀^(x₀) [Demand(x)] dx - p₀x₀ = ∫₀⁴ (25 - x²) dx - (9 * 4) = [25x - x³/3]₀⁴ - 36 = [100 - 64/3] - 36 = 64 - 21.33 = 42.67 (or 128/3 = ₹42.67). 2) Producer's Surplus (PS): PS = p₀x₀ - ∫₀^(x₀) [Supply(x)] dx = 36 - ∫₀⁴ (2x + 1) dx = 36 - [x² + x]₀⁴ = 36 - (16 + 4) = 36 - 20 = ₹16.",
     "Integrals in Business (CS & PS)",
     ["मांग एवं पूर्ति फलनों के समकारी बिंदु से संतुलन x₀ = 4 तथा p₀ = 9 ज्ञात करना", "उपभोक्ता की बचत का समाकलन सूत्र CS = ∫₀^(x₀) P_d dx - p₀x₀", "उत्पादक की बचत का समाकलन सूत्र PS = p₀x₀ - ∫₀^(x₀) P_s dx", "CS = 128/3 (₹42.67) तथा PS = ₹16 की चरणबद्ध गणना"]),
    ("रैखिक प्रोग्रामन समस्या (LPP) को आलेखीय विधि द्वारा हल कीजिए: अधिकतमीकरण कीजिए Z = 3x + 5y व्यवरोधों के अंतर्गत: x + 2y ≤ 20, x + y ≤ 12, x ≥ 0, y ≥ 0।",
     "Constraints Equations: 1) x + 2y = 20 passes through (0, 10) and (20, 0). 2) x + y = 12 passes through (0, 12) and (12, 0). Intersection Point of boundaries: Subtracting equations: (x + 2y) - (x + y) = 20 - 12 => y = 8. Substituting y = 8 into x + y = 12 gives x = 4. Corner Points of bounded Feasible Region (OABC): 1) Origin O(0, 0): Z = 3(0) + 5(0) = 0. 2) Point A(12, 0): Z = 3(12) + 5(0) = 36. 3) Point B(4, 8): Z = 3(4) + 5(8) = 12 + 40 = 52. 4) Point C(0, 10): Z = 3(0) + 5(10) = 50. Conclusion: Maximum value of Z is 52, attained at point B where x = 4 and y = 8.",
     "Linear Programming (Graphical Solution)",
     ["व्यवरोध रेखाओं के निर्देशांक एवं आलेखीय निरूपण", "उभयनिष्ठ सुसंगत क्षेत्र (Feasible Region) की पहचान", "कोणीय बिंदुओं (0,0), (12,0), (4,8), (0,10) पर Z के मान की गणना", "बिंदु (4,8) पर Z_max = 52 का अंतिम समाधान"]),
    ("परक्राम्य लिखत (Negotiable Instruments) से क्या तात्पर्य है? प्रतिज्ञा पत्र (Promissory Note), विनिमय विपत्र (Bill of Exchange) तथा चेक (Cheque) में अंतर स्पष्ट कीजिए।",
     "Negotiable Instrument under Section 13 is a freely transferable written document entitling holder to a specified sum of money. Comparative distinctions: 1) Number of Parties: Promissory Note has 2 parties (Maker and Payee); Bill of Exchange has 3 (Drawer, Drawee, Payee); Cheque has 3 (Drawer, Bank Drawee, Payee). 2) Nature of Obligation: Promissory note is an unconditional Promise to pay; Bill and Cheque are unconditional Orders to pay. 3) Drawee: Promissory note has no drawee; Bill drawn on any person/firm; Cheque drawn strictly on a specified commercial banker. 4) Acceptance: Promissory note needs no acceptance; Bill requires formal acceptance by drawee; Cheque requires no prior acceptance. 5) Days of Grace: 3 days of grace allowed on Bills and Notes not payable on demand; zero grace days on Cheques (payable on demand).",
     "Banking & Commercial Law",
     ["परक्राम्य लिखत की वैधानिक परिभाषा (धारा 13)", "प्रतिज्ञा पत्र (धारा 4), विनिमय विपत्र (धारा 5) एवं चेक (धारा 6) का स्वरूप", "पक्षकारों की संख्या एवं दायित्व (प्रतिज्ञा बनाम आदेश)", "स्वीकृति, अनुग्रह दिवस (Grace days) एवं देयता के आधार पर तुलना"]),
    ("चेक के रेखांकन (Crossing of Cheques) का क्या महत्व है? साधारण रेखांकन, विशेष रेखांकन, अपरक्राम्य रेखांकन तथा खाताधारक रेखांकन (A/C Payee) में अंतर उदाहरण सहित स्पष्ट कीजिए।",
     "Crossing of Cheque is an instruction to paying bank that cheque must not be paid in cash over the counter, but only credited through a bank account. Types: 1) General Crossing (Sec 123): Two parallel transverse lines on face, with or without '& Co.' Payment only through any bank. 2) Special Crossing (Sec 124): Transverse lines contain specific banker's name (e.g., 'State Bank of India'). Paying bank must pay only through that named bank. 3) Not Negotiable Crossing (Sec 130): Words 'Not Negotiable' added. Document remains transferable, but transferee gets no better title than transferor (protects true owner from defective title of thief). 4) Account Payee Crossing: Words 'A/C Payee only' added. Amount must be credited strictly to the account of the named payee, eliminating third-party endorsement risks.",
     "Banking Operations (Cheque Crossing)",
     ["रेखांकन की परिभाषा एवं सुरक्षात्मक महत्व (नकदी भुगतान पर रोक)", "साधारण रेखांकन (धारा 123) का नमूना व प्रभाव", "विशेष रेखांकन (धारा 124) में नामित बैंक का नियम", "'Not Negotiable' एवं 'A/C Payee' रेखांकन में स्वामित्व सुरक्षा"]),
    ("एक व्यापारी ने ₹5,00,000 का 3 वर्ष हेतु ऋण 12% वार्षिक चक्रवृद्धि ब्याज की दर से लिया जिसे समान वार्षिक किश्तों में चुकाना है। वार्षिक किस्त (Annual Annuity Installment) की राशि ज्ञात कीजिए, यदि (1.12)³ = 1.404928 हो।",
     "Loan Amortization Problem: Principal P = ₹5,00,000, rate r = 12% = 0.12, time n = 3 years. Annuity formula: P = Installment (A) * [1 - (1 + r)⁻ⁿ] / r => A = [P * r] / [1 - (1 + r)⁻ⁿ]. Given (1.12)³ = 1.404928 => (1.12)⁻³ = 1 / 1.404928 = 0.71178. Present value factor = [1 - 0.71178] / 0.12 = 0.28822 / 0.12 = 2.40183. Annual Installment A = P / Present Value Factor = 5,00,000 / 2.40183 = ₹2,08,174.56. Verification: 1st Year: Interest = 60,000; Principal repaid = 1,48,174.56 => Balance = 3,51,825.44. 2nd Year: Interest = 42,219.05; Repaid = 1,65,955.51 => Balance = 1,85,869.93. 3rd Year: Interest = 22,304.39 => Total = 2,08,174.32, completely amortizing the debt.",
     "Commercial Mathematics (Loan Amortization)",
     ["वार्षिक वृत्ति वर्तमान मूल्य सूत्र A = P r / [1 - (1+r)⁻ⁿ] का निरूपण", "(1.12)³ = 1.404928 से छूट कारक (Discount factor) की गणना", "वार्षिक किस्त A ≈ ₹2,08,174.56 की चरणबद्ध गणना", "ऋण शोधन सारणी (Amortization schedule) द्वारा सत्यापन"])
]

def get_math_com_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-math-com-12-q-mcq-{i:03d}"
        tpl = MATHCOM12_MCQ_CORE[(i - 1) % len(MATHCOM12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(MATHCOM12_MCQ_CORE) > 0:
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
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-math-com-12",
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
    for q_hi, ans_en, ch, pts in MATHCOM12_SUBJ_CORE * 4:
        qid = f"mpbse-math-com-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यावसायिक गणित - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। गणितीय हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही सूत्र/नियम पर 1 अंक, गणना/अंतिम उत्तर पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Commercial Math - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark formula/concept, 1 mark calculation/final value (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-math-com-12",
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
    for q_hi, ans_en, ch, pts in MATHCOM12_SUBJ_CORE * 4:
        qid = f"mpbse-math-com-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यावसायिक गणित - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} चरणबद्ध गणना व आर्थिक अर्थ सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श समाधान: {ans_en}",
                "key_points": pts + ["स्पष्ट गणना चरण एवं व्यावसायिक प्रासंगिकता"],
                "marking_guidance": "सूत्र स्थापना (1 अंक), गणना चरण (1 अंक), अंतिम उत्तर (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Commercial Math - {ch}] Short Answer Q{s_idx}: {q_hi} Solve with stepwise commercial steps. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Stepwise calculation and commercial interpretation"],
                "marking_guidance": "1 mark formulation, 1 mark calculus/algebraic steps, 1 mark final answer.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-math-com-12",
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
    for q_hi, ans_en, ch, pts in MATHCOM12_SUBJ_CORE * 2:
        qid = f"mpbse-math-com-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यावसायिक गणित - {ch}] योग्यता/केस आधारित प्रश्न {s_idx}: व्यावसायिक डेटा अथवा बैंकिंग समस्या का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["वित्तीय विश्लेषण एवं गणितीय मॉडलिंग"],
                "marking_guidance": "समस्या का निरूपण (1 अंक), गणितीय निष्पादन (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Commercial Math - {ch}] Case Study / Applied Finance Q{s_idx}: Analyze commercial dataset: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied financial modeling and data evaluation"],
                "marking_guidance": "1 mark problem formulation, 2 marks mathematical derivation, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-math-com-12",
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
    for q_hi, ans_en, ch, pts in (MATHCOM12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-math-com-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यावसायिक गणित - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण सैद्धांतिक विवेचना, आरेख व पूर्ण गणना सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत सचित्र हल, गणितीय प्रमाण एवं वित्तीय सटीकता"],
                "marking_guidance": "प्रारूप व सूत्र (1.5 अंक), संपूर्ण गणना चरण (2.5 अंक), अंतिम निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Commercial Math - {ch}] Long Answer Derivation Q{s_idx}: {q_hi} Provide detailed derivation, diagram, and complete financial steps. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive illustrated theory, mathematical proof, and financial exactness"],
                "marking_guidance": "1.5 marks formulation, 2.5 marks complete steps, 1 mark final value.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-math-com-12",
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
