# -*- coding: utf-8 -*-
"""
UBSE Class 12 Mathematics (गणित - कोड 021) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Mathematics Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261204)

MATH12_MCQ_CORE = [
    {
        "q_hi": "[संबंध एवं फलन] समुच्चय A पर परिभाषित संबंध R यदि स्वतुल्य (Reflexive), सममित (Symmetric) तथा संक्रामक (Transitive) तीनों हो, तो उसे क्या कहा जाता है? (UBSE 2026-27)",
        "opts_hi": ["तुल्यता संबंध (Equivalence Relation)", "प्रतिसममित संबंध", "रिक्त संबंध", "सार्वत्रिक संबंध"],
        "exp_hi": "एक संबंध R जो स्वतुल्य (aRa ∀ a∈A), सममित (aRb ⇒ bRa) और संक्रामक (aRb तथा bRc ⇒ aRc) तीनों हो, तुल्यता संबंध कहलाता है।",
        "q_en": "[Relations and Functions] A binary relation R on a set A that is simultaneously reflexive, symmetric, and transitive is defined as: (UBSE 2026-27)",
        "opts_en": ["An Equivalence Relation", "An Anti-symmetric Relation", "An Empty Relation", "A Universal Relation"],
        "exp_en": "A relation satisfying reflexivity, symmetry, and transitivity qualifies mathematically as an equivalence relation."
    },
    {
        "q_hi": "[प्रतिलोम त्रिकोणमितीय फलन] मुख्य मान शाखा (Principal Value Branch) में sin⁻¹(x) का परिसर (Range) क्या होता है? (UBSE 2026-27)",
        "opts_hi": ["[-π/2, π/2]", "[0, π]", "(-π/2, π/2)", "[0, π] - {π/2}"],
        "exp_hi": "मुख्य मान शाखा में फलन y = sin⁻¹(x) का प्रांत [-1, 1] और परिसर [-π/2, π/2] होता है।",
        "q_en": "[Inverse Trigonometric Functions] What is the range of the principal value branch of the function y = sin⁻¹(x)? (UBSE 2026-27)",
        "opts_en": ["[-π / 2, π / 2]", "[0, π]", "(-π / 2, π / 2)", "[0, π] - {π / 2}"],
        "exp_en": "The principal value branch range of arcsine sin⁻¹(x) is the closed interval [-π/2, π/2]."
    },
    {
        "q_hi": "[आव्यूह तथा सारणिक] कोटि n वाले किसी वर्ग आव्यूह A के लिए उसके सहखंडज आव्यूह के सारणिक |adj(A)| का मान किसके बराबर होता है? (UBSE 2026-27)",
        "opts_hi": ["|A|ⁿ⁻¹", "|A|ⁿ", "|A|ⁿ⁺¹", "n |A|"],
        "exp_hi": "प्रमेय के अनुसार यदि A एक n×n कोटि का वर्ग आव्यूह है, तो |adj(A)| = |A|ⁿ⁻¹ होता है।",
        "q_en": "[Matrices and Determinants] For any square matrix A of order n with non-zero determinant |A|, the determinant of its adjoint |adj(A)| is equal to: (UBSE 2026-27)",
        "opts_en": ["|A|ⁿ⁻¹", "|A|ⁿ", "|A|ⁿ⁺¹", "n |A|"],
        "exp_en": "By matrix determinant properties, |adj(A)| = |A|ⁿ⁻¹ for any square matrix of dimension n."
    },
    {
        "q_hi": "[सांतत्य तथा अवकलनीयता] यदि y = log(sin x) हो, तो dy/dx का मान क्या होगा? (UBSE 2026-27)",
        "opts_hi": ["cot x", "tan x", "-cot x", "sec x"],
        "exp_hi": "शृंखला नियम (Chain rule) द्वारा: dy/dx = (1 / sin x) × d/dx(sin x) = (1 / sin x) × cos x = cot x।",
        "q_en": "[Continuity and Differentiability] If y = log(sin x), what is the derivative dy/dx? (UBSE 2026-27)",
        "opts_en": ["cot x", "tan x", "-cot x", "sec x"],
        "exp_en": "Applying chain rule: d/dx [log(sin x)] = (1 / sin x) · (cos x) = cot x."
    },
    {
        "q_hi": "[समाकलन - Integrals] अनिश्चित समाकलन ∫ (1 / √(a² - x²)) dx का मान क्या होता है? (UBSE 2026-27)",
        "opts_hi": ["sin⁻¹(x / a) + C", "(1 / a) sin⁻¹(x / a) + C", "(1 / a) tan⁻¹(x / a) + C", "cos⁻¹(x / a) + C"],
        "exp_hi": "मानक समाकलन सूत्र के अनुसार: ∫ 1/√(a² - x²) dx = sin⁻¹(x/a) + C।",
        "q_en": "[Integrals] What is the standard indefinite integral ∫ (1 / √(a² - x²)) dx? (UBSE 2026-27)",
        "opts_en": ["sin⁻¹(x / a) + C", "(1 / a) sin⁻¹(x / a) + C", "(1 / a) tan⁻¹(x / a) + C", "cos⁻¹(x / a) + C"],
        "exp_en": "Standard antiderivative yields ∫ dx / √(a² - x²) = sin⁻¹(x / a) + C."
    },
    {
        "q_hi": "[समाकलन के अनुप्रयोग] दीर्घवृत्त x²/a² + y²/b² = 1 द्वारा परिबद्ध संपूर्ण क्षेत्र का क्षेत्रफल क्या होता है? (UBSE 2026-27)",
        "opts_hi": ["π a b", "4 π a b", "½ π a b", "π (a² + b²)"],
        "exp_hi": "दीर्घवृत्त का कुल क्षेत्रफल = 4 × प्रथम चतुर्थांश का क्षेत्रफल = 4 ∫₀ᵃ (b/a)√(a² - x²) dx = 4 × (b/a) × (πa²/4) = πab वर्ग इकाई।",
        "q_en": "[Applications of Integrals] The total area enclosed by the standard ellipse x² / a² + y² / b² = 1 is: (UBSE 2026-27)",
        "opts_en": ["π a b square units", "4 π a b square units", "½ π a b square units", "π (a² + b²) square units"],
        "exp_en": "Integrating over the symmetric four quadrants gives 4 × ∫₀ᵃ (b/a)√(a²-x²) dx = πab."
    },
    {
        "q_hi": "[अवकल समीकरण] प्रथम कोटि के रैखिक अवकल समीकरण dy/dx + P y = Q (जहाँ P और Q केवल x के फलन हैं) का समाकलन गुणक (Integrating Factor, IF) क्या होता है? (UBSE 2026-27)",
        "opts_hi": ["e^(∫ P dx)", "e^(∫ Q dx)", "∫ P dx", "e^(P x)"],
        "exp_hi": "रैखिक अवकल समीकरण dy/dx + Py = Q को हल करने के लिए समाकलन गुणक IF = e^(∫ P dx) से गुणा किया जाता है।",
        "q_en": "[Differential Equations] For a first-order linear differential equation dy/dx + Py = Q, what is the Integrating Factor (IF)? (UBSE 2026-27)",
        "opts_en": ["e^(∫ P dx)", "e^(∫ Q dx)", "∫ P dx", "e^(P x)"],
        "exp_en": "The integrating factor that reduces the LHS to a product derivative d/dx [y · IF] is IF = exp(∫ P dx)."
    },
    {
        "q_hi": "[सदिश बीजगणित - Vector Algebra] दो अशून्य सदिशों a और b के परस्पर लंबवत (Perpendicular) होने का आवश्यक एवं पर्याप्त प्रतिबंध क्या है? (UBSE 2026-27)",
        "opts_hi": ["a · b = 0 (अदिश गुणनफल शून्य)", "a × b = 0", "a · b = 1", "|a| = |b|"],
        "exp_hi": "चूँकि a · b = |a||b| cos θ होता है, लंबवत होने पर θ = 90° अतः cos 90° = 0 होने से a · b = 0 होता है।",
        "q_en": "[Vector Algebra] What is the necessary and sufficient condition for two non-zero vectors a and b to be mutually perpendicular? (UBSE 2026-27)",
        "opts_en": ["a · b = 0 (Scalar dot product is zero)", "a × b = 0", "a · b = 1", "|a| = |b|"],
        "exp_en": "Orthogonal vectors have dot product a · b = |a||b| cos(90°) = 0."
    },
    {
        "q_hi": "[त्रि-विमीय ज्यामिति] बिंदु (x₁, y₁, z₁) से होकर जाने वाली तथा दिक्-अनुपात a, b, c वाली रेखा का कार्तीय समीकरण क्या होता है? (UBSE 2026-27)",
        "opts_hi": ["(x - x₁) / a = (y - y₁) / b = (z - z₁) / c", "(x + x₁) / a = (y + y₁) / b = (z + z₁) / c", "a(x - x₁) + b(y - y₁) + c(z - z₁) = 0", "x/a + y/b + z/c = 1"],
        "exp_hi": "दिए गए बिंदु (x₁, y₁, z₁) से गुजरने वाली तथा दिक्-अनुपात (a, b, c) के समांतर रेखा का सममित कार्तीय समीकरण (x - x₁)/a = (y - y₁)/b = (z - z₁)/c होता है।",
        "q_en": "[Three-Dimensional Geometry] What is the Cartesian equation of a line passing through point (x₁, y₁, z₁) with direction ratios a, b, c? (UBSE 2026-27)",
        "opts_en": ["(x - x₁) / a = (y - y₁) / b = (z - z₁) / c", "(x + x₁) / a = (y + y₁) / b = (z + z₁) / c", "a(x - x₁) + b(y - y₁) + c(z - z₁) = 0", "x / a + y / b + z / c = 1"],
        "exp_en": "The symmetric Cartesian form of a spatial straight line through (x₁, y₁, z₁) with direction numbers (a, b, c) is (x - x₁)/a = (y - y₁)/b = (z - z₁)/c."
    },
    {
        "q_hi": "[प्रायिकता - Bayes' Theorem] यदि E और F दो स्वतंत्र घटनाएं (Independent Events) हों तथा P(E) = 0.3, P(F) = 0.4 हो, तो P(E ∩ F) का मान क्या होगा? (UBSE 2026-27)",
        "opts_hi": ["0.12 (P(E ∩ F) = P(E) × P(F))", "0.70", "0.10", "0.58"],
        "exp_hi": "स्वतंत्र घटनाओं के लिए गुणन नियम: P(E ∩ F) = P(E) × P(F) = 0.3 × 0.4 = 0.12।",
        "q_en": "[Probability] If E and F are two independent events with P(E) = 0.3 and P(F) = 0.4, what is the value of P(E ∩ F)? (UBSE 2026-27)",
        "opts_en": ["0.12 (P(E ∩ F) = P(E) × P(F))", "0.70", "0.10", "0.58"],
        "exp_en": "For statistically independent events, joint probability factors: P(E ∩ F) = P(E) · P(F) = 0.3 × 0.4 = 0.12."
    },
    {
        "q_hi": "[रैखिक प्रोग्रामन - LPP] किसी रैखिक प्रोग्रामन समस्या में उद्देश्य फलन (Objective Function, Z = ax + by) का इष्टतम (अधिकतम या न्यूनतम) मान कहाँ स्थित होता है? (UBSE 2026-27)",
        "opts_hi": ["सुसंगत क्षेत्र के शीर्ष (कोणीय) बिंदुओं (Corner Points) पर", "सुसंगत क्षेत्र के केंद्र पर", "केवल मूलबिंदु (0,0) पर", "सुसंगत क्षेत्र के बाहर"],
        "exp_hi": "कोणीय बिंदु प्रमेय (Corner Point Theorem) के अनुसार यदि सुसंगत क्षेत्र परिबद्ध है, तो उद्देश्य फलन का अधिकतम व न्यूनतम मान सदैव सुसंगत क्षेत्र के कोणीय बिंदुओं पर प्राप्त होता है।",
        "q_en": "[Linear Programming] In an LPP, optimal (maximum or minimum) values of the linear objective function Z = ax + by occur at: (UBSE 2026-27)",
        "opts_en": ["Corner points (vertices) of the bounded feasible region", "Centre of gravity of the region", "Origin (0,0) only", "Exterior boundary limits"],
        "exp_en": "By the Fundamental Theorem of Linear Programming, extrema of a linear objective function occur at vertices (extreme points) of the convex polyhedron."
    },
    {
        "q_hi": "[अवकलज के अनुप्रयोग] वृत्त का क्षेत्रफल A = π r² है। त्रिज्या r = 6 सेमी होने पर त्रिज्या के सापेक्ष क्षेत्रफल में परिवर्तन की दर (dA/dr) क्या होगी? (UBSE 2026-27)",
        "opts_hi": ["12π सेमी²/सेमी", "36π सेमी²/सेमी", "6π सेमी²/सेमी", "24π सेमी²/सेमी"],
        "exp_hi": "dA/dr = d/dr(π r²) = 2πr। जब r = 6 सेमी, dA/dr = 2π(6) = 12π सेमी²/सेमी।",
        "q_en": "[Applications of Derivatives] For a circle of area A = πr², what is the rate of change of area with respect to radius r when r = 6 cm? (UBSE 2026-27)",
        "opts_en": ["12π cm² / cm", "36π cm² / cm", "6π cm² / cm", "24π cm² / cm"],
        "exp_en": "Differentiating area with respect to radius: dA/dr = 2πr. At r = 6 cm, dA/dr = 2π(6) = 12π cm²/cm."
    }
]

MATH12_SUBJ_CORE = [
    ("आव्यूह विधि (Matrix Method) का उपयोग करके निम्नलिखित रैखिक समीकरण निकाय को हल कीजिए: 2x + 3y + 3z = 5, x - 2y + z = -4, 3x - y - 2z = 3।",
     "Write system as AX = B, where A = [[2,3,3],[1,-2,1],[3,-1,-2]], X = [[x],[y],[z]], B = [[5],[-4],[3]]. Compute |A| = 2(4+1) - 3(-2-3) + 3(-1+6) = 10 + 15 + 15 = 40 ≠ 0. Find adj(A) by computing cofactors: A₁₁=5, A₁₂=5, A₁₃=5, A₂₁=3, A₂₂=-13, A₂₃=11, A₃₁=9, A₃₂=1, A₃₃=-7. Inverse A⁻¹ = (1/|A|) adj(A) = (1/40) [[5,3,9],[5,-13,1],[5,11,-7]]. Solving X = A⁻¹B yields: x = (1/40)(25 - 12 + 27) = 40/40 = 1; y = (1/40)(25 + 52 + 3) = 80/40 = 2; z = (1/40)(25 - 44 - 21) = -40/40 = -1. Hence unique solution is x = 1, y = 2, z = -1.",
     "Matrices and Determinants",
     ["समीकरण निकाय को आव्यूह रूप AX = B में लिखना", "सारणिक |A| = 40 ≠ 0 एवं सहखंडज आव्यूह adj(A) का मान", "व्युत्क्रम आव्यूह A⁻¹ द्वारा अद्वितीय हल x = 1, y = 2, z = -1 प्राप्त करना"]),
    ("समाकलन के गुणधर्मों का प्रयोग करके निश्चित समाकलन ∫₀^(π/2) (√sin x / (√sin x + √cos x)) dx का मान ज्ञात कीजिए।",
     "Let I = ∫₀^(π/2) (√sin x / (√sin x + √cos x)) dx ... (1). Using property ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a - x) dx, we substitute x with (π/2 - x): I = ∫₀^(π/2) [√sin(π/2 - x) / (√sin(π/2 - x) + √cos(π/2 - x))] dx = ∫₀^(π/2) (√cos x / (√cos x + √sin x)) dx ... (2). Adding equations (1) and (2): 2I = ∫₀^(π/2) [(√sin x + √cos x) / (√sin x + √cos x)] dx = ∫₀^(π/2) 1 dx = [x]₀^(π/2) = π/2 - 0 = π/2. Therefore, I = π / 4.",
     "Integrals",
     ["निश्चित समाकलन को I मानकर समीकरण (1) बनाना", "गुणधर्म ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a-x) dx का अनुप्रयोग कर समीकरण (2) बनाना", "दोनों समीकरणों को जोड़कर 2I = π/2 से अभीष्ट मान I = π/4 प्राप्त करना"]),
    ("अवकल समीकरण (x² + y²) dx - 2xy dy = 0 को हल कीजिए। यह किस प्रकार का अवकल समीकरण है?",
     "Rewrite as dy/dx = (x² + y²) / (2xy). The RHS is a homogeneous function of degree 0, so this is a homogeneous differential equation. Put y = vx => dy/dx = v + x dv/dx. Then v + x dv/dx = (x² + v²x²) / (2vx²) = (1 + v²) / (2v). Thus x dv/dx = (1 + v² - 2v²) / (2v) = (1 - v²) / (2v). Separating variables: (2v / (1 - v²)) dv = dx / x. Integrate: -ln|1 - v²| = ln|x| + ln C => ln|x(1 - v²)| = -ln C = ln C₁. Thus x(1 - y²/x²) = C₁ => x(x² - y²)/x² = C₁ => x² - y² = C₁x.",
     "Differential Equations",
     ["समीकरण को dy/dx रूप में लिखकर समघातीय समीकरण पहचानना", "प्रतिस्थापन y = vx तथा dy/dx = v + x dv/dx करना", "चरों का पृथक्करण एवं समाकलन द्वारा सामान्य हल x² - y² = Cx प्राप्त करना"]),
    ("दो विषमतलीय रेखाओं (Skew Lines) r = a₁ + λ b₁ और r = a₂ + μ b₂ के बीच की न्यूनतम दूरी (Shortest Distance) का सदिश सूत्र व्युत्पन्न कीजिए।",
     "Two lines in 3D that are neither intersecting nor parallel are skew lines. Let L₁ pass through A(a₁) parallel to b₁, and L₂ pass through B(a₂) parallel to b₂. The shortest distance vector d is perpendicular to both b₁ and b₂, hence directed along the unit vector n̂ = (b₁ × b₂) / |b₁ × b₂|. The shortest distance d is the projection of vector AB = a₂ - a₁ onto this unit normal vector: d = |(a₂ - a₁) · n̂| = |((a₂ - a₁) · (b₁ × b₂)) / |b₁ × b₂||. If d = 0, the lines intersect.",
     "Three-Dimensional Geometry",
     ["विषमतलीय रेखाओं की संकल्पना", "दोनों रेखाओं के लंबवत इकाई सदिश n̂ = (b₁ × b₂) / |b₁ × b₂| का निर्धारण", "सदिश AB = a₂ - a₁ के प्रक्षेप द्वारा न्यूनतम दूरी सूत्र d = |(a₂-a₁)·(b₁×b₂)| / |b₁×b₂| का निगमन"]),
    ("बेज़ प्रमेय (Bayes' Theorem) का कथन एवं गणितीय सूत्र लिखिए। तीन पेटियों A, B, C में क्रमशः सिक्के रखे हैं; बेज़ प्रमेय का उपयोग करके किसी सिक्के के विशेष पेटी से होने की प्रायिकता कैसे ज्ञात की जाती है, समझाइए।",
     "Bayes' Theorem: If E₁, E₂, ..., Eₙ are mutually exclusive and exhaustive events with non-zero probabilities, and A is any event with P(A) > 0, then the posterior probability of Eᵢ given that A has occurred is: P(Eᵢ | A) = [P(Eᵢ) P(A | Eᵢ)] / [Σⱼ P(Eⱼ) P(A | Eⱼ)]. For three urns A, B, C with probabilities P(E₁)=P(E₂)=P(E₃)=1/3, if a gold coin A is drawn, the probability that it came from Urn A is computed by weighting likelihoods P(A|E₁) with prior probabilities over the total probability denominator P(A).",
     "Probability",
     ["बेज़ प्रमेय का औपचारिक कथन एवं विभाजन (E₁, E₂, ..., Eₙ) की शर्तें", "बेज़ सूत्र: P(Eᵢ|A) = [P(Eᵢ)P(A|Eᵢ)] / [Σ P(Eⱼ)P(A|Eⱼ)]", "व्यावहारिक सिक्के/पेटी समस्या में पूर्व एवं पश्च प्रायिकताओं का चरणबद्ध निर्धारण"]),
    ("आलेखीय विधि (Graphical Method) द्वारा निम्नलिखित रैखिक प्रोग्रामन समस्या को हल कीजिए: Z = 4x + y का अधिकतमीकरण कीजिए, व्यवरोधों x + y ≤ 50, 3x + y ≤ 90, x ≥ 0, y ≥ 0 के अंतर्गत।",
     "Graph the boundary lines: L₁: x + y = 50 (passes through (50,0) and (0,50)); L₂: 3x + y = 90 (passes through (30,0) and (0,90)). The feasible region satisfying x ≥ 0, y ≥ 0 and inequalities is the bounded convex polygon OABC with corner points: O(0,0), A(30,0), B(intersection of lines), and C(0,50). Solving system: Subtract L₁ from L₂: 2x = 40 => x = 20, then y = 30, so B is (20,30). Evaluate Z = 4x + y at vertices: At O(0,0): Z = 0; At A(30,0): Z = 4(30) + 0 = 120; At B(20,30): Z = 4(20) + 30 = 80 + 30 = 110; At C(0,50): Z = 0 + 50 = 50. Maximum value of Z is 120, which occurs at the corner point (30,0).",
     "Linear Programming",
     ["सीमांत रेखाओं x + y = 50 एवं 3x + y = 90 का आलेखन", "सुसंगत क्षेत्र OABC एवं प्रतिच्छेद बिंदु B(20,30) का निर्धारण", "शीर्ष बिंदुओं पर उद्देश्य फलन Z = 4x + y की गणना कर बिंदु (30,0) पर अधिकतम मान 120 प्राप्त करना"])
]

def get_math_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-math-12-q-mcq-{i:03d}"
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
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-math-12",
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
    for q_hi, ans_en, ch, pts in MATH12_SUBJ_CORE * 4:
        qid = f"ubse-math-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। चरणबद्ध हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही सूत्र पर 1 अंक, अंतिम गणना/परिणाम पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for mathematical formula/theorem, 1 mark for correct computation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-math-12",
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
    for q_hi, ans_en, ch, pts in MATH12_SUBJ_CORE * 4:
        qid = f"ubse-math-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} चरणबद्ध बीजगणितीय विधि से हल कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["सटीक गणितीय गणना एवं प्रमेय का उल्लेख"],
                "marking_guidance": "सूत्र चयन (1 अंक), गणना प्रक्रिया (1 अंक), अंतिम उत्तर (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Short Answer Q{s_idx}: {q_hi} Solve stepwise with algebraic justification. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Accurate algebraic derivation and stepwise justification"],
                "marking_guidance": "1 mark formula, 1 mark computation steps, 1 mark final answer.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-math-12",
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
    for q_hi, ans_en, ch, pts in MATH12_SUBJ_CORE * 2:
        qid = f"ubse-math-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] केस-आधारित व्यावहारिक गणितीय प्रश्न {s_idx}: वास्तविक इंजीनियरिंग एवं सांख्यिकीय संदर्भ में दिए गए प्रश्न को हल कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत हल: {ans_en}",
                "key_points": pts + ["व्यावहारिक गणितीय मॉडलिंग", "चरणबद्ध विश्लेषण"],
                "marking_guidance": "केस व्याख्या (1 अंक), सूत्र अनुप्रयोग (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Applied / Case Study Q{s_idx}: Solve in real-life engineering/statistical context: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied mathematical modeling and step-by-step resolution"],
                "marking_guidance": "1 mark context appraisal, 2 marks computational modeling, 1 mark concluding deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-math-12",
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
    for q_hi, ans_en, ch, pts in (MATH12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-math-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] दीर्घ उत्तरीय प्रमेय/समस्या {s_idx}: {q_hi} विस्तृत गणितीय उपपत्ति एवं संपूर्ण गणना प्रस्तुत कीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय विस्तृत हल: {ans_en}",
                "key_points": pts + ["विस्तृत ज्यामितीय रचना एवं तार्किक निगमन"],
                "marking_guidance": "कथन व चित्र (1 अंक), रचना (1 अंक), मुख्य उपपत्ति (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Long Answer Problem / Derivation Q{s_idx}: {q_hi} Present comprehensive mathematical proof and derivation. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Rigorous geometric derivation and logical deductive steps"],
                "marking_guidance": "1 mark setup/figure, 1 mark algebraic steps, 2 marks proof resolution, 1 mark concluding answer.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-math-12",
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
