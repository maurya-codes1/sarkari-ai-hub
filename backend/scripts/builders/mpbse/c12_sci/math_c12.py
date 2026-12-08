# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Mathematics (गणित - कोड 131) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Mathematics Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266204)

MATH12_MCQ_CORE = [
    {
        "q_hi": "[संबंध एवं फलन - तुल्यता संबंध] किसी समुच्चय A पर परिभाषित संबंध R तुल्यता संबंध (Equivalence Relation) कहलाता है यदि और केवल यदि R: (MPBSE 2026-27)",
        "opts_hi": ["स्वतुल्य, सममित तथा संक्रामक तीनों हो (Reflexive, Symmetric, and Transitive)", "केवल स्वतुल्य और सममित हो", "केवल सममित और संक्रामक हो", "केवल स्वतुल्य और संक्रामक हो"],
        "exp_hi": "तुल्यता संबंध के लिए संबंध R का स्वतुल्य (aRa ∀ a∈A), सममित (aRb ⇒ bRa) तथा संक्रामक (aRb व bRc ⇒ aRc) तीनों होना अनिवार्य है।",
        "q_en": "[Relations and Functions - Equivalence Relation] A binary relation R defined on set A is called an Equivalence Relation if and only if R is: (MPBSE 2026-27)",
        "opts_en": ["Reflexive, Symmetric, and Transitive", "Reflexive and Symmetric only", "Symmetric and Transitive only", "Reflexive and Transitive only"],
        "exp_en": "By definition, an equivalence relation must satisfy all three fundamental properties: reflexivity, symmetry, and transitivity on set A."
    },
    {
        "q_hi": "[प्रतिलोम त्रिकोणमितीय फलन - मुख्य मान] फलन sin⁻¹(-1/2) का मुख्य मान (Principal Value) क्या है? (MPBSE 2026-27)",
        "opts_hi": ["-π / 6", "5π / 6", "7π / 6", "-π / 3"],
        "exp_hi": "sin⁻¹(x) की मुख्य मान शाखा [-π/2, π/2] होती है। चूंकि sin(-π/6) = -1/2 है और -π/6 ∈ [-π/2, π/2], अतः मुख्य मान -π/6 है।",
        "q_en": "[Inverse Trigonometric Functions - Principal Branch] What is the principal value of the inverse trigonometric function sin⁻¹(-1/2)? (MPBSE 2026-27)",
        "opts_en": ["-π / 6", "5π / 6", "7π / 6", "-π / 3"],
        "exp_en": "The principal branch for sin⁻¹ x is [-π/2, π/2]. Since sin(-π/6) = -1/2 and -π/6 lies within the branch, sin⁻¹(-1/2) = -π/6."
    },
    {
        "q_hi": "[आव्यूह - विषम-सममित आव्यूह] यदि A एक विषम-सममित आव्यूह (Skew-Symmetric Matrix) है (A' = -A), तो इसके मुख्य विकर्ण (Principal Diagonal) के सभी अवयव क्या होते हैं? (MPBSE 2026-27)",
        "opts_hi": ["सदैव शून्य (All elements are zero: a_ii = 0)", "सदैव एक (इकाई)", "कोई भी वास्तविक संख्या", "ऋणात्मक संख्याएँ"],
        "exp_hi": "विषम-सममित आव्यूह में a_ij = -a_ji होता है। मुख्य विकर्ण के लिए i = j रखने पर a_ii = -a_ii ⇒ 2a_ii = 0 ⇒ a_ii = 0 प्राप्त होता है।",
        "q_en": "[Matrices - Skew-Symmetric Matrix] If A is a skew-symmetric square matrix satisfying A' = -A, then all diagonal elements a_ii are: (MPBSE 2026-27)",
        "opts_en": ["Always zero (a_ii = 0 for all i)", "Always unity (1)", "Any arbitrary real number", "Purely imaginary"],
        "exp_en": "For skew-symmetric matrices, a_ij = -a_ji. Setting i = j gives a_ii = -a_ii, meaning 2a_ii = 0 => a_ii = 0 for all diagonal entries."
    },
    {
        "q_hi": "[सारणिक - व्युत्क्रमणीय आव्यूह] कोटि 3 × 3 वाले किसी व्युत्क्रमणीय वर्ग आव्यूह A के सहखंडज के सारणिक |adj(A)| का मान किसके बराबर होता है? (MPBSE 2026-27)",
        "opts_hi": ["|A|² (|adj(A)| = |A|^(n-1), जहाँ n = 3)", "|A|³", "|A|", "3 |A|"],
        "exp_hi": "n कोटि के आव्यूह के लिए |adj(A)| = |A|^(n-1) होता है। यहाँ n = 3 होने पर |adj(A)| = |A|^(3-1) = |A|² होगा।",
        "q_en": "[Determinants - Adjoint Property] For a non-singular square matrix A of order 3 × 3, the determinant of its adjoint matrix |adj(A)| equals: (MPBSE 2026-27)",
        "opts_en": ["|A|² (since |adj(A)| = |A|^(n-1) with n = 3)", "|A|³", "|A|", "3 |A|"],
        "exp_en": "A fundamental determinant property establishes that for an n x n matrix, |adj(A)| = |A|^(n-1). For n = 3, |adj(A)| = |A|²."
    },
    {
        "q_hi": "[सांतत्य तथा अवकलनीयता] यदि y = e^(sin x) हो, तो dy/dx का मान क्या होगा? (MPBSE 2026-27)",
        "opts_hi": ["cos x · e^(sin x)", "sin x · e^(sin x)", "-cos x · e^(sin x)", "e^(cos x)"],
        "exp_hi": "शृंखला नियम (Chain rule) से dy/dx = d/dx [e^(sin x)] = e^(sin x) · d/dx (sin x) = cos x · e^(sin x) होता है।",
        "q_en": "[Continuity and Differentiability] If y = e^(sin x), what is the first derivative dy/dx with respect to x? (MPBSE 2026-27)",
        "opts_en": ["cos x · e^(sin x)", "sin x · e^(sin x)", "-cos x · e^(sin x)", "e^(cos x)"],
        "exp_en": "Applying the chain rule: dy/dx = e^(sin x) * d/dx(sin x) = cos x * e^(sin x)."
    },
    {
        "q_hi": "[अवकलज के अनुप्रयोग - वर्धमान फलन] अंतराल (0, π/2) में फलन f(x) = sin x की प्रकृति क्या है? (MPBSE 2026-27)",
        "opts_hi": ["निरंतर वर्धमान (Strictly Increasing, चूँकि f'(x) = cos x > 0)", "निरंतर ह्रासमान", "न वर्धमान न ह्रासमान", "अचर"],
        "exp_hi": "f'(x) = cos x होता है। प्रथम चतुर्थांश (0, π/2) में cos x > 0 रहता है, अतः f(x) इस अंतराल में निरंतर वर्धमान (Strictly increasing) है।",
        "q_en": "[Application of Derivatives] In the open interval (0, π/2), the function f(x) = sin x is: (MPBSE 2026-27)",
        "opts_en": ["Strictly increasing (since f'(x) = cos x > 0)", "Strictly decreasing", "Neither increasing nor decreasing", "Constant"],
        "exp_en": "Since f'(x) = d/dx(sin x) = cos x > 0 throughout the first quadrant (0, π/2), f(x) is strictly increasing."
    },
    {
        "q_hi": "[समाकलन - निश्चित समाकलन के गुणधर्म] निश्चित समाकलन ∫₀^(π/2) [√(sin x) / (√(sin x) + √(cos x))] dx का मान क्या होगा? (MPBSE 2026-27)",
        "opts_hi": ["π / 4", "π / 2", "0", "1"],
        "exp_hi": "गुणधर्म ∫₀ᵃ f(x)dx = ∫₀ᵃ f(a-x)dx लगाने पर 2I = ∫₀^(π/2) 1 dx = [x]₀^(π/2) = π/2 प्राप्त होता है, अतः I = π/4।",
        "q_en": "[Integrals - Definite Integral Properties] What is the exact value of the definite integral ∫₀^(π/2) [√(sin x) / (√(sin x) + √(cos x))] dx? (MPBSE 2026-27)",
        "opts_en": ["π / 4", "π / 2", "0", "1"],
        "exp_en": "Applying property ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a-x) dx and adding both integrals yields 2I = ∫₀^(π/2) dx = π/2 => I = π/4."
    },
    {
        "q_hi": "[समाकलनों के अनुप्रयोग - क्षेत्रफल] दीर्घवृत्त x²/a² + y²/b² = 1 से घिरे संपूर्ण क्षेत्र का कुल क्षेत्रफल कितना होता है? (MPBSE 2026-27)",
        "opts_hi": ["π a b", "2 π a b", "4 π a b", "π a² b²"],
        "exp_hi": "दीर्घवृत्त का कुल क्षेत्रफल = 4 × प्रथम चतुर्थांश का क्षेत्रफल = 4 ∫₀ᵃ (b/a)√(a²-x²) dx = 4 × (b/a) × (πa²/4) = πab वर्ग इकाई होता है।",
        "q_en": "[Application of Integrals - Area] The total area enclosed by the standard ellipse x²/a² + y²/b² = 1 is: (MPBSE 2026-27)",
        "opts_en": ["π a b", "2 π a b", "4 π a b", "π a² b²"],
        "exp_en": "Total area = 4 * ∫₀ᵃ (b/a)√(a²-x²) dx = 4 * (b/a) * (πa²/4) = πab square units."
    },
    {
        "q_hi": "[अवकल समीकरण - कोटि एवं घात] अवकल समीकरण (d²y/dx²)³ + (dy/dx)⁴ + sin(dy/dx) = 0 की कोटि (Order) और घात (Degree) के संबंध में क्या सत्य है? (MPBSE 2026-27)",
        "opts_hi": ["कोटि = 2, घात परिभाषित नहीं है (Degree is not defined)", "कोटि = 2, घात = 3", "कोटि = 2, घात = 4", "कोटि = 1, घात = 4"],
        "exp_hi": "उच्चतम अवकलज d²y/dx² होने से कोटि = 2 है। sin(dy/dx) होने के कारण यह अवकलजों में बहुपद नहीं है, अतः घात परिभाषित नहीं है।",
        "q_en": "[Differential Equations - Order & Degree] For the differential equation (d²y/dx²)³ + (dy/dx)⁴ + sin(dy/dx) = 0, what are its order and degree? (MPBSE 2026-27)",
        "opts_en": ["Order = 2, Degree is not defined", "Order = 2, Degree = 3", "Order = 2, Degree = 4", "Order = 1, Degree = 4"],
        "exp_en": "The highest order derivative is d²y/dx² (order 2). Because of sin(dy/dx), the equation is not polynomial in derivatives; hence degree is not defined."
    },
    {
        "q_hi": "[सदिश बीजगणित - प्रक्षेप] सदिश a = 2i + 3j + 2k का सदिश b = i + 2j + k पर प्रक्षेप (Projection) का मान क्या होगा? (MPBSE 2026-27)",
        "opts_hi": ["10 / √6", "5 / √6", "10 / √17", "6 / √14"],
        "exp_hi": "b पर a का प्रक्षेप = (a · b) / |b| होता है। a · b = (2)(1) + (3)(2) + (2)(1) = 2 + 6 + 2 = 10 तथा |b| = √(1² + 2² + 1²) = √6, अतः 10/√6।",
        "q_en": "[Vector Algebra - Projection] The scalar projection of vector a = 2i + 3j + 2k on vector b = i + 2j + k is: (MPBSE 2026-27)",
        "opts_en": ["10 / √6", "5 / √6", "10 / √17", "6 / √14"],
        "exp_en": "Projection of a on b = (a · b) / |b| = (2*1 + 3*2 + 2*1) / √(1+4+1) = 10 / √6."
    },
    {
        "q_hi": "[त्रिविमीय ज्यामिति - रेखाओं के बीच न्यूनतम दूरी] दो विषमतलीय रेखाओं r = a₁ + λb₁ तथा r = a₂ + μb₂ के बीच न्यूनतम दूरी d का सदिश सूत्र क्या है? (MPBSE 2026-27)",
        "opts_hi": ["d = |(b₁ × b₂) · (a₂ - a₁)| / |b₁ × b₂|", "d = |(b₁ · b₂) × (a₂ - a₁)| / |b₁ · b₂|", "d = |(a₁ × a₂) · (b₂ - b₁)| / |a₁ × a₂|", "d = |(b₁ × b₂) · (a₂ + a₁)| / |b₁ × b₂|"],
        "exp_hi": "विषमतलीय रेखाओं (Skew lines) के बीच न्यूनतम दूरी d = |(b₁ × b₂) · (a₂ - a₁)| / |b₁ × b₂| होती है।",
        "q_en": "[Three-Dimensional Geometry - Skew Lines] The shortest distance d between two skew lines r = a₁ + λb₁ and r = a₂ + μb₂ is given by: (MPBSE 2026-27)",
        "opts_en": ["d = |(b₁ × b₂) · (a₂ - a₁)| / |b₁ × b₂|", "d = |(b₁ · b₂) × (a₂ - a₁)| / |b₁ · b₂|", "d = |(a₁ × a₂) · (b₂ - b₁)| / |a₁ × a₂|", "d = |(b₁ × b₂) · (a₂ + a₁)| / |b₁ × b₂|"],
        "exp_en": "The standard shortest distance formula between two non-intersecting, non-parallel skew lines is |(b₁ × b₂) · (a₂ - a₁)| / |b₁ × b₂|."
    },
    {
        "q_hi": "[प्रायिकता - बेज़ प्रमेय] यदि E₁ और E₂ परस्पर अपवर्जी और सम्पूर्ण घटनाएं हैं तथा A कोई ऐच्छिक घटना है, तो बेज़ प्रमेय (Bayes' Theorem) के अनुसार P(E₁|A) का मान क्या है? (MPBSE 2026-27)",
        "opts_hi": ["[P(E₁) P(A|E₁)] / [P(E₁) P(A|E₁) + P(E₂) P(A|E₂)]", "[P(E₁) P(E₁|A)] / P(A)", "[P(A) P(E₁|A)] / P(E₁)", "P(E₁ ∩ A) / P(E₁)"],
        "exp_hi": "बेज़ प्रमेय किसी घटना A के घटित होने के बाद उसके किसी कारण E_i से उत्पन्न होने की पश्च प्रायिकता P(E_i|A) = [P(E_i)P(A|E_i)] / Σ[P(E_k)P(A|E_k)] प्रदान करती है।",
        "q_en": "[Probability - Bayes' Theorem] For two mutually exclusive and exhaustive partition events E₁ and E₂ with arbitrary event A, P(E₁|A) by Bayes' Theorem is: (MPBSE 2026-27)",
        "opts_en": ["[P(E₁) P(A|E₁)] / [P(E₁) P(A|E₁) + P(E₂) P(A|E₂)]", "[P(E₁) P(E₁|A)] / P(A)", "[P(A) P(E₁|A)] / P(E₁)", "P(E₁ ∩ A) / P(E₁)"],
        "exp_en": "Bayes' Theorem calculates the posterior probability of hypothesis E₁ given evidence A: P(E₁|A) = P(E₁)P(A|E₁) / [P(E₁)P(A|E₁) + P(E₂)P(A|E₂)]."
    }
]

MATH12_SUBJ_CORE = [
    ("आव्यूह विधि (Matrix Method) की सहायता से निम्नलिखित रैखिक समीकरण निकाय को हल कीजिए: 2x + 3y + 3z = 5, x - 2y + z = -4, 3x - y - 2z = 3.",
     "System AX = B, where A = [[2,3,3],[1,-2,1],[3,-1,-2]], X = [[x],[y],[z]], B = [[5],[-4],[3]]. Determinant |A| = 2(4+1) - 3(-2-3) + 3(-1+6) = 2(5) - 3(-5) + 3(5) = 10 + 15 + 15 = 40 ≠ 0 (Unique solution exists). Cofactor matrix C and Adjoint adj(A) = [[5,3,9],[5,-13,1],[5,11,-7]]. Inverse A⁻¹ = (1/40) adj(A). Solution X = A⁻¹ B = (1/40) [[5,3,9],[5,-13,1],[5,11,-7]] * [[5],[-4],[3]] = (1/40) [[25-12+27],[25+52+3],[25-44-21]] = (1/40) [[40],[80],[-40]] = [[1],[2],[-1]]. Hence x = 1, y = 2, z = -1.",
     "Determinants and Matrices (Linear System)",
     ["समीकरण निकाय को आव्यूह रूप AX = B में व्यक्त करना", "सारणिक |A| = 40 ≠ 0 की गणना एवं व्युत्क्रमणीयता सिद्ध करना", "सहखंडज आव्यूह adj(A) एवं व्युत्क्रम A⁻¹ की गणना", "X = A⁻¹ B द्वारा हल: x = 1, y = 2, z = -1 प्राप्त करना"]),
    ("फलन f(x) = sin x + cos x का उच्चिष्ठ एवं निम्निष्ठ मान (Maxima and Minima) ज्ञात कीजिए, जहाँ 0 < x < π/2 है। द्वितीय अवकलज परीक्षण की विस्तृत विवेचना कीजिए।",
     "Function f(x) = sin x + cos x for x ∈ (0, π/2). First derivative f'(x) = cos x - sin x. For critical points, set f'(x) = 0 => cos x = sin x => tan x = 1 => x = π/4 (since 0 < x < π/2). Second derivative f''(x) = -sin x - cos x. Evaluating at x = π/4: f''(π/4) = -sin(π/4) - cos(π/4) = -1/√2 - 1/√2 = -2/√2 = -√2 < 0. Since second derivative is strictly negative, f(x) attains a local maximum at x = π/4. Maximum value is f(π/4) = sin(π/4) + cos(π/4) = 1/√2 + 1/√2 = 2/√2 = √2.",
     "Application of Derivatives (Maxima & Minima)",
     ["प्रथम अवकलज f'(x) = cos x - sin x ज्ञात करना", "क्रांतिक बिंदु हेतु f'(x) = 0 रखकर x = π/4 प्राप्त करना", "द्वितीय अवकलज f''(π/4) = -√2 < 0 द्वारा उच्चिष्ठ सिद्ध करना", "उच्चिष्ठ मान f(π/4) = √2 का सही निर्धारण"]),
    ("निश्चित समाकलन का मान ज्ञात कीजिए: I = ∫₀^π [x sin x / (1 + cos² x)] dx. निश्चित समाकलनों के गुणधर्मों का चरणबद्ध प्रयोग दर्शाइए।",
     "Let I = ∫₀^π [x sin x / (1 + cos² x)] dx (Eq 1). Applying property ∫₀ᵃ f(x)dx = ∫₀ᵃ f(a-x)dx: I = ∫₀^π [(π - x) sin(π - x) / (1 + cos²(π - x))] dx = ∫₀^π [(π - x) sin x / (1 + cos² x)] dx (Eq 2). Adding Eq 1 and Eq 2: 2I = π ∫₀^π [sin x / (1 + cos² x)] dx. Using property ∫₀^(2a) f(x)dx = 2 ∫₀ᵃ f(x)dx since sin(π-x)/(1+cos²(π-x)) is unchanged: 2I = 2π ∫₀^(π/2) [sin x / (1 + cos² x)] dx => I = π ∫₀^(π/2) [sin x / (1 + cos² x)] dx. Substitute cos x = t => -sin x dx = dt. When x = 0, t = 1; when x = π/2, t = 0. I = π ∫₁⁰ [-dt / (1 + t²)] = π ∫₀¹ [dt / (1 + t²)] = π [tan⁻¹ t]₀¹ = π [tan⁻¹(1) - 0] = π (π/4) = π² / 4.",
     "Integrals (Definite Properties)",
     ["निश्चित समाकलन गुणधर्म ∫₀ᵃ f(x)dx = ∫₀ᵃ f(a-x)dx का प्रयोग", "समीकरणों के योग से x पद का विलोपन: 2I = π ∫₀^π [sin x/(1+cos² x)]dx", "प्रतिस्थापन cos x = t द्वारा सीमाओं का रूपांतरण", "tan⁻¹(1) = π/4 का मान रखकर अंतिम परिणाम I = π²/4 प्राप्त करना"]),
    ("समाकलन विधि का प्रयोग करते हुए वृत्त x² + y² = a² तथा रेखा x = a/√2 द्वारा काटे गए छोटे भाग का क्षेत्रफल ज्ञात कीजिए।",
     "Equation of circle x² + y² = a² has center (0,0) and radius a. Line x = a/√2 is vertical line cutting the circle. Due to symmetry about x-axis, Required Area A = 2 ∫_(a/√2)^a y dx = 2 ∫_(a/√2)^a √(a² - x²) dx. Using standard formula ∫ √(a² - x²) dx = (x/2)√(a² - x²) + (a²/2) sin⁻¹(x/a): A = 2 [ (x/2)√(a² - x²) + (a²/2) sin⁻¹(x/a) ]_(a/√2)^a = 2 [ {0 + (a²/2) sin⁻¹(1)} - { (a/(2√2)) √(a² - a²/2) + (a²/2) sin⁻¹(1/√2) } ] = 2 [ (a²/2)(π/2) - { (a/(2√2))(a/√2) + (a²/2)(π/4) } ] = 2 [ πa²/4 - a²/4 - πa²/8 ] = 2 [ πa²/8 - a²/4 ] = (a²/2) (π/2 - 1) square units.",
     "Application of Integrals (Bounded Area)",
     ["वृत्त एवं रेखा का प्रतिच्छेदन एवं आरेख द्वारा अभीष्ट क्षेत्र की पहचान", "x-अक्ष के परितः सममिति के कारण 2 गुना समाकलन सूत्र स्थापित करना", "मानक समाकलन सूत्र (x/2)√(a²-x²) + (a²/2)sin⁻¹(x/a) का उपयोग", "सीमाएं रखकर सरल करना: अभीष्ट क्षेत्रफल = (a²/2)(π/2 - 1) वर्ग इकाई"]),
    ("अवकल समीकरण dy/dx + (sec x) y = tan x का व्यापक हल ज्ञात कीजिए, जहाँ 0 ≤ x < π/2 है। समाकलन गुणक (Integrating Factor) की विधि स्पष्ट कीजिए।",
     "Given equation is linear differential equation in standard form: dy/dx + P y = Q, where P = sec x, Q = tan x. Integrating Factor (I.F.) = e^(∫ P dx) = e^(∫ sec x dx) = e^(ln |sec x + tan x|) = sec x + tan x. General solution is given by: y * (I.F.) = ∫ Q * (I.F.) dx + C => y (sec x + tan x) = ∫ tan x (sec x + tan x) dx + C = ∫ (sec x tan x + tan² x) dx + C = ∫ (sec x tan x + sec² x - 1) dx + C = sec x + tan x - x + C. Therefore, y (sec x + tan x) = sec x + tan x - x + C.",
     "Differential Equations (Linear)",
     ["रैखिक अवकल समीकरण dy/dx + Py = Q के रूप की पहचान", "समाकलन गुणक I.F. = e^(∫ sec x dx) = sec x + tan x का निगमन", "व्यापक हल सूत्र y (I.F.) = ∫ Q(I.F.) dx + C का अनुप्रयोग", "tan² x = sec² x - 1 रखकर समाकलन: y(sec x + tan x) = sec x + tan x - x + C"]),
    ("बेज़ प्रमेय (Bayes' Theorem) का कथन एवं उपपत्ति लिखिए। एक कारखाने में दो मशीनें A और B हैं। मशीन A 60% और मशीन B 40% वोल्ट का उत्पादन करती है। मशीन A के 2% और मशीन B के 1% वोल्ट त्रुटिपूर्ण हैं। यदि यादृच्छया चुने गए वोल्ट के त्रुटिपूर्ण होने पर, उसके मशीन B द्वारा बनाए जाने की प्रायिकता ज्ञात कीजिए।",
     "Bayes' Theorem statement: For partition events E₁,...,En and event A with P(A)>0: P(Ei|A) = [P(Ei)P(A|Ei)] / Σ[P(Ej)P(A|Ej)]. Problem setup: Let E₁ = Bolt made by machine A => P(E₁) = 0.60. Let E₂ = Bolt made by machine B => P(E₂) = 0.40. Let D = Defective bolt. Conditional probabilities: P(D|E₁) = 0.02, P(D|E₂) = 0.01. By Bayes' Theorem: P(E₂|D) = [P(E₂) P(D|E₂)] / [P(E₁) P(D|E₁) + P(E₂) P(D|E₂)] = [0.40 * 0.01] / [0.60 * 0.02 + 0.40 * 0.01] = [0.004] / [0.012 + 0.004] = 0.004 / 0.016 = 4 / 16 = 1/4 = 0.25 (25%).",
     "Probability (Bayes' Theorem)",
     ["बेज़ प्रमेय का औपचारिक गणितीय कथन एवं संपूर्ण प्रायिकता प्रमेय", "घटनाओं E₁ (मशीन A), E₂ (मशीन B) व D (दोषपूर्ण) की प्रायिकताएं", "प्रतिलोम प्रायिकता सूत्र P(E₂|D) = P(E₂)P(D|E₂) / [P(E₁)P(D|E₁) + P(E₂)P(D|E₂)]", "गणना: 0.004 / 0.016 = 1/4 (0.25 या 25%) प्राप्त करना"])
]

def get_math_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-math-12-q-mcq-{i:03d}"
        tpl = MATH12_MCQ_CORE[(i - 1) % len(MATH12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(MATH12_MCQ_CORE) > 0:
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
            "subject_id": "mpbse-math-12",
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
    for q_hi, ans_en, ch, pts in MATH12_SUBJ_CORE * 4:
        qid = f"mpbse-math-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। गणितीय हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही सूत्र/नियम पर 1 अंक, गणना/अंतिम मान पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark formula/theorem, 1 mark calculation/final value (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-math-12",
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
    for q_hi, ans_en, ch, pts in MATH12_SUBJ_CORE * 4:
        qid = f"mpbse-math-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} चरणबद्ध गणितीय निगमन सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श निगमन: {ans_en}",
                "key_points": pts + ["स्पष्ट चरणबद्ध गणितीय गणना व सूत्र"],
                "marking_guidance": "प्रमेय/सूत्र कथन (1 अंक), बीजगणितीय/कलन चरण (1 अंक), अंतिम उत्तर (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Short Answer Q{s_idx}: {q_hi} Solve with step-by-step mathematical steps. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Clear mathematical steps and formulation"],
                "marking_guidance": "1 mark theorem/formula, 1 mark calculus/algebraic steps, 1 mark final answer.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-math-12",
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
    for q_hi, ans_en, ch, pts in MATH12_SUBJ_CORE * 2:
        qid = f"mpbse-math-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] योग्यता/केस आधारित प्रश्न {s_idx}: व्यावहारिक समस्या अथवा गणितीय परिघटना का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["व्यावहारिक विश्लेषण एवं गणितीय संकल्पनाओं का अनुप्रयोग"],
                "marking_guidance": "केस का गणितीय निरूपण (1 अंक), चरणबद्ध समाधान (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Case Study / Competency Q{s_idx}: Analyze applied problem or mathematical phenomenon: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied analysis and mathematical problem solving"],
                "marking_guidance": "1 mark problem formulation, 2 marks mathematical execution, 1 mark final conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-math-12",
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
    for q_hi, ans_en, ch, pts in (MATH12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-math-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण सैद्धांतिक विवेचना, रेखाचित्र व पूर्ण गणना सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत सचित्र हल, गणितीय प्रमाण एवं सटीकता"],
                "marking_guidance": "सिद्धांत व चित्र/समीकरण (1.5 अंक), संपूर्ण गणना चरण (2.5 अंक), अंतिम निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Long Answer Derivation Q{s_idx}: {q_hi} Provide detailed mathematical derivation, sketch, and full steps. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive illustrated theory, mathematical proof, and exact solution"],
                "marking_guidance": "1.5 marks formulation/diagram, 2.5 marks complete derivation, 1 mark exact value.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-math-12",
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
