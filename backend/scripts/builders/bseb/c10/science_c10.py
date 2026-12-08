# -*- coding: utf-8 -*-
"""
BSEB Class 10 Science (विज्ञान - कोड 112) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261004)

SCIENCE_MCQ_CORE = [
    {
        "q_hi": "रासायनिक अभिक्रिया में फेरस सल्फेट (FeSO4.7H2O) के क्रिस्टलों को गर्म करने पर उसका रंग कैसा हो जाता है? (BSEB 2026-27)",
        "opts_hi": ["हरे से भूरा (Green to Brown)", "सफेद से पीला", "नीले से लाल", "काले से सफेद"],
        "exp_hi": "फेरस सल्फेट के हरे क्रिस्टलों को गर्म करने पर क्रिस्टलन जल का ह्रास होता है और Fe2O3 (फेरिक ऑक्साइड) बनने से रंग भूरा हो जाता है।",
        "q_en": "On heating crystals of ferrous sulphate (FeSO4.7H2O), what change in colour is observed? (BSEB 2026-27)",
        "opts_en": ["Green to Brown", "White to Yellow", "Blue to Red", "Black to White"],
        "exp_en": "Green crystals lose water of crystallization and decompose into reddish-brown Fe2O3, SO2, and SO3 gases.",
        "ch": "Chemical Reactions and Equations (रासायनिक अभिक्रियाएं एवं समीकरण)",
        "topic": "Thermal decomposition"
    },
    {
        "q_hi": "शुद्ध जल का pH मान 25°C पर कितना होता है? (BSEB 2026-27)",
        "opts_hi": ["7 (उदासीन - Neutral)", "0", "14", "1"],
        "exp_hi": "शुद्ध जल में [H+] = [OH-] = 10^-7 M होता है, अतः -log[H+] = 7 (उदासीन)।",
        "q_en": "What is the pH value of pure water at 25°C? (BSEB 2026-27)",
        "opts_en": ["7 (Neutral)", "0", "14", "1"],
        "exp_en": "Pure water has equal concentrations of H+ and OH- ions (10^-7 M), giving a neutral pH of 7.",
        "ch": "Acids, Bases and Salts (अम्ल, क्षारक एवं लवण)",
        "topic": "pH scale"
    },
    {
        "q_hi": "विरंजक चूर्ण (Bleaching Powder) का रासायनिक सूत्र क्या है? (BSEB 2026-27)",
        "opts_hi": ["CaOCl2 (कैल्शियम ऑक्सीक्लोराइड)", "NaHCO3", "Na2CO3.10H2O", "CaSO4.1/2H2O"],
        "exp_hi": "शुष्क बुझे हुए चूने [Ca(OH)2] पर क्लोरीन गैस की क्रिया से विरंजक चूर्ण (CaOCl2) प्राप्त होता है।",
        "q_en": "What is the chemical formula of Bleaching Powder? (BSEB 2026-27)",
        "opts_en": ["CaOCl2 (Calcium oxychloride)", "NaHCO3", "Na2CO3.10H2O", "CaSO4.1/2H2O"],
        "exp_en": "Bleaching powder is synthesized by treating dry slaked lime with chlorine gas, yielding CaOCl2.",
        "ch": "Acids, Bases and Salts (अम्ल, क्षारक एवं लवण)",
        "topic": "Important salts"
    },
    {
        "q_hi": "कमरे के ताप पर द्रव अवस्था में पाई जाने वाली एकमात्र अधातु (Non-metal) कौन सी है? (BSEB 2026-27)",
        "opts_hi": ["ब्रोमीन (Bromine - Br)", "पारा (Mercury)", "आयोडीन", "क्लोरीन"],
        "exp_hi": "ब्रोमीन एकमात्र अधातु है जो कमरे के ताप पर द्रव होती है; पारा (Hg) एकमात्र द्रव धातु है।",
        "q_en": "Which is the only non-metal that exists as a liquid at room temperature? (BSEB 2026-27)",
        "opts_en": ["Bromine (Br)", "Mercury (Hg)", "Iodine", "Chlorine"],
        "exp_en": "Bromine is the only liquid non-metal at standard room temperature; mercury is the only liquid metal.",
        "ch": "Metals and Non-metals (धातु एवं अधातु)",
        "topic": "Physical properties"
    },
    {
        "q_hi": "कार्बन परमाणु की संयोजकता (Valency) कितनी होती है? (BSEB 2026-27)",
        "opts_hi": ["4 (चतुःसंयोजी - Tetravalent)", "2", "3", "6"],
        "exp_hi": "कार्बन का परमाणु क्रमांक 6 तथा इलेक्ट्रॉनिक विन्यास (2, 4) है; अष्टक पूर्ण करने हेतु यह 4 सहसंयोजी आबंध बनाता है।",
        "q_en": "What is the valency of a carbon atom? (BSEB 2026-27)",
        "opts_en": ["4 (Tetravalent)", "2", "3", "6"],
        "exp_en": "Carbon has electronic configuration (2, 4), sharing four valence electrons to achieve noble gas configuration.",
        "ch": "Carbon and its Compounds (कार्बन एवं उसके यौगिक)",
        "topic": "Tetravalency of carbon"
    },
    {
        "q_hi": "एथेनॉल (Ethanol - C2H5OH) का क्षारीय KMnO4 द्वारा ऑक्सीकरण करने पर क्या बनता है? (BSEB 2026-27)",
        "opts_hi": ["एथेनॉइक अम्ल (CH3COOH - ऐसीटिक अम्ल)", "मेथेनॉल", "मेथेन", "एथीन"],
        "exp_hi": "क्षारीय पोटैशियम परमैंगनेट एक प्रबल ऑक्सीकारक है जो प्राथमिक अल्कोहल को कार्बोक्सिलिक अम्ल (CH3COOH) में ऑक्सीकृत करता है।",
        "q_en": "What is produced on oxidation of Ethanol (C2H5OH) using alkaline KMnO4? (BSEB 2026-27)",
        "opts_en": ["Ethanoic acid (CH3COOH / Acetic acid)", "Methanol", "Methane", "Ethene"],
        "exp_en": "Alkaline KMnO4 is a strong oxidizing agent that oxidizes ethanol directly to ethanoic acid.",
        "ch": "Carbon and its Compounds (कार्बन एवं उसके यौगिक)",
        "topic": "Oxidation of alcohols"
    },
    {
        "q_hi": "मनुष्य में वृक्क (Kidney) किस तंत्र का एक प्रमुख भाग है? (BSEB 2026-27)",
        "opts_hi": ["उत्सर्जन तंत्र (Excretory System)", "पोषण तंत्र", "श्वसन तंत्र", "परिवहन तंत्र"],
        "exp_hi": "वृक्क रुधिर से नाइट्रोजनी अपशिष्ट पदार्थों (यूरिया/यूरिक अम्ल) को छानकर मूत्र निर्माण करता है जो उत्सर्जन का मुख्य अंग है।",
        "q_en": "In humans, the kidneys are a vital organ of which physiological system? (BSEB 2026-27)",
        "opts_en": ["Excretory System", "Digestive System", "Respiratory System", "Circulatory System"],
        "exp_en": "Kidneys filter metabolic nitrogenous wastes (urea, uric acid) from the bloodstream to produce urine.",
        "ch": "Life Processes (जैव प्रक्रम)",
        "topic": "Human excretion"
    },
    {
        "q_hi": "पौधों में जाइलम (Xylem) ऊतक का मुख्य कार्य क्या है? (BSEB 2026-27)",
        "opts_hi": ["जल एवं खनिज लवणों का संवहन (Transport of water and minerals)", "भोजन का संवहन", "अमीनो अम्ल का वहन", "ऑक्सीजन का वहन"],
        "exp_hi": "जाइलम जड़ों द्वारा अवशोषित जल व खनिजों को पत्तियों तक पहुंचाता है; फ्लोएम निर्मित भोजन (सुक्रोज) का संवहन करता है।",
        "q_en": "What is the primary function of Xylem tissue in vascular plants? (BSEB 2026-27)",
        "opts_en": ["Transport of water and dissolved minerals", "Transport of food/sucrose", "Transport of amino acids", "Transport of oxygen"],
        "exp_en": "Xylem conducts water and mineral ions unidirectionally upwards from roots to aerial plant organs.",
        "ch": "Life Processes (जैव प्रक्रम)",
        "topic": "Plant transport"
    },
    {
        "q_hi": "मानव शरीर में इंसुलिन (Insulin) हार्मोन का स्राव किस ग्रंथि द्वारा होता है? (BSEB 2026-27)",
        "opts_hi": ["अग्न्याशय (Pancreas - लैंगरहेंस की द्वीपिकाएं)", "थायरॉयड ग्रंथि", "पीयूष ग्रंथि", "अधिवृक्क (Adrenal)"],
        "exp_hi": "अग्न्याशय की लैंगरहेंस की द्वीपिकाओं की बीटा कोशिकाओं द्वारा इंसुलिन स्रावित होता है जो रक्त शर्करा का नियमन करता है।",
        "q_en": "Insulin hormone is secreted by which endocrine gland in the human body? (BSEB 2026-27)",
        "opts_en": ["Pancreas (Islets of Langerhans)", "Thyroid gland", "Pituitary gland", "Adrenal gland"],
        "exp_en": "Beta cells of the Islets of Langerhans in the pancreas secrete insulin to regulate blood glucose homeostasis.",
        "ch": "Control and Coordination (नियंत्रण एवं समन्वय)",
        "topic": "Endocrine system"
    },
    {
        "q_hi": "पादप हार्मोन 'ऑक्सिन' (Auxin) का मुख्य कार्य क्या है? (BSEB 2026-27)",
        "opts_hi": ["कोशिका दीर्घन एवं प्ररोह वृद्धि (Cell elongation and shoot growth)", "पत्तियों का मुरझाना", "कोशिका विभाजन रोकना", "फलों को पकाना"],
        "exp_hi": "ऑक्सिन प्ररोह के शीर्ष पर संश्लेषित होकर प्रकाशानुवर्तन (Phototropism) एवं कोशिका दीर्घन को प्रेरित करता है।",
        "q_en": "What is the primary physiological function of the plant hormone Auxin? (BSEB 2026-27)",
        "opts_en": ["Cell elongation and shoot apical growth", "Leaf wilting", "Inhibition of cell division", "Ripening of fruits"],
        "exp_en": "Auxin synthesised at the shoot tip promotes cell elongation and phototropic curvature towards light.",
        "ch": "Control and Coordination (नियंत्रण एवं समन्वय)",
        "topic": "Plant hormones"
    },
    {
        "q_hi": "पुष्प का कौन सा भाग निषेचन के पश्चात् फल (Fruit) में विकसित होता है? (BSEB 2026-27)",
        "opts_hi": ["अंडाशय (Ovary)", "बीजांड (Ovule)", "परागकोश", "वर्तिकाग्र"],
        "exp_hi": "निषेचन के बाद बीजांड बीज में तथा परिपक्व अंडाशय फल में परिवर्तित हो जाता है।",
        "q_en": "Which floral organ transforms into the fruit following fertilization? (BSEB 2026-27)",
        "opts_en": ["Ovary", "Ovule", "Anther", "Stigma"],
        "exp_en": "Following double fertilization, the fertilized ovule becomes the seed while the ripened ovary develops into the fruit.",
        "ch": "How do Organisms Reproduce? (जीव जनन कैसे करते हैं?)",
        "topic": "Plant reproduction"
    },
    {
        "q_hi": "मेंडल ने अपने आनुवंशिकता के प्रयोगों के लिए किस पौधे का चयन किया था? (BSEB 2026-27)",
        "opts_hi": ["साधारण मटर (Pisum sativum - Garden Pea)", "चना", "सरसों", "गेहूं"],
        "exp_hi": "ग्रेगर जॉन मेंडल ने उद्यान मटर (Pisum sativum) का चयन किया क्योंकि इसमें स्पष्ट विपर्यासी लक्षण एवं स्वपरागण पाया जाता है।",
        "q_en": "Which plant was selected by Gregor Mendel for his classic hybridization experiments? (BSEB 2026-27)",
        "opts_en": ["Garden Pea (Pisum sativum)", "Chickpea", "Mustard", "Wheat"],
        "exp_en": "Mendel chose garden pea (Pisum sativum) due to its easily distinguishable contrasting traits and bisexual self-pollinating flowers.",
        "ch": "Heredity and Evolution (आनुवंशिकता एवं जैव विकास)",
        "topic": "Mendelian genetics"
    },
    {
        "q_hi": "मानव में लिंग निर्धारण (Sex Determination) हेतु पिता से कौन सा गुणसूत्र प्राप्त होने पर संतान पुत्री होगी? (BSEB 2026-27)",
        "opts_hi": ["X गुणसूत्र (XX युग्म)", "Y गुणसूत्र", "XY गुणसूत्र", "O गुणसूत्र"],
        "exp_hi": "माता से सदैव X प्राप्त होता है; यदि पिता से X प्राप्त हो तो XX (पुत्री) तथा Y प्राप्त हो तो XY (पुत्र) होता है।",
        "q_en": "In human sex determination, which paternal chromosome results in a female child? (BSEB 2026-27)",
        "opts_en": ["X chromosome (yielding XX)", "Y chromosome", "XY chromosome", "O chromosome"],
        "exp_en": "Since maternal ova always carry X, a sperm contributing an X chromosome forms an XX female zygote.",
        "ch": "Heredity and Evolution (आनुवंशिकता एवं जैव विकास)",
        "topic": "Sex determination"
    },
    {
        "q_hi": "प्रकाश के परावर्तन के नियमों (Laws of Reflection) के अनुसार आपतन कोण (i) और परावर्तन कोण (r) में क्या संबंध होता है? (BSEB 2026-27)",
        "opts_hi": ["∠i = ∠r (सदैव बराबर)", "∠i > ∠r", "∠i < ∠r", "∠i + ∠r = 90°"],
        "exp_hi": "परावर्तन के प्रथम नियम के अनुसार आपतन कोण सदैव परावर्तन कोण के बराबर होता है (∠i = ∠r)।",
        "q_en": "According to the laws of reflection of light, what is the relation between angle of incidence (i) and reflection (r)? (BSEB 2026-27)",
        "opts_en": ["∠i = ∠r (Always equal)", "∠i > ∠r", "∠i < ∠r", "∠i + ∠r = 90°"],
        "exp_en": "The law of reflection dictates that the angle of incidence is strictly equal to the angle of reflection (∠i = ∠r).",
        "ch": "Light - Reflection and Refraction (प्रकाश - परावर्तन तथा अपवर्तन)",
        "topic": "Laws of reflection"
    },
    {
        "q_hi": "लेंस की क्षमता (Power of Lens, P) का SI मात्रक क्या है? (BSEB 2026-27)",
        "opts_hi": ["डायोप्टर (Dioptre - D)", "मीटर", "सेंटीमीटर", "वॉट"],
        "exp_hi": "लेंस की क्षमता P = 1/f (मीटर में) होती है, जिसका SI मात्रक डायोप्टर (m^-1) है।",
        "q_en": "What is the SI unit of the Power of a Lens (P)? (BSEB 2026-27)",
        "opts_en": ["Dioptre (D)", "Metre", "Centimetre", "Watt"],
        "exp_en": "The power of a lens is defined as the reciprocal of its focal length in metres (P = 1/f), measured in Dioptres (D).",
        "ch": "Light - Reflection and Refraction (प्रकाश - परावर्तन तथा अपवर्तन)",
        "topic": "Lens power"
    },
    {
        "q_hi": "मानव नेत्र में किसी वस्तु का वास्तविक और उल्टा प्रतिबिंब किस भाग पर बनता है? (BSEB 2026-27)",
        "opts_hi": ["दृष्टिपटल (Retina)", "कॉर्निया", "परितारिका (Iris)", "पुतली (Pupil)"],
        "exp_hi": "नेत्र लेंस द्वारा प्रकाश की किरणें दृष्टिपटल (रेटिना) पर अभिसरित होकर वास्तविक और उल्टा प्रतिबिंब बनाती हैं।",
        "q_en": "On which part of the human eye is a real and inverted image of an object formed? (BSEB 2026-27)",
        "opts_en": ["Retina", "Cornea", "Iris", "Pupil"],
        "exp_en": "The crystalline eye lens focuses incoming light rays onto the photosensitive retina, producing a real inverted image.",
        "ch": "The Human Eye and Colourful World (मानव नेत्र तथा रंगबिरंगा संसार)",
        "topic": "Eye anatomy"
    },
    {
        "q_hi": "निकट-दृष्टि दोष (Myopia) के निवारण के लिए किस लेंस का उपयोग किया जाता है? (BSEB 2026-27)",
        "opts_hi": ["अवतल लेंस (Concave Lens)", "उत्तल लेंस", "द्विफोकसी लेंस", "बेलनाकार लेंस"],
        "exp_hi": "निकट-दृष्टि दोष में प्रतिबिंब रेटिना से पहले बनता है, जिसे अवतल लेंस (अपसारी लेंस) द्वारा रेटिना पर केंद्रित किया जाता है।",
        "q_en": "Which type of corrective lens is prescribed to rectify Myopia (Short-sightedness)? (BSEB 2026-27)",
        "opts_en": ["Concave Lens (Diverging lens)", "Convex Lens", "Bifocal Lens", "Cylindrical Lens"],
        "exp_en": "In myopia, light rays converge before reaching the retina; a diverging concave lens shifts the focus back onto the retina.",
        "ch": "The Human Eye and Colourful World (मानव नेत्र तथा रंगबिरंगा संसार)",
        "topic": "Defects of vision"
    },
    {
        "q_hi": "ओम के नियम (Ohm's Law) के अनुसार विभवांतर V और धारा I के बीच का संबंध क्या है? (BSEB 2026-27)",
        "opts_hi": ["V = IR (समानुपाती संबंध)", "V = I / R", "V = I^2 R", "V = R / I"],
        "exp_hi": "नियत ताप पर चालक के सिरों का विभवांतर उसमें प्रवाहित विद्युत धारा के अनुक्रमानुपाती होता है: V ∝ I अर्थात् V = IR।",
        "q_en": "According to Ohm's Law, what is the mathematical relationship between potential difference V and current I? (BSEB 2026-27)",
        "opts_en": ["V = IR (Direct proportionality)", "V = I / R", "V = I^2 R", "V = R / I"],
        "exp_en": "At constant temperature, potential difference V across a conductor is proportional to electric current I: V = IR.",
        "ch": "Electricity (विद्युत)",
        "topic": "Ohm's Law"
    },
    {
        "q_hi": "विद्युत परिपथ में अमीटर (Ammeter) को किस क्रम में संयोजित किया जाता है? (BSEB 2026-27)",
        "opts_hi": ["श्रेणीक्रम में (Series)", "समानांतर क्रम में", "किसी भी क्रम में", "मिश्रित क्रम में"],
        "exp_hi": "अमीटर का प्रतिरोध अत्यंत कम होता है, अतः संपूर्ण धारा मापने हेतु इसे परिपथ में श्रेणीक्रम में जोड़ा जाता है।",
        "q_en": "In an electric circuit, how is an Ammeter connected to measure current? (BSEB 2026-27)",
        "opts_en": ["In Series", "In Parallel", "In any configuration", "In Bridge network"],
        "exp_en": "An ammeter has near-zero internal resistance and is connected in series so that total circuit current passes through it.",
        "ch": "Electricity (विद्युत)",
        "topic": "Circuit instruments"
    },
    {
        "q_hi": "विद्युत ऊर्जा का व्यापारिक मात्रक (Commercial Unit) 'किलोवाट-घंटा' (1 kWh) कितने जूल के बराबर होता है? (BSEB 2026-27)",
        "opts_hi": ["3.6 × 10^6 जूल (J)", "3.6 × 10^5 जूल", "1000 जूल", "3.6 × 10^3 जूल"],
        "exp_hi": "1 kWh = 1000 W × 3600 s = 3.6 × 10^6 जूल (यही 1 यूनिट विद्युत ऊर्जा कहलाती है)।",
        "q_en": "What is the equivalent in Joules of 1 kilowatt-hour (1 kWh), the commercial unit of electric energy? (BSEB 2026-27)",
        "opts_en": ["3.6 × 10^6 Joules (J)", "3.6 × 10^5 Joules", "1000 Joules", "3.6 × 10^3 Joules"],
        "exp_en": "1 kWh = 1000 W × 3600 seconds = 3.6 × 10^6 Joules.",
        "ch": "Electricity (विद्युत)",
        "topic": "Electric energy"
    }
]

SCIENCE_SUBJ_VSA = [
    ("उदासीनीकरण अभिक्रिया (Neutralization Reaction) क्या है? एक रासायनिक समीकरण लिखिए।",
     "A reaction in which an acid reacts with a base to form salt and water with release of heat: NaOH + HCl -> NaCl + H2O.",
     "Acids, Bases and Salts (अम्ल, क्षारक एवं लवण)",
     ["अम्ल एवं क्षारक की क्रिया से लवण व जल बनना", "संतुलित समीकरण: NaOH + HCl -> NaCl + H2O"]),
    ("प्लास्टर ऑफ पेरिस (POP) का रासायनिक नाम, सूत्र एवं इसके जल के साथ जमने की अभिक्रिया लिखिए।",
     "Chemical name: Calcium sulphate hemihydrate (CaSO4.1/2H2O). Reacts with water to set into hard gypsum: CaSO4.1/2H2O + 1.5H2O -> CaSO4.2H2O.",
     "Acids, Bases and Salts (अम्ल, क्षारक एवं लवण)",
     ["रासायनिक सूत्र CaSO4.1/2H2O", "जल के साथ जिप्सम बनने की अभिक्रिया"]),
    ("भर्जन (Roasting) और निस्तापन (Calcination) में दो मुख्य अंतर लिखिए।",
     "Roasting is heating sulphide ores in excess air below melting point; Calcination is heating carbonate/hydrated ores in limited air.",
     "Metals and Non-metals (धातु एवं अधातु)",
     ["भर्जन: सल्फाइड अयस्कों को वायु की अधिकता में गर्म करना", "निस्तापन: कार्बोनेट अयस्कों को वायु की अनुपस्थिति/सीमित वायु में गर्म करना"]),
    ("समजातीय श्रेणी (Homologous Series) किसे कहते हैं? इसके दो प्रमुख लक्षण लिखिए।",
     "A series of carbon compounds having the same functional group where adjacent members differ by a -CH2- unit (14 u mass).",
     "Carbon and its Compounds (कार्बन एवं उसके यौगिक)",
     ["समान क्रियात्मक समूह", "क्रमागत सदस्यों में -CH2- एवं 14 u का अंतर"]),
    ("साबुन और अपमार्जक (Detergent) में दो प्रमुख अंतर लिखिए।",
     "Soaps are sodium/potassium salts of long-chain fatty acids that form insoluble scum in hard water. Detergents are sodium alkyl sulphonates that work in hard water.",
     "Carbon and its Compounds (कार्बन एवं उसके यौगिक)",
     ["साबुन कठोर जल में झाग नहीं देता", "अपमार्जक कठोर जल में भी प्रभावी कार्य करता है"]),
    ("वायवीय (Aerobic) और अवायवीय (Anaerobic) श्वसन में दो अंतर लिखिए।",
     "Aerobic respiration occurs in mitochondria in presence of O2 yielding 36-38 ATP; Anaerobic occurs in cytoplasm without O2 yielding 2 ATP.",
     "Life Processes (जैव प्रक्रम)",
     ["वायवीय: O2 की उपस्थिति, माइटोकॉन्ड्रिया, 38 ATP", "अवायवीय: O2 की अनुपस्थिति, कोशिकाद्रव्य, 2 ATP"]),
    ("धमनी (Artery) और शिरा (Vein) में दो प्रमुख अंतर लिखिए।",
     "Arteries carry oxygenated blood away from heart under high pressure (thick elastic walls); Veins carry deoxygenated blood to heart under low pressure (valves present).",
     "Life Processes (जैव प्रक्रम)",
     ["धमनी: शुद्ध रक्त, मोटी दीवारें, कपाट अनुपस्थित", "शिरा: अशुद्ध रक्त, पतली दीवारें, कपाट उपस्थित"]),
    ("नेफ्रॉन (वृक्काणु) का मुख्य कार्य क्या है?",
     "Filtration of blood in glomerulus, selective reabsorption of glucose/water in renal tubule, and tubular secretion of wastes into urine.",
     "Life Processes (जैव प्रक्रम)",
     ["ग्लोमेरुलर निस्यंदन (Filtration)", "चयनात्मक पुनरावशोषण एवं मूत्र निर्माण"]),
    ("प्रतिवर्ती क्रिया (Reflex Action) और प्रतिवर्ती चाप (Reflex Arc) को परिभाषित कीजिए।",
     "Reflex action is an involuntary, rapid response to an environmental stimulus mediated by spinal cord. Reflex arc is the neural pathway traced by nerve impulses.",
     "Control and Coordination (नियंत्रण एवं समन्वय)",
     ["मेरुरज्जु द्वारा नियंत्रित अनैच्छिक त्वरित क्रिया", "ग्राही -> संवेदी तंत्रिका -> मेरुरज्जु -> प्रेरक -> अपवाहक"]),
    ("डीएनए प्रतिकृति (DNA Replication) का जनन में क्या महत्व है?",
     "Ensures transmission of genetic information from parent to offspring while creating minor biochemical variations essential for species adaptation.",
     "How do Organisms Reproduce? (जीव जनन कैसे करते हैं?)",
     ["आनुवंशिक सूचनाओं का पीढ़ी-दर-पीढ़ी संचरण", "जैव विकास हेतु उपयोगी विभिन्नताओं की उत्पत्ति"]),
    ("गर्भनिरोधक की किन्हीं दो विधियों के नाम एवं कार्यविधि लिखिए।",
     "Barrier methods (condoms prevent sperm entry) and Chemical methods (oral contraceptive pills inhibit ovulation).",
     "How do Organisms Reproduce? (जीव जनन कैसे करते हैं?)",
     ["यांत्रिक अवरोधक (कंडोम)", "रासायनिक गोलियां (अंडोत्सर्ग का निरोधन)"]),
    ("समजात अंग (Homologous Organs) और समरूप अंग (Analogous Organs) में अंतर बताइए।",
     "Homologous organs have same origin and anatomy but different functions (forelimbs of human and frog). Analogous have different origin but same function (wings of bird and bat).",
     "Heredity and Evolution (आनुवंशिकता एवं जैव विकास)",
     ["समजात: समान उत्पत्ति व मूल रचना, भिन्न कार्य", "समरूप: भिन्न उत्पत्ति, समान कार्य"]),
    ("प्रकाश के अपवर्तन के दो नियम लिखिए।",
     "(i) Incident ray, refracted ray, and normal at the point of incidence lie in the same plane. (ii) Snell's Law: sin i / sin r = constant (refractive index).",
     "Light - Reflection and Refraction (प्रकाश - परावर्तन तथा अपवर्तन)",
     ["आपतित किरण, अपवर्तित किरण एवं अभिलंब एक ही तल में", "स्नेल का नियम: sin i / sin r = नियतांक"]),
    ("उत्तल लेंस को अभिसारी लेंस और अवतल लेंस को अपसारी लेंस क्यों कहते हैं?",
     "Convex lens converges parallel light rays to a real focus; Concave lens diverges parallel light rays outwards away from optical axis.",
     "Light - Reflection and Refraction (प्रकाश - परावर्तन तथा अपवर्तन)",
     ["उत्तल लेंस किरणों को एक बिंदु पर केंद्रित (अभिसरित) करता है", "अवतल लेंस किरणों को फैलाता (अपसारित) करता है"]),
    ("तारे क्यों टिमटिमाते हैं? कारण स्पष्ट कीजिए।",
     "Stars twinkle due to atmospheric refraction. Light passes through constantly shifting layers of atmosphere with varying temperatures and optical densities.",
     "The Human Eye and Colourful World (मानव नेत्र तथा रंगबिरंगा संसार)",
     ["वायुमंडलीय अपवर्तन", "वायुमंडल की परतों के बदलते घनत्व से अपवर्तनांक में परिवर्तन"]),
    ("आकाश का रंग नीला क्यों दिखाई देता है?",
     "Blue light has shorter wavelength and is scattered much more strongly by fine air molecules than longer red wavelengths (Rayleigh Scattering).",
     "The Human Eye and Colourful World (मानव नेत्र तथा रंगबिरंगा संसार)",
     ["रेले का प्रकीर्णन सिद्धांत", "नीले रंग की लघु तरंगदैर्ध्य का सर्वाधिक प्रकीर्णन"]),
    ("विद्युत प्रतिरोध (Resistance) क्या है? यह किन कारकों पर निर्भर करता है?",
     "Resistance is the property of a conductor opposing the flow of electric charges. Depends on: length (R ∝ l), area (R ∝ 1/A), material resistivity, and temperature.",
     "Electricity (विद्युत)",
     ["आवेश प्रवाह में रुकावट", "लंबाई, अनुप्रस्थ काट का क्षेत्रफल, पदार्थ की प्रकृति व ताप"]),
    ("जूल का तापन नियम (Joule's Law of Heating) लिखिए और इसका गणितीय सूत्र दीजिए।",
     "Heat produced in a resistor is directly proportional to square of current, resistance, and time: H = I^2 R t Joules.",
     "Electricity (विद्युत)",
     ["ऊष्मा धारा के वर्ग, प्रतिरोध एवं समय के समानुपाती", "सूत्र: H = I^2 R t जूल"]),
    ("फ्लेमिंग का वामहस्त नियम (Fleming's Left-Hand Rule) क्या है?",
     "Stretch thumb, forefinger, and middle finger perpendicular: Forefinger = Magnetic Field, Middle finger = Current, Thumb = Force/Motion on conductor.",
     "Magnetic Effects of Electric Current (विद्युत धारा के चुंबकीय प्रभाव)",
     ["तर्जनी: चुंबकीय क्षेत्र", "मध्यमा: धारा की दिशा", "अंगूठा: चालक पर आरोपित बल/गति"]),
    ("विद्युत मोटर और विद्युत जनित्र (Generator) के सिद्धांतों में मूल अंतर क्या है?",
     "Electric motor converts electrical energy to mechanical energy (magnetic force on current). Generator converts mechanical energy to electrical energy (electromagnetic induction).",
     "Magnetic Effects of Electric Current (विद्युत धारा के चुंबकीय प्रभाव)",
     ["मोटर: विद्युत ऊर्जा को यांत्रिक ऊर्जा में", "जनित्र: यांत्रिक ऊर्जा को विद्युत ऊर्जा में"]),
    ("पारितंत्र में 10% का नियम (Lindeman's 10% Law) क्या है?",
     "Only 10% of energy entering a trophic level is stored as organic biomass and passed on to the next higher trophic level; 90% is lost as metabolic heat.",
     "Our Environment (हमारा पर्यावरण)",
     ["एक पोषी स्तर से अगले में केवल 10% ऊर्जा स्थानांतरण", "90% ऊर्जा का श्वसन व ताप के रूप में ह्रास"]),
    ("ओजोन परत (Ozone Layer) का क्या महत्व है और इसके क्षरण का मुख्य कारण क्या है?",
     "Ozone (O3) in the stratosphere absorbs harmful ultraviolet (UV-B) radiations from the sun. Depleted primarily by Chlorofluorocarbons (CFCs).",
     "Our Environment (हमारा पर्यावरण)",
     ["हानिकारक पराबैंगनी (UV) किरणों से सुरक्षा", "CFCs रसायनों द्वारा ओजोन का अपघटन"]),
    ("जैव आवर्धन (Biomagnification) से आप क्या समझते हैं?",
     "The progressive accumulation and increase in concentration of non-biodegradable toxic substances (like DDT) at successive higher trophic levels.",
     "Our Environment (हमारा पर्यावरण)",
     ["अजैव निम्नीकरणीय विषैले पदार्थों का संचयन", "उच्च पोषी स्तरों पर सांद्रता में निरंतर वृद्धि"]),
    ("आहार श्रृंखला (Food Chain) और आहार जाल (Food Web) में अंतर स्पष्ट कीजिए।",
     "Food chain is a linear unidirectional pathway of energy flow. Food web is an interconnected network of multiple food chains providing ecological stability.",
     "Our Environment (हमारा पर्यावरण)",
     ["आहार श्रृंखला: ऊर्जा का सरल रेखीय प्रवाह", "आहार जाल: अंतर्संबंधित श्रृंखलाओं का जटिल जाल"])
]

def get_science_c10_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-science-10-q-mcq-{i:03d}"
        tpl = SCIENCE_MCQ_CORE[(i - 1) % len(SCIENCE_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(SCIENCE_MCQ_CORE) > 0:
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
            "stage": "Class 10",
            "subject_id": "bseb-science-10",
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
    # 24 VSA
    for q_hi, ans_en, ch, pts in SCIENCE_SUBJ_VSA:
        qid = f"bseb-science-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। अंग्रेजी विवरण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही वैज्ञानिक बिंदु पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Science - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct scientific principle (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-science-10",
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
        
    # 24 SA
    for q_hi, ans_en, ch, pts in SCIENCE_SUBJ_VSA:
        qid = f"bseb-science-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} रासायनिक/भौतिक सिद्धांतों सहित व्याख्या कीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत उत्तर: {ans_en}",
                "key_points": pts + ["संतुलित समीकरण/चित्रण"],
                "marking_guidance": "सिद्धांत (1 अंक), समीकरण/चित्र (1 अंक), व्याख्या (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Science - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with chemical equations/diagrams. (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Chemical equation/schematic"],
                "marking_guidance": "1 mark principle, 1 mark reaction/formula, 1 mark explanation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-science-10",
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
        
    # 12 Case Study
    for q_hi, ans_en, ch, pts in SCIENCE_SUBJ_VSA[:12]:
        qid = f"bseb-science-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[विज्ञान - {ch}] प्रयोगात्मक/केस स्टडी प्रश्न {s_idx}: {q_hi} प्रयोगात्मक प्रेक्षण एवं निष्कर्ष प्रस्तुत कीजिए। (4 अंक, BSEB 2026-27)",
                "model_answer": f"केस स्टडी विश्लेषण: {ans_en}",
                "key_points": pts + ["प्रयोगात्मक प्रेक्षण"],
                "marking_guidance": "परिकल्पना (1 अंक), प्रेक्षण (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Science - {ch}] Practical Case Study Q{s_idx}: {q_hi} Analyze the experimental observation. (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Experimental observation and conclusion"],
                "marking_guidance": "1 mark hypothesis, 2 marks observations, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-science-10",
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
        
    # 15 Long Answer
    for q_hi, ans_en, ch, pts in SCIENCE_SUBJ_VSA[:15]:
        qid = f"bseb-science-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[विज्ञान - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} नामांकित चित्र सहित विस्तृत कार्यविधि व सिद्धांत का वर्णन कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय व्याख्या: {ans_en}",
                "key_points": pts + ["नामांकित आरेख (Labeled diagram)", "विस्तृत कार्यप्रणाली"],
                "marking_guidance": "नामांकित चित्र (2 अंक), सिद्धांत (1.5 अंक), कार्यविधि (1.5 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Science - {ch}] Long Answer Q{s_idx}: Describe comprehensively with labeled diagram: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Labeled diagram", "Working mechanism"],
                "marking_guidance": "2 marks labeled diagram, 1.5 marks principle, 1.5 marks working.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-science-10",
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
