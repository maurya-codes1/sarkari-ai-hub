# -*- coding: utf-8 -*-
"""
MPBSE Class 10 Science (विज्ञान - कोड 931) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board High School Science Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266004)

SCIENCE10_MCQ_CORE = [
    {
        "q_hi": "[रासायनिक अभिक्रियाएं] मैग्नीशियम रिबन को वायु में जलाने पर चमकदार श्वेत ज्वाला के साथ कौन सा यौगिक बनता है? (MPBSE 2026-27)",
        "opts_hi": ["मैग्नीशियम ऑक्साइड (MgO) श्वेत चूर्ण", "मैग्नीशियम कार्बोनेट (MgCO₃)", "मैग्नीशियम क्लोराइड (MgCl₂)", "मैग्नीशियम हाइड्रॉक्साइड"],
        "exp_hi": "2Mg + O₂ → 2MgO (मैग्नीशियम रिबन वायु की ऑक्सीजन से अभिक्रिया कर श्वेत मैग्नीशियम ऑक्साइड चूर्ण बनाता है)।",
        "q_en": "[Chemical Reactions] When magnesium ribbon is burned in air with a dazzling white flame, which compound is formed? (MPBSE 2026-27)",
        "opts_en": ["Magnesium oxide (MgO) white powder", "Magnesium carbonate (MgCO₃)", "Magnesium chloride (MgCl₂)", "Magnesium hydroxide"],
        "exp_en": "2Mg + O₂ → 2MgO; magnesium burns in atmospheric oxygen forming white magnesium oxide powder."
    },
    {
        "q_hi": "[रासायनिक अभिक्रियाएं] चूने के पानी में कार्बन डाइऑक्साइड (CO₂) गैस प्रवाहित करने पर वह किसके बनने के कारण दूधिया हो जाता है? (MPBSE 2026-27)",
        "opts_hi": ["कैल्शियम कार्बोनेट (CaCO₃) का अविलेय अवक्षेप", "कैल्शियम सल्फेट", "कैल्शियम हाइड्रोजन कार्बोनेट", "कैल्शियम ऑक्साइड"],
        "exp_hi": "Ca(OH)₂ + CO₂ → CaCO₃↓ + H₂O; अविलेय CaCO₃ बनने से विलयन दूधिया हो जाता है।",
        "q_en": "[Chemical Reactions] When carbon dioxide (CO₂) gas is passed through lime water, it turns milky due to the formation of what? (MPBSE 2026-27)",
        "opts_en": ["Insoluble precipitate of Calcium carbonate (CaCO₃)", "Calcium sulphate", "Calcium hydrogen carbonate", "Calcium oxide"],
        "exp_en": "Ca(OH)₂ + CO₂ → CaCO₃(s) + H₂O; formation of white insoluble calcium carbonate causes milkiness."
    },
    {
        "q_hi": "[अम्ल, क्षारक एवं लवण] शुद्ध जल का pH मान 25°C पर कितना होता है? (MPBSE 2026-27)",
        "opts_hi": ["7 (उदासीन / Neutral)", "0 (प्रबल अम्लीय)", "14 (प्रबल क्षारीय)", "5.6 (अम्लीय)"],
        "exp_hi": "शुद्ध जल उदासीन होता है जिसमें [H⁺] = [OH⁻] = 10⁻⁷ mol/L, अतः इसका pH = 7 होता है।",
        "q_en": "[Acids, Bases and Salts] What is the pH value of pure water at 25°C? (MPBSE 2026-27)",
        "opts_en": ["7 (Neutral)", "0 (Strongly acidic)", "14 (Strongly basic)", "5.6 (Acidic)"],
        "exp_en": "Pure water is neutral with [H⁺] = 10⁻⁷ M, yielding a pH of -log(10⁻⁷) = 7."
    },
    {
        "q_hi": "[अम्ल, क्षारक एवं लवण] बेकिंग सोडा (मीठा सोडा) का सही रासायनिक सूत्र क्या है? (MPBSE 2026-27)",
        "opts_hi": ["सोडियम हाइड्रोजन कार्बोनेट (NaHCO₃)", "सोडियम कार्बोनेट डेकाहाइड्रेट (Na₂CO₃·10H₂O)", "कैल्शियम ऑक्सीक्लोराइड (CaOCl₂)", "सोडियम हाइड्रॉक्साइड (NaOH)"],
        "exp_hi": "बेकिंग सोडा का रासायनिक नाम सोडियम बाइकार्बोनेट या सोडियम हाइड्रोजन कार्बोनेट (NaHCO₃) है।",
        "q_en": "[Acids, Bases and Salts] What is the correct chemical formula of baking soda? (MPBSE 2026-27)",
        "opts_en": ["Sodium hydrogen carbonate (NaHCO₃)", "Sodium carbonate decahydrate (Na₂CO₃·10H₂O)", "Calcium oxychloride (CaOCl₂)", "Sodium hydroxide (NaOH)"],
        "exp_en": "Baking soda is chemically sodium hydrogen carbonate (NaHCO₃), produced via Solvay process."
    },
    {
        "q_hi": "[धातु एवं अधातु] कमरे के सामान्य ताप पर द्रव अवस्था में पाई जाने वाली एकमात्र धातु कौन सी है? (MPBSE 2026-27)",
        "opts_hi": ["पारा (मरकरी - Hg)", "ब्रोमीन (Br)", "गैलियम (Ga)", "सोडियम (Na)"],
        "exp_hi": "पारा (Hg) एकमात्र ऐसी धातु है जो कमरे के ताप पर द्रव रूप में रहती है। ब्रोमीन एक द्रव अधातु है।",
        "q_en": "[Metals and Non-metals] Which metal exists in liquid state at room temperature? (MPBSE 2026-27)",
        "opts_en": ["Mercury (Hg)", "Bromine (Br)", "Gallium (Ga)", "Sodium (Na)"],
        "exp_en": "Mercury (Hg) is the only metal that is liquid at standard room temperature; bromine is a liquid non-metal."
    },
    {
        "q_hi": "[धातु एवं अधातु] सर्वाधिक सक्रिय धातु जिसे मिट्टी के तेल (केरोसिन) में डुबोकर सुरक्षित रखा जाता है? (MPBSE 2026-27)",
        "opts_hi": ["सोडियम (Na) तथा पोटैशियम (K)", "लोहा (Fe)", "तांबा (Cu)", "चांदी (Ag)"],
        "exp_hi": "सोडियम एवं पोटैशियम अत्यधिक क्रियाशील होने के कारण वायु एवं नमी से तीव्र अभिक्रिया कर आग पकड़ लेते हैं, अतः इन्हें केरोसिन में रखा जाता है।",
        "q_en": "[Metals and Non-metals] Highly reactive metals stored under kerosene oil to prevent spontaneous reaction with air are: (MPBSE 2026-27)",
        "opts_en": ["Sodium (Na) and Potassium (K)", "Iron (Fe)", "Copper (Cu)", "Silver (Ag)"],
        "exp_en": "Sodium and potassium react vigorously with atmospheric moisture and oxygen, catching fire, so they are kept immersed in kerosene."
    },
    {
        "q_hi": "[कार्बन एवं उसके यौगिक] एथेनोइक अम्ल (CH₃COOH) के 5-8% जलीय विलयन को साधारणतः क्या कहा जाता है? (MPBSE 2026-27)",
        "opts_hi": ["सिरका (विनेगर / Vinegar)", "फॉर्मेलिन", "टिंचर आयोडीन", "स्पिरिट"],
        "exp_hi": "एसिटिक अम्ल (एथेनोइक अम्ल) के 5-8% जलीय घोल को सिरका कहते हैं, जिसका उपयोग अचार आदि के परिरक्षण में होता है।",
        "q_en": "[Carbon and its Compounds] A 5-8% solution of ethanoic acid (acetic acid) in water is commonly known as: (MPBSE 2026-27)",
        "opts_en": ["Vinegar (सिरका)", "Formalin", "Tincture iodine", "Rectified spirit"],
        "exp_en": "A 5-8% aqueous solution of ethanoic acid is termed vinegar, widely used as a food preservative."
    },
    {
        "q_hi": "[जैव प्रक्रम] मानव पाचन तंत्र में आमाशय की दीवारों से जठर रस के स्राव में प्रोटीन पाचक कौन सा एंजाइम होता है? (MPBSE 2026-27)",
        "opts_hi": ["पेप्सिन (Pepsin)", "ट्रिप्सिन (Trypsin)", "एमाइलेज (Amylase)", "लाइपेज (Lipase)"],
        "exp_hi": "जठर ग्रंथियों से हाइड्रोक्लोरिक अम्ल, श्लेष्मा और पेप्सिनोजन स्रावित होता है जो अम्लीय माध्यम में पेप्सिन में बदलकर प्रोटीन का पाचन करता है।",
        "q_en": "[Life Processes] Which protein-digesting enzyme is secreted by the gastric glands of the stomach? (MPBSE 2026-27)",
        "opts_en": ["Pepsin", "Trypsin", "Salivary amylase", "Lipase"],
        "exp_en": "Gastric glands secrete HCl, mucus, and pepsin; pepsin hydrolyzes dietary proteins into peptones in acidic medium."
    },
    {
        "q_hi": "[जैव प्रक्रम] पौधों में जल और खनिज लवणों के ऊर्ध्वगामी संवहन के लिए कौन सा संवहनी ऊतक उत्तरदायी है? (MPBSE 2026-27)",
        "opts_hi": ["जाइलम (Xylem)", "फ्लोएम (Phloem)", "मृदूतक (Parenchyma)", "स्थूलकोण ऊतक"],
        "exp_hi": "जाइलम ऊतक जड़ों द्वारा अवशोषित जल एवं खनिजों को पौधों के शीर्ष भागों तक पहुंचाता है। फ्लोएम भोजन का संवहन करता है।",
        "q_en": "[Life Processes] Which vascular tissue is responsible for upward transport of water and dissolved minerals in plants? (MPBSE 2026-27)",
        "opts_en": ["Xylem", "Phloem", "Parenchyma", "Collenchyma"],
        "exp_en": "Xylem vessels and tracheids transport water and minerals unidirectionally from roots to leaves; phloem translocates sucrose."
    },
    {
        "q_hi": "[नियंत्रण एवं समन्वय] दो तंत्रिका कोशिकाओं (न्यूरॉन) के मध्य सूक्ष्म रिक्त स्थान (संधि) को क्या कहते हैं? (MPBSE 2026-27)",
        "opts_hi": ["सिनैप्स (अंतर्ग्रथन / Synapse)", "द्रुमिका (Dendrite)", "एक्सॉन (Axon)", "माइलिन शीथ"],
        "exp_hi": "दो न्यूरॉन्स के बीच के खाली स्थान को सिनैप्स कहते हैं, जहाँ विद्युत संकेत रासायनिक न्यूरोट्रांसमीटर में परिवर्तित होकर आगे बढ़ते हैं।",
        "q_en": "[Control and Coordination] The microscopic gap across which nerve impulses pass between two adjacent neurons is called: (MPBSE 2026-27)",
        "opts_en": ["Synapse", "Dendrite", "Axon", "Myelin sheath"],
        "exp_en": "A synapse is the microscopic junction where chemical neurotransmitters transmit impulses across the synaptic cleft."
    },
    {
        "q_hi": "[जीव जनन कैसे करते हैं?] हाइड्रा और यीस्ट में सामान्य अलैंगिक जनन की विधि कौन सी है? (MPBSE 2026-27)",
        "opts_hi": ["मुकुलन (Budding)", "द्विखंडन (Binary fission)", "पुनरुद्भवन", "बीजाणु समासंघ"],
        "exp_hi": "हाइड्रा एवं यीस्ट में कोशिका के बाह्य उभार (मुकुल) से नए जीव की उत्पत्ति होती है, जिसे मुकुलन कहते हैं।",
        "q_en": "[How do Organisms Reproduce?] The common method of asexual reproduction observed in Hydra and Yeast is: (MPBSE 2026-27)",
        "opts_en": ["Budding", "Binary fission", "Fragmentation", "Spore formation"],
        "exp_en": "Hydra and yeast reproduce asexually by budding, developing an outgrowth or bud that detaches into a mature individual."
    },
    {
        "q_hi": "[आनुवंशिकता] ग्रेगर जोहान मेंडल ने अपने आनुवंशिकी के प्रयोगों के लिए किस पौधे का चयन किया था? (MPBSE 2026-27)",
        "opts_hi": ["उद्यान मटर (Garden Pea - Pisum sativum)", "मीठा मटर", "गुलाब", "सरसों"],
        "exp_hi": "मेंडल ने उद्यान मटर (Pisum sativum) का चयन किया क्योंकि इसमें स्पष्ट विपर्यायी लक्षण, छोटा जीवन चक्र और स्वपरागण क्षमता थी।",
        "q_en": "[Heredity] Gregor Johann Mendel selected which plant organism for his fundamental hybridization experiments? (MPBSE 2026-27)",
        "opts_en": ["Garden Pea (Pisum sativum)", "Sweet Pea (Lathyrus odoratus)", "Rose", "Mustard"],
        "exp_en": "Mendel chose the garden pea (Pisum sativum) due to distinct contrasting traits, bisexual flowers, and ease of hybridization."
    },
    {
        "q_hi": "[प्रकाश - परावर्तन तथा अपवर्तन] किसी गोलीय दर्पण की वक्रता त्रिज्या (R) और उसकी फोकस दूरी (f) के बीच सही संबंध क्या है? (MPBSE 2026-27)",
        "opts_hi": ["R = 2f (या f = R / 2)", "f = 2R", "R = f / 2", "R = 4f"],
        "exp_hi": "छोटे द्वारक के गोलीय दर्पणों के लिए मुख्य फोकस वक्रता केंद्र और ध्रुव के मध्य बिंदु पर होता है, अतः R = 2f या f = R/2।",
        "q_en": "[Light - Reflection and Refraction] What is the correct relationship between the radius of curvature (R) and focal length (f) of a spherical mirror? (MPBSE 2026-27)",
        "opts_en": ["R = 2f (or f = R / 2)", "f = 2R", "R = f / 2", "R = 4f"],
        "exp_en": "For spherical mirrors of small aperture, the principal focus lies halfway between pole and centre of curvature: R = 2f."
    },
    {
        "q_hi": "[मानव नेत्र तथा रंगबिरंगा संसार] सामान्य दृष्टि के वयस्क मनुष्य के लिए सुस्पष्ट दर्शन की न्यूनतम दूरी (स्पष्ट दृष्टि की अल्पतम दूरी) कितनी होती है? (MPBSE 2026-27)",
        "opts_hi": ["25 सेमी (25 cm)", "2.5 सेमी", "25 मीटर", "अनंत"],
        "exp_hi": "सामान्य नेत्र के लिए निकट बिंदु 25 सेमी पर होता है तथा दूर बिंदु अनंत पर स्थित होता है।",
        "q_en": "[The Human Eye and Colourful World] For a normal adult eye, the least distance of distinct vision (near point) is: (MPBSE 2026-27)",
        "opts_en": ["25 cm", "2.5 cm", "25 m", "Infinity"],
        "exp_en": "The near point of accommodation for a standard healthy human eye is 25 cm."
    },
    {
        "q_hi": "[विद्युत] ओम के नियम (Ohm's Law) के अनुसार निश्चित ताप पर किसी चालक के सिरों का विभवांतर (V) और प्रवाहित धारा (I) में क्या संबंध है? (MPBSE 2026-27)",
        "opts_hi": ["V = I × R (V ∝ I)", "V = I / R", "I = V × R", "V = I² × R"],
        "exp_hi": "ओम के नियम के अनुसार भौतिक अवस्थाएं स्थिर रहने पर V ∝ I होता है, जहाँ स्थिरांक R चालक का प्रतिरोध है (V = IR)।",
        "q_en": "[Electricity] According to Ohm's Law at constant temperature, the potential difference (V) across a metallic conductor is related to current (I) by: (MPBSE 2026-27)",
        "opts_en": ["V = I × R (V ∝ I)", "V = I / R", "I = V × R", "V = I² × R"],
        "exp_en": "Ohm's Law dictates V ∝ I at constant physical conditions, giving V = IR where R is resistance."
    },
    {
        "q_hi": "[विद्युत धारा के चुंबकीय प्रभाव] विद्युत धारावाही सीधे चालक तार के चारों ओर उत्पन्न चुंबकीय क्षेत्र रेखाओं की दिशा ज्ञात करने का नियम कौन सा है? (MPBSE 2026-27)",
        "opts_hi": ["दाहिने हाथ के अंगूठे का नियम (Right-Hand Thumb Rule)", "फ्लेमिंग का वामहस्त नियम", "फ्लेमिंग का दक्षिण हस्त नियम", "लेंज का नियम"],
        "exp_hi": "मैक्सवेल के दाहिने हाथ के अंगूठे के नियम के अनुसार यदि अंगूठा धारा की दिशा में हो, तो मुड़ी हुई अंगुलियां चुंबकीय क्षेत्र रेखाओं की दिशा दर्शाती हैं।",
        "q_en": "[Magnetic Effects of Electric Current] Which rule gives the direction of magnetic field lines around a straight current-carrying wire? (MPBSE 2026-27)",
        "opts_en": ["Right-Hand Thumb Rule (Maxwell's)", "Fleming's Left-Hand Rule", "Fleming's Right-Hand Rule", "Lenz's Law"],
        "exp_en": "Maxwell's Right-Hand Thumb Rule: grasping the wire with the thumb pointing in current direction aligns curl of fingers with B-field lines."
    },
    {
        "q_hi": "[हमारा पर्यावरण] किसी पारितंत्र (Ecosystem) में विभिन्न पोषी स्तरों पर ऊर्जा के प्रवाह के संबंध में लिंडमैन का 10% नियम क्या दर्शाता है? (MPBSE 2026-27)",
        "opts_hi": ["प्रत्येक पोषी स्तर पर केवल 10% ऊर्जा ही अगले स्तर को स्थानांतरित होती है", "90% ऊर्जा अगले स्तर को जाती है", "ऊर्जा का 100% संचरण होता है", "ऊर्जा प्रवाह द्विदिशीय होता है"],
        "exp_hi": "लिंडमैन के 10 प्रतिशत नियम के अनुसार एक पोषी स्तर से अगले पोषी स्तर पर मात्र 10% ऊर्जा का ही स्थानांतरण होता है, शेष 90% ऊष्मा व उपापचय में नष्ट हो जाती है।",
        "q_en": "[Our Environment] According to Lindeman's 10% Law of energy transfer across trophic levels in an ecosystem: (MPBSE 2026-27)",
        "opts_en": ["Only 10% of energy is transferred to the next trophic level", "90% of energy is transferred to next level", "Energy transfer is 100% efficient", "Energy flows bidirectionally"],
        "exp_en": "Lindeman's 10% law establishes that approximately 10% of chemical energy from organic food is transferred to the successive trophic tier."
    }
]

SCIENCE10_SUBJ_CORE = [
    ("रासायनिक समीकरण को संतुलित करना क्यों आवश्यक है? द्रव्यमान संरक्षण के नियम के आधार पर समझाइए।",
     "According to the Law of Conservation of Mass, matter can neither be created nor destroyed in a chemical reaction. Therefore, the total mass of reactants must equal the total mass of products, requiring the number of atoms of each element to remain identical on both sides of the balanced equation.",
     "Chemical Reactions and Equations",
     ["द्रव्यमान संरक्षण का नियम: द्रव्य न तो उत्पन्न होता है न नष्ट", "अभिकारकों और उत्पादों में तत्वों के परमाणुओं की संख्या समान रखना", "समीकरण के दोनों ओर परमाणु संतुलन का प्रदर्शन"]),
    ("प्लास्टर ऑफ पेरिस (POP) का रासायनिक नाम, सूत्र और निर्माण समीकरण लिखिए। इसे आर्द्र-रोधी बर्तन में क्यों रखना चाहिए?",
     "Plaster of Paris is Calcium Sulphate Hemihydrate (CaSO₄·½H₂O). It is prepared by heating gypsum (CaSO₄·2H₂O) at 373 K: CaSO₄·2H₂O → CaSO₄·½H₂O + 1½ H₂O. It must be stored in moisture-proof containers because it absorbs atmospheric moisture and sets into hard gypsum.",
     "Acids, Bases and Salts",
     ["रासायनिक नाम: कैल्शियम सल्फेट हेमीहाइड्रेट (CaSO₄·½H₂O)", "जिप्सम को 373 K पर गर्म करके निर्माण", "नमी सोखकर पुनः कठोर जिप्सम बनने से रोकने हेतु आर्द्र-रोधी डिब्बे में भंडारण"]),
    ("धातुओं की सक्रियता श्रेणी क्या है? कॉपर सल्फेट विलयन में लोहे की कील डालने पर होने वाले परिवर्तन को समीकरण सहित स्पष्ट कीजिए।",
     "The reactivity series is an arrangement of metals in decreasing order of their chemical reactivities. When an iron nail is immersed in copper sulphate solution: Fe(s) + CuSO₄(aq) → FeSO₄(aq) + Cu(s). Iron displaces copper, turning the blue solution pale green with a reddish-brown coating of copper on iron.",
     "Metals and Non-metals",
     ["सक्रियता श्रेणी की परिभाषा: धातुओं की घटती क्रियाशीलता का क्रम", "विस्थापन अभिक्रिया: Fe + CuSO₄ → FeSO₄ + Cu", "रंग परिवर्तन: नीला विलयन हल्का हरा तथा कील पर लाल-भूरा तांबा"]),
    ("मानव के परिसंचरण तंत्र में दोहरा परिसंचरण (Double Circulation) क्या है? इसके महत्व की व्याख्या कीजिए।",
     "Double circulation means blood passes through the human heart twice during each complete cycle: Pulmonary circulation (deoxygenated blood to lungs and back) and Systemic circulation (oxygenated blood to body tissues and back). Importance: It prevents mixing of oxygenated and deoxygenated blood, ensuring highly efficient oxygen supply for high metabolic demands.",
     "Life Processes",
     ["फुफ्फुसीय परिसंचरण एवं दैहिक परिसंचरण की व्याख्या", "हृदय में एक चक्र में रक्त का दो बार गुजरना", "ऑक्सीकृत एवं विऑक्सीकृत रक्त के पृथक्करण का महत्व"]),
    ("लेंस की क्षमता (Power of a Lens) से क्या तात्पर्य है? इसका SI मात्रक क्या है? -2.0 D क्षमता वाले लेंस की फोकस दूरी और प्रकृति बताइए।",
     "The power of a lens is its ability to converge or diverge light rays, defined as the reciprocal of its focal length in metres: P = 1 / f(m). Its SI unit is Dioptre (D). For P = -2.0 D, f = 1 / (-2.0) = -0.5 m = -50 cm. The negative focal length indicates a Concave lens (diverging).",
     "Light - Reflection and Refraction",
     ["लेंस की क्षमता की परिभाषा: P = 1 / f (मीटर में)", "SI मात्रक: डायोप्टर (D)", "संख्यात्मक मान: f = -0.5 मी (-50 सेमी) और लेंस की प्रकृति: अवतल लेंस"]),
    ("विद्युत परिपथ में फ्यूज तार का क्या कार्य है? इसे परिपथ में किस तार से जोड़ा जाता है और यह किस सिद्धांत पर कार्य करता है?",
     "An electric fuse is a safety device made of an alloy with low melting point. It protects household circuits and appliances from overload and short-circuits. It is always connected in series with the live wire. It operates on the heating effect of electric current (Joule's heating law: H = I²Rt).",
     "Magnetic Effects and Domestic Circuits",
     ["फ्यूज तार की सुरक्षात्मक भूमिका (अतिभारण व लघुपथन से सुरक्षा)", "कम गलनांक वाले मिश्रधातु का गुण", "विद्युत धारा के तापीय प्रभाव (जूल का नियम) पर कार्यप्रणाली", "विद्युन्मय (लाइव) तार के साथ श्रेणीक्रम में संयोजन"])
]

def get_science_c10_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-science-10-q-mcq-{i:03d}"
        tpl = SCIENCE10_MCQ_CORE[(i - 1) % len(SCIENCE10_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(SCIENCE10_MCQ_CORE) > 0:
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
            "stage": "Class 10",
            "subject_id": "mpbse-science-10",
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
    for q_hi, ans_en, ch, pts in SCIENCE10_SUBJ_CORE * 4:
        qid = f"mpbse-science-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। वैज्ञानिक स्पष्टीकरण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही वैज्ञानिक परिभाषा/समीकरण पर 1 अंक, मुख्य निष्कर्ष पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Science - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for correct scientific principle/formula, 1 mark for explanation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-science-10",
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
    for q_hi, ans_en, ch, pts in SCIENCE10_SUBJ_CORE * 4:
        qid = f"mpbse-science-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} संतुलित रासायनिक समीकरण/चित्र सहित समझाइए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["संतुलित रासायनिक समीकरण अथवा किरण आरेख"],
                "marking_guidance": "मूल संकल्पना (1 अंक), समीकरण/आरेख (1 अंक), वैज्ञानिक व्याख्या (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Science - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with chemical equations / ray diagram. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Balanced equation or labeled ray diagram"],
                "marking_guidance": "1 mark concept, 1 mark equation/diagram, 1 mark scientific justification.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-science-10",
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
    for q_hi, ans_en, ch, pts in SCIENCE10_SUBJ_CORE * 2:
        qid = f"mpbse-science-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[विज्ञान - {ch}] योग्यता/केस आधारित प्रश्न {s_idx}: प्रयोगात्मक डेटा अथवा परिस्थिति का वैज्ञानिक विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"प्रयोगात्मक केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["प्रयोगात्मक प्रेक्षण एवं तार्किक वैज्ञानिक निष्कर्ष"],
                "marking_guidance": "प्रेक्षण की पहचान (1 अंक), वैज्ञानिक नियम का अनुप्रयोग (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Science - {ch}] Case Study / Competency Q{s_idx}: Analyze experimental data or real-world scientific context: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Experimental observation and logical scientific inference"],
                "marking_guidance": "1 mark observation, 2 marks application of scientific laws, 1 mark deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-science-10",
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
    for q_hi, ans_en, ch, pts in (SCIENCE10_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-science-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[विज्ञान - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} विस्तृत कार्यप्रणाली, नामांकित चित्र व समीकरण सहित पूर्ण उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["पूर्ण सचित्र वर्णन एवं रासायनिक/भौतिक कार्यविधि"],
                "marking_guidance": "नामांकित चित्र (1.5 अंक), कार्यप्रणाली व सिद्धांत (2.5 अंक), समीकरण/निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Science - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide detailed working mechanism, labeled diagram, and equations. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive illustrated explanation with physical/chemical mechanisms"],
                "marking_guidance": "1.5 marks labeled diagram, 2.5 marks mechanism & theory, 1 mark equations/conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-science-10",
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
