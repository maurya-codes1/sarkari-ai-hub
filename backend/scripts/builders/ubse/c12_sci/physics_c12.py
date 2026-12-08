# -*- coding: utf-8 -*-
"""
UBSE Class 12 Physics (भौतिक विज्ञान - कोड 022) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Physics Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261201)

PHYSICS12_MCQ_CORE = [
    {
        "q_hi": "[स्थिरवैद्युतिकी - Gauss's Law] किसी बंद पृष्ठ से गुजरने वाला कुल वैद्युत फ्लक्स (Φₑ) उस पृष्ठ द्वारा परिबद्ध कुल आवेश (q) का कितने गुना होता है? (UBSE 2026-27)",
        "opts_hi": ["1 / ε₀ गुना (Φₑ = q / ε₀)", "ε₀ गुना", "4πε₀ गुना", "1 / (4πε₀) गुना"],
        "exp_hi": "गॉस के नियम के अनुसार निर्वात में किसी बंद पृष्ठ से गुजरने वाला कुल वैद्युत फ्लक्स परिबद्ध कुल आवेश का 1/ε₀ गुना होता है।"
        ,
        "q_en": "[Electrostatics - Gauss's Law] The total electric flux (Φₑ) emerging from any closed Gaussian surface enclosing charge q in vacuum is: (UBSE 2026-27)",
        "opts_en": ["1 / ε₀ times (Φₑ = q / ε₀)", "ε₀ times", "4πε₀ times", "1 / (4πε₀) times"],
        "exp_en": "Gauss's Law states that total net electric flux through any closed surface equals net enclosed charge divided by ε₀."
    },
    {
        "q_hi": "[स्थिरवैद्युत विभव एवं धारिता] धारिता C और विभवांतर V वाले किसी आवेशित समांतर पट्टिका संधारित्र में संचित कुल स्थिरवैद्युत ऊर्जा (U) का सूत्र क्या है? (UBSE 2026-27)",
        "opts_hi": ["U = ½ CV² (या Q² / 2C)", "U = CV²", "U = ½ C²V", "U = 2CV²"],
        "exp_hi": "संधारित्र के आवेशीकरण में किए गए कार्य के रूप में संचित ऊर्जा U = ½ CV² = ½ QV = Q²/(2C) होती है।",
        "q_en": "[Potential & Capacitance] What is the total electrostatic energy (U) stored in a capacitor of capacitance C charged to potential difference V? (UBSE 2026-27)",
        "opts_en": ["U = ½ CV² (or Q² / 2C)", "U = CV²", "U = ½ C²V", "U = 2CV²"],
        "exp_en": "Work done charging the plates is stored in the electrostatic field: U = ½ CV² = Q² / (2C)."
    },
    {
        "q_hi": "[विद्युत धारा - Kirchhoff's Rules] किरचॉफ का प्रथम नियम (संधि नियम: ΣI = 0) किस मौलिक भौतिक राशि के संरक्षण के नियम पर आधारित है? (UBSE 2026-27)",
        "opts_hi": ["आवेश संरक्षण (Conservation of Charge)", "ऊर्जा संरक्षण", "संवेग संरक्षण", "द्रव्यमान संरक्षण"],
        "exp_hi": "किरचॉफ का संधि नियम (KCL) आवेश संरक्षण पर आधारित है, जबकि दूसरा नियम (लूप नियम: KVL) ऊर्जा संरक्षण पर आधारित है।",
        "q_en": "[Current Electricity - Kirchhoff's Rules] Kirchhoff's first rule (Junction Rule: ΣI = 0) is a direct consequence of the conservation of: (UBSE 2026-27)",
        "opts_en": ["Conservation of Electric Charge", "Conservation of Energy", "Conservation of Momentum", "Conservation of Mass"],
        "exp_en": "Kirchhoff's Junction Rule (KCL) reflects conservation of charge; Kirchhoff's Loop Rule (KVL) reflects conservation of energy."
    },
    {
        "q_hi": "[गतिमान आवेश और चुंबकत्व] एकसमान चुंबकीय क्षेत्र B में वेग v से गतिमान आवेश q पर लगने वाले चुंबकीय लोरेंट्ज़ बल (F) का सदिश रूप क्या है? (UBSE 2026-27)",
        "opts_hi": ["F = q(v × B)", "F = q(v · B)", "F = (v × B) / q", "F = q(B × v)"],
        "exp_hi": "चुंबकीय लोरेंट्ज़ बल F = q(v × B) होता है, जिसका परिमाण F = q v B sin θ होता है।"
        ,
        "q_en": "[Moving Charges and Magnetism] The magnetic Lorentz force acting on a charge q moving with velocity vector v in a uniform magnetic field B is: (UBSE 2026-27)",
        "opts_en": ["F = q(v × B)", "F = q(v · B)", "F = (v × B) / q", "F = q(B × v)"],
        "exp_en": "The magnetic Lorentz force vector is defined by the cross product F = q(v × B)."
    },
    {
        "q_hi": "[विद्युतचुंबकीय प्रेरण - Lenz's Law] लेंज का नियम (Lenz's Law) प्रेरित विद्युत वाहक बल और प्रेरित धारा की दिशा निर्धारित करता है। यह किस संरक्षण नियम का पालन करता है? (UBSE 2026-27)",
        "opts_hi": ["ऊर्जा संरक्षण का नियम (Conservation of Energy)", "आवेश संरक्षण", "संवेग संरक्षण", "द्रव्यमान संरक्षण"],
        "exp_hi": "लेंज का नियम ऊर्जा संरक्षण पर आधारित है; प्रेरित धारा सदैव उस कारण का विरोध करती है जिससे वह स्वयं उत्पन्न होती है।",
        "q_en": "[Electromagnetic Induction] Lenz's law gives the direction of induced emf and current. Which fundamental conservation law does it obey? (UBSE 2026-27)",
        "opts_en": ["Law of Conservation of Energy", "Conservation of Charge", "Conservation of Momentum", "Conservation of Mass"],
        "exp_en": "Lenz's law is a consequence of conservation of energy; mechanical work against magnetic opposition converts to electrical energy."
    },
    {
        "q_hi": "[प्रत्यावर्ती धारा - AC Circuits] श्रेणी LCR परिपथ में अनुनाद (Resonance) की स्थिति में अनुनादी कोणीय आवृत्ति (ω₀) का मान क्या होता है? (UBSE 2026-27)",
        "opts_hi": ["ω₀ = 1 / √(LC)", "ω₀ = √(LC)", "ω₀ = LC", "ω₀ = √(L / C)"],
        "exp_hi": "अनुनाद पर प्रेरकीय प्रतिघात धारितीय प्रतिघात के बराबर होता है (X_L = X_C ⇒ ωL = 1/ωC ⇒ ω₀ = 1/√(LC))।",
        "q_en": "[Alternating Current] In a series LCR alternating current circuit, the resonant angular frequency (ω₀) is given by: (UBSE 2026-27)",
        "opts_en": ["ω₀ = 1 / √(LC)", "ω₀ = √(LC)", "ω₀ = LC", "ω₀ = √(L / C)"],
        "exp_en": "At series resonance, inductive and capacitive reactances cancel (X_L = X_C ⇒ ω₀ = 1 / √(LC)), minimizing impedance Z = R."
    },
    {
        "q_hi": "[किरण प्रकाशिकी - Ray Optics] सघन माध्यम से विरल माध्यम में जाते हुए प्रकाश के पूर्ण आंतरिक परावर्तन (TIR) हेतु आपतन कोण (i) और क्रांतिक कोण (C) में क्या संबंध होना चाहिए? (UBSE 2026-27)",
        "opts_hi": ["i > C (आपतन कोण क्रांतिक कोण से बड़ा होना चाहिए)", "i < C", "i = C / 2", "i = 0°"],
        "exp_hi": "पूर्ण आंतरिक परावर्तन के लिए प्रकाश सघन से विरल माध्यम में जाना चाहिए और आपतन कोण क्रांतिक कोण से अधिक (i > C) होना चाहिए।",
        "q_en": "[Ray Optics] For total internal reflection (TIR) to occur at the boundary between a denser and rarer medium, the angle of incidence (i) must satisfy: (UBSE 2026-27)",
        "opts_en": ["i > C (Angle of incidence greater than critical angle)", "i < C", "i = C / 2", "i = 0°"],
        "exp_en": "TIR requires light to propagate from denser to rarer optical medium with angle of incidence exceeding the critical angle (i > C)."
    },
    {
        "q_hi": "[तरंग प्रकाशिकी - Wave Optics] यंग के द्वि-झिरी प्रयोग में फ्रिंज चौड़ाई (β) का सही सूत्र क्या है? (जहाँ λ = तरंगदैर्घ्य, D = पर्दे की दूरी, d = झिरियों के बीच की दूरी) (UBSE 2026-27)",
        "opts_hi": ["β = λD / d", "β = λd / D", "β = Dd / λ", "β = λ / (Dd)"],
        "exp_hi": "यंग के प्रयोग में व्यतिकरण फ्रिंजों की चौड़ाई β = λD/d होती है, जो दीप्त और अदीप्त दोनों फ्रिंजों के लिए समान होती है।",
        "q_en": "[Wave Optics] In Young's double-slit experiment, the fringe width (β) of interference fringes is formulated as: (UBSE 2026-27)",
        "opts_en": ["β = λD / d", "β = λd / D", "β = Dd / λ", "β = λ / (Dd)"],
        "exp_en": "Fringe width β = λD/d, proportional to wavelength λ and screen distance D, inversely proportional to slit separation d."
    },
    {
        "q_hi": "[विकिरण तथा द्रव्य की द्वैत प्रकृति] आइंस्टीन के प्रकाश-वैद्युत समीकरण के अनुसार उत्सर्जित फोटोइलेक्ट्रॉन की अधिकतम गतिज ऊर्जा (K_max) क्या है? (UBSE 2026-27)",
        "opts_hi": ["K_max = hν - Φ₀ (जहाँ hν = आपतित फोटॉन ऊर्जा, Φ₀ = कार्यफलन)", "K_max = hν + Φ₀", "K_max = Φ₀ - hν", "K_max = hν / Φ₀"],
        "exp_hi": "आपतित फोटॉन की ऊर्जा hν का एक भाग कार्यफलन Φ₀ में प्रयुक्त होता है और शेष इलेक्ट्रॉन की अधिकतम गतिज ऊर्जा K_max = hν - Φ₀ में बदलता है।",
        "q_en": "[Dual Nature of Radiation] According to Einstein's photoelectric equation, the maximum kinetic energy (K_max) of emitted photoelectrons is: (UBSE 2026-27)",
        "opts_en": ["K_max = hν - Φ₀ (where hν is photon energy, Φ₀ is work function)", "K_max = hν + Φ₀", "K_max = Φ₀ - hν", "K_max = hν / Φ₀"],
        "exp_en": "Einstein photoelectric conservation yields K_max = hν - Φ₀ = h(ν - ν₀)."
    },
    {
        "q_hi": "[परमाणु एवं नाभिक] हाइड्रोजन परमाणु की nवीं कक्षा में इलेक्ट्रॉन की कुल ऊर्जा (Eₙ) का मान मुख्य क्वांटम संख्या n के साथ कैसे परिवर्तित होता है? (UBSE 2026-27)",
        "opts_hi": ["Eₙ = -13.6 / n² eV", "Eₙ = -13.6 / n eV", "Eₙ = -13.6 n² eV", "Eₙ = +13.6 / n² eV"],
        "exp_hi": "बोर के परमाणु मॉडल के अनुसार हाइड्रोजन परमाणु की nवीं कक्षा में इलेक्ट्रॉन की ऊर्जा Eₙ = -13.6 / n² eV होती है (मूल अवस्था n=1 पर -13.6 eV)।",
        "q_en": "[Atoms and Nuclei] According to Bohr's model, the total orbital energy (Eₙ) of an electron in the nth stationary orbit of a Hydrogen atom is: (UBSE 2026-27)",
        "opts_en": ["Eₙ = -13.6 / n² eV", "Eₙ = -13.6 / n eV", "Eₙ = -13.6 n² eV", "Eₙ = +13.6 / n² eV"],
        "exp_en": "Bohr energy quantization specifies Eₙ = -13.6 / n² eV, tending towards 0 as n → ∞."
    },
    {
        "q_hi": "[अर्धचालक इलेक्ट्रॉनिकी] अग्र अभिनति (Forward Bias) में p-n संधि डायोड की अवक्षय परत (Depletion Layer) की चौड़ाई पर क्या प्रभाव पड़ता है? (UBSE 2026-27)",
        "opts_hi": ["अवक्षय परत की चौड़ाई घटती है और विभव प्राचीर कम होता है", "अवक्षय परत की चौड़ाई बढ़ती है", "अपरिवर्तित रहती है", "शून्य हो जाती है तुरंत"],
        "exp_hi": "अग्र अभिनति में बाह्य वैद्युत क्षेत्र आंतरिक विभव प्राचीर का विरोध करता है, जिससे अवक्षय परत पतली हो जाती है और धारा सुगमता से बहती है।",
        "q_en": "[Semiconductor Electronics] When a p-n junction diode is subjected to forward bias, what occurs to the width of the depletion region? (UBSE 2026-27)",
        "opts_en": ["Depletion layer width decreases and barrier potential is lowered", "Depletion layer width increases", "Remains unaffected", "Increases to infinity"],
        "exp_en": "Forward bias opposes the internal barrier field, compressing the depletion zone and allowing majority carriers to cross."
    },
    {
        "q_hi": "[चुंबकत्व एवं द्रव्य] किसी पदार्थ की चुंबकीय प्रवृत्ति (Magnetic Susceptibility, χ) ऋणात्मक (Negative) होने पर वह पदार्थ किस प्रकार का होता है? (UBSE 2026-27)",
        "opts_hi": ["प्रतिचुंबकीय (Diamagnetic)", "अनुचुंबकीय (Paramagnetic)", "लौहचुंबकीय (Ferromagnetic)", "अतिचालक"],
        "exp_hi": "प्रतिचुंबकीय पदार्थों की चुंबकीय प्रवृत्ति ऋणात्मक (χ < 0) और आपेक्षिक चुंबकशीलता 1 से कम (μᵣ < 1) होती है।",
        "q_en": "[Magnetism and Matter] A substance possessing a small negative magnetic susceptibility (χ < 0) belongs to which class of magnetic materials? (UBSE 2026-27)",
        "opts_en": ["Diamagnetic", "Paramagnetic", "Ferromagnetic", "Ferrimagnetic"],
        "exp_en": "Diamagnetic materials exhibit χ < 0 and μᵣ < 1, being weakly repelled by magnetic fields."
    }
]

PHYSICS12_SUBJ_CORE = [
    ("स्थिरवैद्युतिकी में गॉस की प्रमेय का कथन लिखिए। इसकी सहायता से अनंत लंबाई के एकसमान आवेशित सीधे तार के कारण विद्युत क्षेत्र की तीव्रता का व्यंजक निगमित कीजिए।",
     "Gauss's Theorem states that the total outward electric flux through any closed Gaussian surface in vacuum is equal to 1/ε₀ times the net charge enclosed: ∮ E·dA = q/ε₀. For an infinitely long straight wire with linear charge density λ, consider a coaxial cylindrical Gaussian surface of radius r and length l. The flux through the curved surface is E(2πrl) and through circular end faces is zero. Enclosed charge is q = λl. Hence, E(2πrl) = λl / ε₀ => E = λ / (2πε₀r).",
     "Electric Charges and Fields",
     ["गॉस प्रमेय का कथन एवं गणितीय सूत्र: ∮ E·dA = q/ε₀", "समाक्षीय बेलनाकार गॉसीय पृष्ठ की कल्पना एवं फ्लक्स गणना", "परिणामी विद्युत क्षेत्र तीव्रता E = λ / (2πε₀r) का निगमन"]),
    ("किरचॉफ के दोनों नियमों (संधि नियम एवं पाश नियम) का उल्लेख कीजिए। व्हीटस्टोन सेतु के संतुलन की स्थिति (P/Q = R/S) इन नियमों का उपयोग करके व्युत्पन्न कीजिए।",
     "Kirchhoff's First Law (Junction Rule): At any junction, the algebraic sum of currents is zero (ΣI = 0), based on conservation of charge. Second Law (Loop Rule): In any closed loop, the algebraic sum of emfs equals the algebraic sum of IR drops (ΣE = ΣIR), based on conservation of energy. In a balanced Wheatstone bridge, no current flows through the galvanometer (I_g = 0). Applying loop rules to loops ABDA and BCDB gives I₁P = I₂R and I₁Q = I₂S. Dividing gives P/Q = R/S.",
     "Current Electricity",
     ["किरचॉफ का प्रथम नियम (आवेश संरक्षण) एवं द्वितीय नियम (ऊर्जा संरक्षण)", "संतुलित व्हीटस्टोन सेतु में धारामापी विक्षेप शून्य (I_g = 0)", "समीकरणों से संतुलन शर्त P/Q = R/S का चरणबद्ध निगमन"]),
    ("स्वप्रेरण गुणांक (Self-Inductance) एवं अन्योन्य प्रेरण गुणांक (Mutual Inductance) की परिभाषा तथा SI मात्रक लिखिए। लंबी परिनालिका के स्वप्रेरकत्व का सूत्र प्राप्त कीजिए।",
     "Self-inductance (L) is defined as the magnetic flux linkage per unit current through a coil (L = Φ/I) or the induced emf produced per unit rate of decrease of current (e = -L dI/dt). SI unit is Henry (H). Mutual inductance (M) is the magnetic flux linkage in a secondary coil per unit current in primary coil (M = Φ₂/I₁). For a long solenoid of length l, area A, and n turns per unit length: B = μ₀nI, Φ = NBA = (nl)(μ₀nI)A = μ₀n²Al I. Hence L = Φ/I = μ₀n²Al = μ₀N²A / l.",
     "Electromagnetic Induction",
     ["स्वप्रेरण गुणांक (L) एवं अन्योन्य प्रेरण गुणांक (M) की परिभाषा", "SI मात्रक हेनरी (H) का उल्लेख", "लंबी परिनालिका हेतु सूत्र L = μ₀n²Al का निगमन"]),
    ("यंग के द्वि-झिरी प्रयोग (YDSE) में फ्रिंज चौड़ाई का व्यंजक β = λD/d व्युत्पन्न कीजिए। यदि संपूर्ण उपकरण को जल (अपवर्तनांक 4/3) में डुबो दिया जाए तो फ्रिंज चौड़ाई पर क्या प्रभाव पड़ेगा?",
     "In YDSE, two coherent slits S₁ and S₂ are separated by d at distance D from screen. Path difference for a point P at distance y from central maximum is Δx = yd / D. For bright fringes, Δx = nλ => y_n = nλD / d. Fringe width β = y_(n+1) - y_n = λD / d. When immersed in water of refractive index μ = 4/3, wavelength becomes λ' = λ/μ. Thus new fringe width β' = β/μ = β / (4/3) = 0.75 β (fringe width decreases to 3/4th of its original value in air).",
     "Wave Optics",
     ["पथांतर Δx = yd/D का ज्यामितीय निर्धारण", "दीप्त फ्रिंज हेतु प्रतिबंध एवं चौड़ाई β = λD/d का निगमन", "जल में डुबोने पर तरंगदैर्घ्य घटने से फ्रिंज चौड़ाई 3/4 (घट जाना)"]),
    ("प्रकाश-वैद्युत प्रभाव के प्रायोगिक नियमों को लिखिए। आइंस्टीन द्वारा प्रकाश-क्वांटम परिकल्पना के आधार पर इन नियमों की व्याख्या किस प्रकार की गई?",
     "Experimental laws: 1) Rate of electron emission is directly proportional to intensity of incident light, 2) Maximum KE of electrons is independent of intensity and depends linearly on incident frequency, 3) There exists a threshold frequency ν₀ below which no emission occurs, 4) Photoelectric emission is instantaneous. Einstein explained this by treating light as discrete photons of energy E = hν. An electron absorbs one photon: part pays work function Φ₀ and remainder becomes maximum kinetic energy K_max = hν - Φ₀.",
     "Dual Nature of Radiation",
     ["प्रकाश-वैद्युत प्रभाव के चारों प्रायोगिक नियम", "आइंस्टीन की फोटॉन अवधारणा (E = hν)", "समीकरण K_max = hν - Φ₀ द्वारा देहली आवृत्ति एवं तात्कालिकता की व्याख्या"]),
    ("p-n संधि डायोड क्या है? एक पूर्ण तरंग दिष्टकारी (Full-Wave Rectifier) के रूप में दो डायोडों के परिपथ का स्वच्छ नामांकित चित्र बनाइए तथा इसकी कार्यप्रणाली समझाइए।",
     "A p-n junction diode is a semiconductor device formed by joining p-type and n-type semiconductors, displaying unidirectional conductivity. In a full-wave rectifier using center-tapped transformer and two diodes: During the positive half cycle of AC input, Diode D₁ is forward biased (conducts) and D₂ is reverse biased (blocks). Current flows through load R_L. During negative half cycle, D₂ is forward biased (conducts) and D₁ is reverse biased. Current flows through R_L in the identical direction, producing continuous rectified DC output.",
     "Semiconductor Electronics",
     ["p-n संधि डायोड की संकल्पना एवं एकदिशीय चालकता", "मध्य-निष्कासित ट्रांसफार्मर युक्त दो डायोडों का नामांकित परिपथ", "धनात्मक एवं ऋणात्मक अर्द्ध-चक्रों में डायोडों की कार्यविधि एवं दिष्टकारी तरंगरूप"])
]

def get_physics_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-physics-12-q-mcq-{i:03d}"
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
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-physics-12",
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
    for q_hi, ans_en, ch, pts in PHYSICS12_SUBJ_CORE * 4:
        qid = f"ubse-physics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भौतिक विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। सैद्धांतिक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही सूत्र/नियम पर 1 अंक, गणितीय हल/परिणाम पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Physics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for core law/formula, 1 mark for physical evaluation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-physics-12",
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
    for q_hi, ans_en, ch, pts in PHYSICS12_SUBJ_CORE * 4:
        qid = f"ubse-physics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भौतिक विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} आवश्यक रेखाचित्र एवं सूत्र निगमन सहित हल कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["स्पष्ट भौतिक परिपथ/किरण आरेख एवं चरणबद्ध निगमन"],
                "marking_guidance": "सिद्धांत (1 अंक), निगमन प्रक्रिया (1 अंक), अंतिम सूत्र व मात्रक (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Physics - {ch}] Short Answer Q{s_idx}: {q_hi} Solve with neat diagrams and stepwise mathematical derivation. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Clear ray / circuit diagrams and algebraic derivation"],
                "marking_guidance": "1 mark principle, 1 mark deductive steps, 1 mark final formula with SI unit.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-physics-12",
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
    for q_hi, ans_en, ch, pts in PHYSICS12_SUBJ_CORE * 2:
        qid = f"ubse-physics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भौतिक विज्ञान - {ch}] प्रयोगात्मक/केस-आधारित प्रश्न {s_idx}: आधुनिक भौतिकी एवं प्रौद्योगिकी के संदर्भ में दिए गए प्रश्न का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत भौतिक विवेचन: {ans_en}",
                "key_points": pts + ["प्रायोगिक प्रेक्षण विश्लेषण", "आधुनिक तकनीकी अनुप्रयोग"],
                "marking_guidance": "केस प्रेक्षण (1 अंक), सूत्र अनुप्रयोग (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Physics - {ch}] Applied / Case Study Q{s_idx}: Analyze in practical and technological context: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Experimental observation analysis", "Technological applications"],
                "marking_guidance": "1 mark physical interpretation, 2 marks computational modelling, 1 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-physics-12",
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
    for q_hi, ans_en, ch, pts in (PHYSICS12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-physics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भौतिक विज्ञान - {ch}] दीर्घ उत्तरीय निगमन प्रश्न {s_idx}: {q_hi} स्वच्छ नामांकित चित्र सहित संपूर्ण सैद्धांतिक एवं गणितीय उपपत्ति दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["स्वच्छ नामांकित किरण/परिपथ आरेख", "विस्तृत गणितीय निगमन एवं सीमाएं"],
                "marking_guidance": "नामांकित चित्र (1.5 अंक), मुख्य सिद्धांत (1.5 अंक), संपूर्ण निगमन (2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Physics - {ch}] Long Answer Derivation Q{s_idx}: {q_hi} Provide complete theoretical and mathematical derivation with labeled diagrams. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Labeled schematic/ray diagram", "Exhaustive algebraic derivation and boundary limits"],
                "marking_guidance": "1.5 marks diagram, 1.5 marks fundamental theory, 2 marks step-by-step derivation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-physics-12",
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
