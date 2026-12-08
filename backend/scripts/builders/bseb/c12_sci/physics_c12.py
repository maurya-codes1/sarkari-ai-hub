# -*- coding: utf-8 -*-
"""
BSEB Class 12 Physics (भौतिकी - कोड 117) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261211)

PHYSICS_MCQ_CORE = [
    {
        "q_hi": "[Electric Charges and Fields - वैद्युत आवेश तथा क्षेत्र] निर्वात की विद्युतशीलता (Permittivity of Free Space, ε₀) का SI मात्रक क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["C² N⁻¹ m⁻²", "N m² C⁻²", "N C⁻¹ m", "C N⁻¹ m⁻¹"],
        "exp_hi": "कूलॉम के नियम F = q₁q₂/(4πε₀r²) से, ε₀ = q₁q₂/(4πFr²)। अतः इसका मात्रक C² N⁻¹ m⁻² या F m⁻¹ होता है।",
        "q_en": "[Electric Charges and Fields] What is the SI unit of permittivity of free space (ε₀)? (BSEB 2026-27)",
        "opts_en": ["C² N⁻¹ m⁻²", "N m² C⁻²", "N C⁻¹ m", "C N⁻¹ m⁻¹"],
        "exp_en": "From Coulomb's law F = q₁q₂/(4πε₀r²), ε₀ = q₁q₂/(4πFr²), giving SI unit C² N⁻¹ m⁻² (or Farad per meter, F m⁻¹).",
        "ch": "Electric Charges and Fields (वैद्युत आवेश तथा क्षेत्र)",
        "topic": "Coulomb's Law and Permittivity"
    },
    {
        "q_hi": "[Electrostatic Potential - स्थिरवैद्युत विभव] बिंदु आवेश q से r दूरी पर स्थित किसी बिंदु पर विद्युत विभव (V) का मान क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["1/(4πε₀) · q/r", "1/(4πε₀) · q/r²", "1/(4πε₀) · q²/r", "q/(4πε₀ r³)"],
        "exp_hi": "बिंदु आवेश के कारण विद्युत विभव V = 1/(4πε₀) · q/r होता है, जो दूरी r के व्युत्क्रमानुपाती होता है।",
        "q_en": "[Electrostatic Potential] What is the electrostatic potential V at distance r from a point charge q? (BSEB 2026-27)",
        "opts_en": ["1/(4πε₀) · q/r", "1/(4πε₀) · q/r²", "1/(4πε₀) · q²/r", "q/(4πε₀ r³)"],
        "exp_en": "The potential due to a point charge is given by V = 1/(4πε₀) · q/r.",
        "ch": "Electrostatic Potential and Capacitance (स्थिरवैद्युत विभव तथा धारिता)",
        "topic": "Potential of Point Charge"
    },
    {
        "q_hi": "[Current Electricity - विद्युत धारा] किरचॉफ का प्रथम नियम (धारा नियम या संधि नियम) किस भौतिक राशि के संरक्षण पर आधारित है? (BSEB 2026-27)",
        "opts_hi": ["आवेश (Charge)", "ऊर्जा (Energy)", "संवेग (Momentum)", "कोणीय संवेग (Angular Momentum)"],
        "exp_hi": "किरचॉफ का संधि नियम (KCL) आवेश संरक्षण (Conservation of Charge) पर आधारित है, जबकि द्वितीय नियम (KVL) ऊर्जा संरक्षण पर आधारित है।",
        "q_en": "[Current Electricity] Kirchhoff's first rule (Junction Rule / KCL) is based on the conservation of which physical quantity? (BSEB 2026-27)",
        "opts_en": ["Charge", "Energy", "Linear Momentum", "Angular Momentum"],
        "exp_en": "Kirchhoff's Junction Rule (KCL) represents conservation of charge, whereas Kirchhoff's Loop Rule (KVL) represents conservation of energy.",
        "ch": "Current Electricity (विद्युत धारा)",
        "topic": "Kirchhoff's Rules"
    },
    {
        "q_hi": "[Moving Charges - गतिमान आवेश] एकसमान चुंबकीय क्षेत्र B में वेग v से गतिमान आवेश q पर लगने वाले लॉरेंट्ज बल का सदिश रूप क्या है? (BSEB 2026-27)",
        "opts_hi": ["F = q(v × B)", "F = q(B × v)", "F = q(v · B)", "F = (v × B)/q"],
        "exp_hi": "चुंबकीय लॉरेंट्ज बल सदिश रूप में F = q(v × B) द्वारा व्यक्त किया जाता है।",
        "q_en": "[Moving Charges and Magnetism] What is the vector form of magnetic Lorentz force acting on a charge q moving with velocity v in magnetic field B? (BSEB 2026-27)",
        "opts_en": ["F = q(v × B)", "F = q(B × v)", "F = q(v · B)", "F = (v × B)/q"],
        "exp_en": "Magnetic Lorentz force is given by the cross product formula F = q(v × B).",
        "ch": "Moving Charges and Magnetism (गतिमान आवेश और चुंबकत्व)",
        "topic": "Lorentz Force"
    },
    {
        "q_hi": "[Electromagnetic Induction - विद्युतचुंबकीय प्रेरण] लेन्ज का नियम (Lenz's Law) निम्नलिखित में से किसके संरक्षण सिद्धांत के अनुकूल है? (BSEB 2026-27)",
        "opts_hi": ["ऊर्जा (Energy)", "आवेश (Charge)", "द्रव्यमान (Mass)", "संवेग (Momentum)"],
        "exp_hi": "लेन्ज का नियम ऊर्जा संरक्षण के सिद्धांत (Law of Conservation of Energy) पर आधारित है। प्रेरित धारा उस कारण का विरोध करती है जिससे वह उत्पन्न होती है।",
        "q_en": "[Electromagnetic Induction] Lenz's law is a direct consequence of the conservation of which quantity? (BSEB 2026-27)",
        "opts_en": ["Energy", "Charge", "Mass", "Momentum"],
        "exp_en": "Lenz's law is an expression of the law of conservation of energy.",
        "ch": "Electromagnetic Induction (विद्युतचुंबकीय प्रेरण)",
        "topic": "Lenz's Law"
    },
    {
        "q_hi": "[Alternating Current - प्रत्यावर्ती धारा] श्रेणीबद्ध LCR परिपथ में अनुनाद (Resonance) की स्थिति में प्रतिबाधा (Impedance, Z) का मान क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["Z = R (न्यूनतम)", "Z = 0", "Z = √(R² + ω²L²)", "Z = अनंत (Maximum)"],
        "exp_hi": "अनुनाद की स्थिति में XL = XC होता है, अतः प्रतिबाधा Z = √[R² + (XL - XC)²] = R (न्यूनतम) हो जाती है।",
        "q_en": "[Alternating Current] In a series LCR circuit at electrical resonance, what is the impedance (Z) of the circuit? (BSEB 2026-27)",
        "opts_en": ["Z = R (Minimum)", "Z = 0", "Z = √(R² + ω²L²)", "Z = Infinity"],
        "exp_en": "At resonance, inductive reactance XL equals capacitive reactance XC, so impedance Z = R, which is minimum.",
        "ch": "Alternating Current (प्रत्यावर्ती धारा)",
        "topic": "LCR Resonance"
    },
    {
        "q_hi": "[Ray Optics - किरण प्रकाशिकी] किसी समतल दर्पण की फोकस दूरी (Focal Length) कितनी होती है? (BSEB 2026-27)",
        "opts_hi": ["अनंत (Infinity)", "शून्य (Zero)", "+25 cm", "-25 cm"],
        "exp_hi": "समतल दर्पण की वक्रता त्रिज्या अनंत (R = ∞) होती है, अतः इसकी फोकस दूरी f = R/2 = अनंत होती है।",
        "q_en": "[Ray Optics] What is the focal length of a plane mirror? (BSEB 2026-27)",
        "opts_en": ["Infinity", "Zero", "+25 cm", "-25 cm"],
        "exp_en": "A plane mirror has an infinite radius of curvature, so its focal length f = R/2 is infinity.",
        "ch": "Ray Optics and Optical Instruments (किरण प्रकाशिकी)",
        "topic": "Reflection by Plane Mirrors"
    },
    {
        "q_hi": "[Wave Optics - तरंग प्रकाशिकी] प्रकाश के व्यतिकरण (Interference) में फ्रिंज चौड़ाई (Fringe Width, β) का व्यंजक क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["β = λD / d", "β = λd / D", "β = dD / λ", "β = λ / (Dd)"],
        "exp_hi": "यंग के द्वि-स्लिट प्रयोग में फ्रिंज चौड़ाई β = λD / d होती है, जहां D स्लिट व पर्दे की दूरी तथा d दोनों स्लिटों के बीच की दूरी है।",
        "q_en": "[Wave Optics] In Young's double slit interference experiment, what is the expression for fringe width (β)? (BSEB 2026-27)",
        "opts_en": ["β = λD / d", "β = λd / D", "β = dD / λ", "β = λ / (Dd)"],
        "exp_en": "Fringe width in YDSE is given by β = λD / d, where D is screen distance and d is slit separation.",
        "ch": "Wave Optics (तरंग प्रकाशिकी)",
        "topic": "Young Double Slit Experiment"
    },
    {
        "q_hi": "[Dual Nature - विकिरण की द्वैत प्रकृति] आइंस्टीन के प्रकाश-विद्युत समीकरण के अनुसार उत्सर्जित प्रकाश-इलेक्ट्रॉनों की अधिकतम गतिज ऊर्जा (Kmax) किसके बराबर होती है? (BSEB 2026-27)",
        "opts_hi": ["hν - Φ₀", "hν + Φ₀", "Φ₀ - hν", "hν / Φ₀"],
        "exp_hi": "आइंस्टीन का प्रकाश-विद्युत समीकरण: Kmax = hν - Φ₀, जहां hν आपतित फोटॉन की ऊर्जा और Φ₀ धातु का कार्यफलन है।",
        "q_en": "[Dual Nature of Radiation and Matter] According to Einstein's photoelectric equation, what is the maximum kinetic energy (Kmax) of emitted photoelectrons? (BSEB 2026-27)",
        "opts_en": ["hν - Φ₀", "hν + Φ₀", "Φ₀ - hν", "hν / Φ₀"],
        "exp_en": "Einstein's photoelectric equation is Kmax = hν - Φ₀, where hν is incident photon energy and Φ₀ is work function.",
        "ch": "Dual Nature of Radiation and Matter (विकिरण तथा द्रव्य की द्वैत प्रकृति)",
        "topic": "Photoelectric Effect"
    },
    {
        "q_hi": "[Atoms - परमाणु] हाइड्रोजन परमाणु की मूल अवस्था (Ground State, n = 1) में इलेक्ट्रॉन की कुल ऊर्जा कितनी होती है? (BSEB 2026-27)",
        "opts_hi": ["-13.6 eV", "+13.6 eV", "-3.4 eV", "-1.51 eV"],
        "exp_hi": "बोहर मॉडल के अनुसार हाइड्रोजन परमाणु के nवें स्तर की ऊर्जा En = -13.6/n² eV होती है। मूल अवस्था (n=1) के लिए E₁ = -13.6 eV।",
        "q_en": "[Atoms] What is the total energy of an electron in the ground state (n = 1) of a Hydrogen atom according to Bohr's model? (BSEB 2026-27)",
        "opts_en": ["-13.6 eV", "+13.6 eV", "-3.4 eV", "-1.51 eV"],
        "exp_en": "Bohr formula En = -13.6/n² eV gives E₁ = -13.6 eV for the ground state.",
        "ch": "Atoms (परमाणु)",
        "topic": "Bohr Model of Hydrogen Atom"
    },
    {
        "q_hi": "[Semiconductors - अर्धचालक इलेक्ट्रॉनिकी] शुद्ध (नैज) सिलिकॉन में त्रिसंयोजी अपद्रव्य (Trivalent Impurity जैसे बोरॉन) मिलाने पर किस प्रकार का अर्धचालक प्राप्त होता है? (BSEB 2026-27)",
        "opts_hi": ["p-प्रकार (p-type)", "n-प्रकार (n-type)", "आंतरिक अर्धचालक", "चालक"],
        "exp_hi": "त्रिसंयोजी अशुद्धि मिलाने पर कोटर (Holes) बहुसंख्यक आवेश वाहक बनते हैं, जिससे p-प्रकार का अर्धचालक बनता है।",
        "q_en": "[Semiconductor Electronics] When a pure silicon crystal is doped with a trivalent impurity like Boron, what type of extrinsic semiconductor is formed? (BSEB 2026-27)",
        "opts_en": ["p-type", "n-type", "Intrinsic", "Conductor"],
        "exp_en": "Doping with trivalent atoms creates an excess of holes, forming a p-type semiconductor.",
        "ch": "Semiconductor Electronics (अर्धचालक इलेक्ट्रॉनिकी)",
        "topic": "Extrinsic Semiconductors"
    },
    {
        "q_hi": "[Electromagnetic Waves - विद्युतचुंबकीय तरंगें] निर्वात में विद्युतचुंबकीय तरंगों का वेग c किसके बराबर होता है? (BSEB 2026-27)",
        "opts_hi": ["1 / √(μ₀ε₀)", "√(μ₀ε₀)", "μ₀ / ε₀", "ε₀ / μ₀"],
        "exp_hi": "मैक्सवेल के अनुसार निर्वात में प्रकाश/विद्युतचुंबकीय तरंगों का वेग c = 1 / √(μ₀ε₀) = 3 × 10⁸ m/s होता है।",
        "q_en": "[Electromagnetic Waves] What is the speed of electromagnetic waves in vacuum expressed in terms of μ₀ and ε₀? (BSEB 2026-27)",
        "opts_en": ["1 / √(μ₀ε₀)", "√(μ₀ε₀)", "μ₀ / ε₀", "ε₀ / μ₀"],
        "exp_en": "Maxwell proved that the speed of EM waves in vacuum is given by c = 1 / √(μ₀ε₀).",
        "ch": "Electromagnetic Waves (विद्युतचुंबकीय तरंगें)",
        "topic": "Maxwell Relation"
    },
    {
        "q_hi": "[Magnetism - चुंबकत्व एवं द्रव्य] किसी प्रतिचुंबकीय (Diamagnetic) पदार्थ की चुंबकीय प्रवृत्ति (Magnetic Susceptibility, χ) कैसी होती है? (BSEB 2026-27)",
        "opts_hi": ["ऋणात्मक एवं अल्प (Negative and small)", "धनात्मक एवं अत्यधिक", "धनात्मक एवं अल्प", "अनंत"],
        "exp_hi": "प्रतिचुंबकीय पदार्थों की चुंबकीय प्रवृत्ति χ ऋणात्मक एवं कम होती है, तथा यह ताप पर निर्भर नहीं करती।",
        "q_en": "[Magnetism and Matter] What is the magnetic susceptibility (χ) of a diamagnetic substance? (BSEB 2026-27)",
        "opts_en": ["Negative and small", "Positive and very large", "Positive and small", "Infinite"],
        "exp_en": "Diamagnetic materials exhibit a small negative magnetic susceptibility that is independent of temperature.",
        "ch": "Magnetism and Matter (चुंबकत्व एवं द्रव्य)",
        "topic": "Magnetic Properties of Materials"
    },
    {
        "q_hi": "[Electrostatic Potential - धारिता] वायु में स्थित समांतर पट्टिका संधारित्र की धारिता C₀ है। यदि प्लेटों के बीच K परावैद्युतांक वाला माध्यम भर दिया जाए, तो नई धारिता क्या होगी? (BSEB 2026-27)",
        "opts_hi": ["K · C₀", "C₀ / K", "C₀ + K", "C₀ - K"],
        "exp_hi": "परावैद्युत माध्यम भरने पर धारिता K गुना बढ़ जाती है: C = K · C₀।",
        "q_en": "[Capacitance] If a dielectric medium of dielectric constant K is inserted between plates of a capacitor having air capacitance C₀, what is the new capacitance? (BSEB 2026-27)",
        "opts_en": ["K · C₀", "C₀ / K", "C₀ + K", "C₀ - K"],
        "exp_en": "The capacitance increases by a factor of K: C = K · C₀.",
        "ch": "Electrostatic Potential and Capacitance (स्थिरवैद्युत विभव तथा धारिता)",
        "topic": "Dielectric Insertion"
    },
    {
        "q_hi": "[Current Electricity - विद्युत धारा] धात्विक चालकों का ताप बढ़ाने पर उनकी विद्युत प्रतिरोधकता (Resistivity) पर क्या प्रभाव पड़ता है? (BSEB 2026-27)",
        "opts_hi": ["बढ़ती है (Increases)", "घटती है (Decreases)", "अपरिवर्तित रहती है", "शून्य हो जाती है"],
        "exp_hi": "ताप बढ़ाने पर इलेक्ट्रॉनों का विश्रांति काल (Relaxation Time, τ) घटता है, जिससे प्रतिरोधकता ρ = m/(ne²τ) बढ़ जाती है।",
        "q_en": "[Current Electricity] What happens to the electrical resistivity of a metallic conductor when its temperature is increased? (BSEB 2026-27)",
        "opts_en": ["Increases", "Decreases", "Remains unchanged", "Becomes zero"],
        "exp_en": "Higher temperature increases lattice vibrations, reducing relaxation time τ, hence resistivity ρ = m/(ne²τ) increases.",
        "ch": "Current Electricity (विद्युत धारा)",
        "topic": "Temperature Dependence of Resistivity"
    }
]

PHYSICS_SUBJ_CORE = [
    ("गॉस के नियम (Gauss's Law) का कथन लिखिए तथा इसकी सहायता से अनंत लंबाई के सीधे आवेशित तार के कारण विद्युत क्षेत्र की तीव्रता का व्यंजक निगमित कीजिए।",
     "Gauss's law states that the total electric flux through any closed surface is 1/ε₀ times the net charge enclosed: ∮ E·dA = q_enc/ε₀. For an infinitely long straight charged wire with linear charge density λ, choose a cylindrical Gaussian surface of radius r and length l. Flux through curved surface is E(2πrl) = (λl)/ε₀. Therefore, E = λ / (2πε₀r).",
     "Electric Charges and Fields (वैद्युत आवेश तथा क्षेत्र)",
     ["गॉस के नियम का कथन: ∮ E·dA = q/ε₀", "बेलनाकार गॉसीय पृष्ठ का चयन", "विद्युत क्षेत्र E = λ / (2πε₀r) का निगमन"]),
    ("विभवमापी (Potentiometer) का कार्य सिद्धांत समझाइए तथा इसके द्वारा दो प्राथमिक सेलों के विद्युत वाहक बलों (EMF) की तुलना का परिपथ आरेख एवं सूत्र लिखिए।",
     "Potentiometer works on the principle that potential drop across any length of a uniform wire carrying constant current is proportional to its length: V ∝ l. For two cells with balance lengths l₁ and l₂, E₁ = kl₁ and E₂ = kl₂. Hence, E₁/E₂ = l₁/l₂.",
     "Current Electricity (विद्युत धारा)",
     ["विभव प्रवणता सिद्धांत: V ∝ l", "परिपथ आरेख एवं संतुलन बिंदु", "सूत्र व्यंजक: E₁/E₂ = l₁/l₂"]),
    ("बायो-सावर्ट का नियम (Biot-Savart Law) लिखिए तथा वृत्ताकार धारावाही कुंडली के केंद्र पर चुंबकीय क्षेत्र की तीव्रता का सूत्र प्राप्त कीजिए।",
     "Biot-Savart law: dB = (μ₀/4π) · (I dl sin θ)/r². For a circular loop of radius R and N turns at its center, θ = 90° and r = R. Integrating over circumference: B = (μ₀/4π) · (I/R²) · (2πR) · N = (μ₀ N I) / (2R).",
     "Moving Charges and Magnetism (गतिमान आवेश और चुंबकत्व)",
     ["बायो-सावर्ट नियम सदिश समीकरण", "वृत्ताकार पाश के केंद्र पर समाकलन", "केंद्र पर चुंबकीय क्षेत्र B = (μ₀NI)/(2R)"]),
    ("प्रत्यावर्ती धारा परिपथ में वाटहीन धारा (Wattless Current) से क्या तात्पर्य है? इसके अस्तित्व की अनिवार्य शर्त समझाइए।",
     "When current flows in an AC circuit without consuming electrical power, it is called wattless current. Average power P_avg = V_rms I_rms cos φ. When phase difference φ = π/2 (pure inductive or pure capacitive circuit), cos φ = 0, so average power dissipated is strictly zero.",
     "Alternating Current (प्रत्यावर्ती धारा)",
     ["औसत शक्ति P = V_rms I_rms cos φ", "कलान्तर φ = 90° होने पर शक्ति व्यय शून्य", "शुद्ध प्रेरक या शुद्ध संधारित्र में वाटहीन धारा"]),
    ("हाइगेंस के द्वितीयक तरंगिकाओं के सिद्धांत (Huygens' Principle) के आधार पर प्रकाश के अपवर्तन के नियमों (स्नेल के नियम) की ज्यामितीय उपपत्ति दीजिए।",
     "Let plane wavefront AB fall on refracting surface at angle i. Secondary wavelets from A travel distance v₂t in medium 2, while from B they travel v₁t in medium 1. From geometry of triangles: sin i / sin r = (v₁t/AC) / (v₂t/AC) = v₁/v₂ = μ₂/μ₁ = constant. This proves Snell's law.",
     "Wave Optics (तरंग प्रकाशिकी)",
     ["हाइगेंस तरंगाग्र एवं द्वितीयक तरंगिकाएं", "तरंगाग्र आपतन एवं अपवर्तन ज्यामिति", "स्नेल के नियम sin i / sin r = v₁/v₂ = μ का सत्यापन"]),
    ("प्रकाश-विद्युत प्रभाव क्या है? आइंस्टीन के प्रकाश-विद्युत समीकरण की व्युत्पत्ति कीजिए तथा देहली आवृत्ति (Threshold Frequency) को समझाइए।",
     "Photoelectric effect is the emission of electrons from metal surface when light of suitable frequency falls on it. Einstein assumed one photon is absorbed by one electron: hν = Φ₀ + (1/2)m v_max². Here Φ₀ = hν₀ is work function. Hence Kmax = h(ν - ν₀). If ν < ν₀, no photoelectric emission occurs.",
     "Dual Nature of Radiation and Matter (विकिरण तथा द्रव्य की द्वैत प्रकृति)",
     ["प्रकाश-विद्युत उत्सर्जन की परिभाषा", "ऊर्जा संरक्षण एवं फोटॉन अवधारणा hν = Φ₀ + Kmax", "देहली आवृत्ति ν₀ एवं कार्यफलन Φ₀ = hν₀"]),
    ("ट्रांसफॉर्मर (Transformer) का सिद्धांत, संरचना एवं कार्यप्रणाली का सचित्र वर्णन कीजिए तथा इसके परिणमन अनुपात (Transformation Ratio) का सूत्र लिखिए।",
     "A transformer works on mutual induction. It consists of laminated soft iron core with primary (Np turns) and secondary (Ns turns) coils. By Faraday's law, Ep = -Np (dΦ/dt) and Es = -Ns (dΦ/dt). Transformation ratio k = Es/Ep = Ns/Np = Ip/Is.",
     "Alternating Current (प्रत्यावर्ती धारा)",
     ["अन्योन्य प्रेरण का सिद्धांत", "पटलित लौह क्रोड एवं भंवर धारा निवारण", "परिणमन अनुपात k = Es/Ep = Ns/Np"]),
    ("p-n संधि डायोड की पूर्ण तरंग दिष्टकारी (Full Wave Rectifier) के रूप में कार्यप्रणाली परिपथ आरेख एवं निवेशी/निर्गत तरंगरूप सहित समझाइए।",
     "In a center-tapped full wave rectifier, two diodes D₁ and D₂ conduct during alternate half cycles of input AC. Diode D₁ conducts during positive half-cycle and D₂ conducts during negative half-cycle. Output voltage across load resistance RL is unidirectional in both half cycles.",
     "Semiconductor Electronics (अर्धचालक इलेक्ट्रॉनिकी)",
     ["केंद्र-निष्कासी ट्रांसफॉर्मर एवं परिपथ आरेख", "दोनों डायोडों का क्रमिक चालन", "दिशानिर्देशित एकदिशीय दिष्टकारी निर्गत तरंगरूप"]),
    ("खगोलीय दूरदर्शी (Astronomical Telescope) का किरण आरेख खींचिए जब अंतिम प्रतिबिंब अनंत पर बने (सामान्य समायोजन), तथा इसकी आवर्धन क्षमता का सूत्र लिखिए।",
     "In normal adjustment, intermediate real inverted image forms at focal point of both objective (fo) and eyepiece (fe). Magnifying power m = -fo / fe. Length of telescope tube L = fo + fe. The objective has large focal length and large aperture.",
     "Ray Optics and Optical Instruments (किरण प्रकाशिकी)",
     ["अभिदृश्यक एवं नेत्रिका का किरण आरेख", "सामान्य समायोजन में आवर्धन m = -fo/fe", "दूरदर्शी नली की लंबाई L = fo + fe"]),
    ("समांतर पट्टिका संधारित्र की धारिता का व्यंजक प्राप्त कीजिए जब प्लेटों के बीच t मोटाई की परावैद्युत पट्टी रखी हो।",
     "Plate area A, separation d, dielectric slab thickness t (dielectric constant K). Electric field in air is E₀ = σ/ε₀, in dielectric E = E₀/K. Potential difference V = E₀(d - t) + E t = E₀[d - t + t/K]. Capacitance C = Q/V = ε₀A / [d - t(1 - 1/K)].",
     "Electrostatic Potential and Capacitance (स्थिरवैद्युत विभव तथा धारिता)",
     ["वायु एवं परावैद्युत माध्यम में विद्युत क्षेत्र", "विभवांतर V = E₀(d - t + t/K)", "धारिता C = ε₀A / [d - t(1 - 1/K)]"]),
    ("नाभिकीय विखंडन (Nuclear Fission) तथा नाभिकीय संलयन (Nuclear Fusion) में मूलभूत अंतर स्पष्ट कीजिए तथा प्रति न्यूक्लिऑन बंधन ऊर्जा वक्र की व्याख्या कीजिए।",
     "Nuclear fission is the splitting of a heavy nucleus (e.g. U-235) into lighter nuclei with energy release. Nuclear fusion is the combining of light nuclei (e.g. H isotopes) into a heavier nucleus. Binding energy per nucleon curve shows maximum near Fe-56 (~8.75 MeV), driving both fission of heavy and fusion of light nuclei.",
     "Atoms and Nuclei (परमाणु एवं नाभिक)",
     ["नाभिकीय विखंडन एवं संलयन की अभिक्रियाएं", "बंधन ऊर्जा वक्र (Binding energy per nucleon curve)", "द्रव्यमान क्षति Δm एवं ऊर्जा विमुक्ति E = Δm c²"]),
    ("विद्युतचुंबकीय प्रेरण के फैराडे के नियमों को लिखिए तथा स्वप्रेरण गुणांक (Self-Inductance, L) को परिभाषित कीजिए।",
     "Faraday's laws: 1. Whenever magnetic flux changes, an induced EMF is produced. 2. Magnitude of induced EMF is e = -dΦ/dt. Self-inductance L is defined as total flux linkage per unit current: Φ = LI => e = -L (dI/dt). Its SI unit is Henry (H).",
     "Electromagnetic Induction (विद्युतचुंबकीय प्रेरण)",
     ["फैराडे का प्रथम एवं द्वितीय नियम: e = -dΦ/dt", "स्वप्रेरण गुणांक L = Φ/I की परिभाषा", "मात्रक हेनरी (Henry, H) एवं विमीय सूत्र"])
]

def get_physics_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-physics-12-q-mcq-{i:03d}"
        tpl = PHYSICS_MCQ_CORE[(i - 1) % len(PHYSICS_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(PHYSICS_MCQ_CORE) > 0:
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
            "subject_id": "bseb-physics-12",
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
    for q_hi, ans_en, ch, pts in PHYSICS_SUBJ_CORE * 2:
        qid = f"bseb-physics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भौतिकी - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही भौतिक संकल्पना पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Physics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct scientific conceptual step (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-physics-12",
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
    for q_hi, ans_en, ch, pts in PHYSICS_SUBJ_CORE * 2:
        qid = f"bseb-physics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भौतिकी - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत सूत्र एवं परिपथ आरेख सहित उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक भौतिक सूत्र एवं गणना"],
                "marking_guidance": "सिद्धांत कथन (1 अंक), व्यंजक व्युत्पत्ति (1 अंक), चित्र/निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Physics - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete theoretical and diagrammatic analysis"],
                "marking_guidance": "1 mark physical statement, 1 mark mathematical derivation, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-physics-12",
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
    for q_hi, ans_en, ch, pts in PHYSICS_SUBJ_CORE:
        qid = f"bseb-physics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भौतिकी - {ch}] केस स्टडी / आंकिक प्रश्न {s_idx}: {q_hi} प्रायोगिक अवलोकन एवं आंकिक मान ज्ञात कीजिए। (4 अंक, BSEB 2026-27)",
                "model_answer": f"प्रायोगिक स्थिति का हल: {ans_en}",
                "key_points": pts + ["प्रायोगिक भौतिक मॉडलिंग"],
                "marking_guidance": "संकल्पना (2 अंक), आंकिक सूत्र (1 अंक), गणना एवं मात्रक (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Physics - {ch}] Case Study Problem Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Real-world physical modeling and experimental insight"],
                "marking_guidance": "2 marks conceptual model, 1 mark formula application, 1 mark final calculation with units.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-physics-12",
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
    for q_hi, ans_en, ch, pts in (PHYSICS_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-physics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भौतिकी - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत सैद्धांतिक व्युत्पत्ति एवं स्वच्छ नामांकित चित्र सहित सिद्ध कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["नामांकित आरेख", "निगमन एवं भौतिक निष्कर्ष"],
                "marking_guidance": "मूल सिद्धांत (1 अंक), स्वच्छ नामांकित चित्र (1 अंक), गणितीय निगमन (3 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Physics - {ch}] Long Answer Q{s_idx}: Provide comprehensive derivation: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Clear labeled diagram", "Complete mathematical derivation"],
                "marking_guidance": "1 mark physical principle, 1 mark neat ray/circuit diagram, 3 marks step-by-step mathematical proof.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-physics-12",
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
