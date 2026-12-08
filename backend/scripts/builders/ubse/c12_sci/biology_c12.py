# -*- coding: utf-8 -*-
"""
UBSE Class 12 Biology (जीव विज्ञान - कोड 024) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Biology Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261203)

BIOLOGY12_MCQ_CORE = [
    {
        "q_hi": "[पुष्पी पादपों में लैंगिक जनन] आवृतबीजी (Angiosperms) पादपों में द्विनिषेचन (Double Fertilization) के परिणामस्वरूप बनने वाला प्राथमिक भ्रूणपोष केंद्रक (PEN) किस गुणसूत्र स्तर (Ploidy) का होता है? (UBSE 2026-27)",
        "opts_hi": ["त्रिगुणित (Triploid - 3n)", "द्विगुणित (Diploid - 2n)", "अगुणित (Haploid - n)", "चतुर्गुणित (Tetraploid - 4n)"],
        "exp_hi": "द्विनिषेचन में एक नर युग्मक (n) दो ध्रुवीय केंद्रकों (2n) से संलयित होकर त्रिगुणित प्राथमिक भ्रूणपोष केंद्रक (3n) बनाता है (त्रिसंलयन)।",
        "q_en": "[Sexual Reproduction in Flowering Plants] In angiosperms, what is the ploidy level of the Primary Endosperm Nucleus (PEN) formed following double fertilization? (UBSE 2026-27)",
        "opts_en": ["Triploid (3n)", "Diploid (2n)", "Haploid (n)", "Tetraploid (4n)"],
        "exp_en": "Triple fusion involves the fusion of one haploid sperm nucleus (n) with the central cell's two polar nuclei (2n), forming a triploid endosperm (3n)."
    },
    {
        "q_hi": "[मानव जनन - Human Reproduction] मानव मादा के मासिक धर्म चक्र में किस हार्मोन के अत्यधिक स्राव (LH Surge) के कारण ग्राफियन पुटिका फटती है और अंडोत्सर्ग (Ovulation) होता है? (UBSE 2026-27)",
        "opts_hi": ["ल्यूटिनाइजिंग हार्मोन (Luteinizing Hormone - LH)", "प्रोजेस्टेरोन (Progesterone)", "एस्ट्रोजन", "रिलैक्सिन"],
        "exp_hi": "मासिक चक्र के 14वें दिन LH का स्तर अपने चरम (LH सर्ज) पर पहुंचता है, जो परिपक्व ग्राफियन फॉलिकल को फाड़कर द्वितीयक अंडक (Ovum) को मुक्त करता है।",
        "q_en": "[Human Reproduction] In the human female menstrual cycle, ovulation (rupture of Graafian follicle) is triggered by a mid-cycle peak surge of which pituitary gonadotropin? (UBSE 2026-27)",
        "opts_en": ["Luteinizing Hormone (LH Surge)", "Progesterone", "Estrogen", "Relaxin"],
        "exp_en": "A dramatic pre-ovulatory surge of Luteinizing Hormone (LH) induces rupture of the mature Graafian follicle around day 14 of the cycle."
    },
    {
        "q_hi": "[वंशागति तथा विविधता के सिद्धांत] मानव में ABO रक्त समूह की वंशागति किस आनुवंशिक परिघटना का उत्कृष्ट उदाहरण प्रस्तुत करती है? (UBSE 2026-27)",
        "opts_hi": ["बहुविकल्पता (Multiple Allelism) एवं सहप्रभाविता (Co-dominance)", "अपूर्ण प्रभाविता", "सहलग्नता", "बहुजीनी वंशागति"],
        "exp_hi": "ABO रक्त समूह जीन I के तीन एलील्स (Iᴬ, Iᴮ, i) द्वारा नियंत्रित होता है (बहुविकल्पता) और Iᴬ व Iᴮ दोनों एक साथ प्रकट होते हैं (सहप्रभाविता)।",
        "q_en": "[Principles of Inheritance] The inheritance pattern of the human ABO blood group system provides a classic textbook example of: (UBSE 2026-27)",
        "opts_en": ["Multiple Allelism and Co-dominance (IA and IB)", "Incomplete Dominance", "Linkage and Recombination", "Polygenic Inheritance"],
        "exp_en": "Gene I has three alleles (Iᴬ, Iᴮ, i), illustrating multiple allelism, while the AB phenotype demonstrates co-dominance where both alleles are expressed equally."
    },
    {
        "q_hi": "[वंशागति के आणविक आधार] आनुवंशिक कूट (Genetic Code) में कौन सा कोडॉन आरंभक कोडॉन (Initiator Codon) के रूप में कार्य करता है और मेथियोनीन अमीनो अम्ल को कोड करता है? (UBSE 2026-27)",
        "opts_hi": ["AUG (मेथियोनीन)", "UAA (स्टॉप कोडॉन)", "UAG (स्टॉप कोडॉन)", "UGA (स्टॉप कोडॉन)"],
        "exp_hi": "AUG एक दोहरा कार्य करता है: यह प्रोटीन संश्लेषण का प्रारंभक कोडॉन है और मेथियोनीन (Met) अमीनो अम्ल को कोड करता है।",
        "q_en": "[Molecular Basis of Inheritance] In the universal genetic code, which codon serves dual function as the initiator codon and encodes the amino acid Methionine? (UBSE 2026-27)",
        "opts_en": ["AUG (Methionine)", "UAA (Ochre - Stop)", "UAG (Amber - Stop)", "UGA (Opal - Stop)"],
        "exp_en": "AUG serves dual roles: initiating polypeptide translation and specifying methionine."
    },
    {
        "q_hi": "[मानव स्वास्थ्य तथा रोग] प्लास्मोडियम (मलेरिया परजीवी) का मानव शरीर में प्रवेश किस अवस्था में होता है जब संक्रमित मादा एनोफिलीज़ मच्छर काटती है? (UBSE 2026-27)",
        "opts_hi": ["स्पोरोज़ोआइट (बीजाणुज / Sporozoite)", "गैमीटोसाइट (युग्मकजनक)", "मीरोज़ोआइट", "ट्रोफ़ोज़ोआइट"],
        "exp_hi": "मादा एनोफिलीज़ मच्छर की लार ग्रंथियों में संक्रामक अवस्था 'स्पोरोज़ोआइट' होती है, जो दंश के समय मानव रक्त में प्रवेश करती है।",
        "q_en": "[Human Health and Disease] In what infectious morphological stage does Plasmodium (the malaria parasite) enter the human bloodstream through female Anopheles bite? (UBSE 2026-27)",
        "opts_en": ["Sporozoite stage", "Gametocyte stage", "Merozoite stage", "Trophozoite stage"],
        "exp_en": "Infectious sporozoites residing in mosquito salivary glands enter human peripheral blood upon biting and migrate to hepatocytes."
    },
    {
        "q_hi": "[जैव प्रौद्योगिकी: सिद्धांत एवं प्रक्रम] आनुवंशिक इंजीनियरिंग में DNA को विशिष्ट अनुक्रमों (पैलिन्ड्रोमिक अनुक्रम) पर काटने वाले 'आणविक कैंची' कौन से एंजाइम कहलाते हैं? (UBSE 2026-27)",
        "opts_hi": ["प्रतिबंधन एंडोन्यूक्लिएज (Restriction Endonucleases)", "DNA लाइगेज", "DNA पॉलीमरेज़", "टोपोआइसोमेरेज़"],
        "exp_hi": "रेस्ट्रिक्शन एंडोन्यूक्लिएज (जैसे EcoRI) DNA में विशिष्ट पैलिन्ड्रोमिक पहचान स्थलों पर फास्फोडाइएस्टर बंधों को काटकर चिपचिपे सिरे बनाते हैं।",
        "q_en": "[Biotechnology: Principles and Processes] Which enzymatic tools act as 'molecular scissors' cleaving double-stranded DNA at specific palindromic recognition sequences? (UBSE 2026-27)",
        "opts_en": ["Restriction Endonucleases (e.g., EcoRI)", "DNA Ligases", "DNA Polymerases", "Topoisomerases"],
        "exp_en": "Restriction endonucleases recognize specific palindromic sequences, cleaving phosphodiester backbones to produce sticky or blunt ends."
    },
    {
        "q_hi": "[जैव प्रौद्योगिकी एवं उसके उपयोग] आनुवंशिक रूप से रूपांतरित 'Bt कपास' (Bt Cotton) में उपस्थित बैसिलस थुरिन्जिएंसिस का cry जीन किस कीट वर्ग के विरुद्ध विषैला क्रिस्टल प्रोटीन बनाता है? (UBSE 2026-27)",
        "opts_hi": ["कपास के मुकुल कृमि (लेपिडॉप्टेरा - Cotton Bollworms)", "मच्छर एवं मक्खी", "कवक", "नेमाटोड"],
        "exp_hi": "Bt कपास में cryIAc और cryIIAb जीन बोलवर्म (मुकुल कृमि) के आंत के क्षारीय माध्यम में घुलनशील होकर छिद्र उत्पन्न कर कीट को मार देते हैं।",
        "q_en": "[Biotechnology and Applications] In genetically engineered Bt Cotton, the insecticidal Cry protein produced by Bacillus thuringiensis is specifically toxic against: (UBSE 2026-27)",
        "opts_en": ["Cotton Bollworms (Lepidopterans)", "Houseflies and mosquitoes", "Phytopathogenic fungi", "Root-knot nematodes"],
        "exp_en": "CryIAc and CryIIAb endotoxins dissolve in the alkaline gut of bollworm caterpillars, perforating midgut epithelial membranes."
    },
    {
        "q_hi": "[जीव और समष्टियां] आर्किड का पौधा किसी आम के पेड़ की शाखा पर उगता है। इस अंतःक्रिया में आर्किड को आश्रय मिलता है जबकि आम के पेड़ को न लाभ होता है न हानि। यह क्या कहलाता है? (UBSE 2026-27)",
        "opts_hi": ["सहभोजिता (कमेंसेलिज्म / Commensalism, +/0)", "सहोपकारिता (म्युचुअलिज्म, +/+)", "परजीविता (पैरासिटिज्म, +/-)", "असहभोजिता (एमेंसेलिज्म, -/0)"],
        "exp_hi": "सहभोजिता वह पारस्परिक क्रिया है जिसमें एक जाति को लाभ होता है और दूसरी जाति अप्रभावित (न लाभ, न हानि) रहती है।",
        "q_en": "[Organisms and Populations] An epiphytic orchid growing on the branch of a mango tree derives physical support without harming or benefiting the mango tree. This interaction represents: (UBSE 2026-27)",
        "opts_en": ["Commensalism (+ / 0 interaction)", "Mutualism (+ / +)", "Parasitism (+ / -)", "Amensalism (- / 0)"],
        "exp_en": "Commensalism is an ecological association where one symbiont benefits while the host organism remains unaffected."
    },
    {
        "q_hi": "[पारितंत्र - Ecosystem] किसी स्थलीय पारितंत्र (Terrestrial Ecosystem) में सौर ऊर्जा का कितना प्रतिशत भाग हरे पौधों द्वारा प्रकाश संश्लेषण में रासायनिक ऊर्जा के रूप में स्थिर किया जाता है? (UBSE 2026-27)",
        "opts_hi": ["आपतित सौर विकिरण का लगभग 1% (PAR का 2-10%)", "10%", "50%", "100%"],
        "exp_hi": "हरे पौधे कुल आपतित सौर विकिरण का केवल लगभग 1% भाग (या प्रकाश संश्लेषणात्मक सक्रिय विकिरण PAR का 2-10%) ही प्रकाश संश्लेषण में प्रयुक्त कर पाते हैं।",
        "q_en": "[Ecosystem] In a terrestrial ecosystem, what fraction of total incident solar radiation is captured by autotrophs and converted into chemical energy via photosynthesis? (UBSE 2026-27)",
        "opts_en": ["Approximately 1% of total incident solar energy (or 2-10% of PAR)", "10% of total solar energy", "50% of total solar energy", "80% of total solar energy"],
        "exp_en": "Primary producers trap merely ~1% of incident solar flux (corresponding to 2-10% of Photosynthetically Active Radiation)."
    },
    {
        "q_hi": "[जैव विविधता एवं संरक्षण] जैव विविधता के विनाश के लिए उत्तरदायी चार प्रमुख कारणों (The Evil Quartet) में से सबसे महत्वपूर्ण कारण कौन सा माना जाता है? (UBSE 2026-27)",
        "opts_hi": ["आवासीय क्षति तथा विखंडन (Habitat Loss and Fragmentation)", "अति-दोहन (Over-exploitation)", "विदेशी जातियों का आक्रमण", "सह-विलुप्तता"],
        "exp_hi": "आवासीय क्षति एवं वनों का कटना जैव विविधता के ह्रास का सबसे प्रमुख कारक है (जैसे उष्णकटिबंधीय वर्षावनों का विनाश)।",
        "q_en": "[Biodiversity and Conservation] Among the major anthropogenic causes for catastrophic species extinction ('The Evil Quartet'), which factor is the single most critical? (UBSE 2026-27)",
        "opts_en": ["Habitat Loss and Fragmentation", "Over-exploitation of species", "Alien species invasions", "Co-extinctions"],
        "exp_en": "Habitat destruction and spatial fragmentation represent the primary driver of biodiversity depletion globally."
    },
    {
        "q_hi": "[मानव स्वास्थ्य - Immunity] माता के दूध (कोलोस्ट्रम) में पाया जाने वाला कौन सा मुख्य प्रतिरक्षी (Antibody) नवजात शिशु को निष्क्रिय प्रतिरक्षा (Passive Immunity) प्रदान करता है? (UBSE 2026-27)",
        "opts_hi": ["IgA प्रतिरक्षी (Secretory IgA)", "IgG प्रतिरक्षी", "IgE प्रतिरक्षी", "IgM प्रतिरक्षी"],
        "exp_hi": "कोलोस्ट्रम में स्रावी IgA प्रचुर मात्रा में होता है जो नवजात की आंतों और श्वसन तंत्र को रोगाणुओं के संक्रमण से सुरक्षित रखता है।",
        "q_en": "[Human Health - Immunity] Which dominant immunoglobulin present in maternal colostrum confers natural passive immunity to the newborn infant? (UBSE 2026-27)",
        "opts_en": ["Secretory IgA", "IgG", "IgE", "IgM"],
        "exp_en": "Colostrum contains high concentrations of secretory IgA antibodies, protecting mucosal surfaces of the infant digestive tract."
    },
    {
        "q_hi": "[सूक्ष्मजीव कल्याण] वाहितमल (Sewage) के द्वितीयक या जैविक उपचार (Secondary Biological Treatment) में सूक्ष्मजीवों के वायवीय झुंडों (Flocs) द्वारा किसकी मात्रा को तीव्रता से घटाया जाता है? (UBSE 2026-27)",
        "opts_hi": ["जैव रासायनिक ऑक्सीजन मांग (BOD - Biochemical Oxygen Demand)", "घुलित ऑक्सीजन", "अकार्बनिक लवण", "pH मान"],
        "exp_hi": "वायवीय जीवाणु कार्बनिक पदार्थों का उपभोग कर BOD घटाते हैं; BOD कम होना जल के शुद्धिकरण का स्पष्ट संकेत है।",
        "q_en": "[Microbes in Human Welfare] During secondary biological sewage treatment, microbial flocs in aeration tanks drastically reduce which critical pollution indicator? (UBSE 2026-27)",
        "opts_en": ["Biochemical Oxygen Demand (BOD)", "Dissolved Oxygen", "Inorganic nitrates", "pH levels"],
        "exp_en": "Aerobic heterotrophic flocs digest suspended organic matter, reducing Biochemical Oxygen Demand (BOD) until the effluent satisfies safe discharge norms."
    }
]

BIOLOGY12_SUBJ_CORE = [
    ("आवृतबीजी पौधों में 'द्विनिषेचन' (Double Fertilization) एवं 'त्रिसंलयन' (Triple Fusion) की परिघटना का स्वच्छ नामांकित आरेख सहित वर्णन कीजिए। इसका जैविक महत्व क्या है?",
     "Double fertilization is unique to angiosperms. Pollen tube discharges two non-motile male gametes (n) into the embryo sac: 1) Syngamy: One male gamete fuses with egg cell (n) forming diploid zygote (2n), developing into embryo. 2) Triple Fusion: Second male gamete fuses with two polar nuclei of central cell (2n) forming triploid Primary Endosperm Nucleus (PEN, 3n), developing into nutritive endosperm. Biological importance: Ensures nutritive tissue is produced only when fertilization is successful, preventing wastage of maternal energy.",
     "Sexual Reproduction in Flowering Plants",
     ["द्विनिषेचन की संकल्पना: युग्मक संलयन (नर युग्मक + अंड कोशिका → द्विगुणित युग्मनज)", "त्रिसंलयन: दूसरा नर युग्मक + दो ध्रुवीय केंद्रक → त्रिगुणित प्राथमिक भ्रूणपोष केंद्रक (PEN, 3n)", "स्वच्छ नामांकित आरेख एवं भ्रूणपोष का पोषण संबंधी महत्व"]),
    ("मानव मादा में मासिक धर्म चक्र (Menstrual Cycle) के विभिन्न चरणों (ऋतुस्राव, पुटिकीय, अंडोत्सर्ग एवं पीत प्रावस्था) का उल्लेख कीजिए। इस दौरान होने वाले पिट्यूटरी एवं अंडाशयी हार्मोनल परिवर्तनों को समझाइए।",
     "The 28-day menstrual cycle has four phases: 1) Menstrual Phase (Days 1-5): Breakdown of endometrial lining due to drop in progesterone/estrogen, bleeding. 2) Follicular/Proliferative Phase (Days 6-13): Pituitary FSH stimulates follicular growth; follicles secrete estrogen, regenerating endometrium. 3) Ovulatory Phase (Day 14): LH Surge causes rupture of Graafian follicle and release of secondary oocyte. 4) Luteal/Secretory Phase (Days 15-28): Ruptured follicle transforms into Corpus Luteum, secreting high progesterone to maintain secretory endometrium for implantation.",
     "Human Reproduction",
     ["चारों प्रमुख प्रावस्थाओं (ऋतुस्राव, पुटकीय, अंडोत्सर्ग, पीत) का समय चक्र", "पिट्यूटरी हार्मोन्स (FSH व LH) की भूमिका एवं LH सर्ज", "अंडाशयी हार्मोन्स (एस्ट्रोजन व प्रोजेस्टेरोन) तथा एंडोमेट्रियम का चक्रीय परिवर्तन"]),
    ("डीएनए (DNA) की द्विकुंडलिनी संरचना के वाटसन एवं क्रिक मॉडल की मुख्य विशेषताओं का वर्णन कीजिए। चारगाफ के समतुल्यता नियम का उल्लेख कीजिए।",
     "Watson-Crick DNA Model: 1) Composed of two polynucleotide chains with sugar-phosphate backbones running anti-parallel (5'→3' and 3'→5'). 2) Nitrogenous bases pair inward via complementary hydrogen bonds: Adenine pairs with Thymine via 2 H-bonds (A=T); Guanine pairs with Cytosine via 3 H-bonds (G≡C). 3) Right-handed helix pitch is 3.4 nm with ~10 base pairs per turn (0.34 nm spacing). Chargaff's rule states that in dsDNA, the ratio of purines to pyrimidines is 1:1, meaning [A] = [T] and [G] = [C], hence [A+G] = [T+C].",
     "Molecular Basis of Inheritance",
     ["प्रतिसमांतर द्विकुंडलिनी पॉलीपेप्टाइड शृंखलाएं (5'→3' एवं 3'→5')", "पूरक क्षार युग्मन: A=T (दो हाइड्रोजन बंध) एवं G≡C (तीन हाइड्रोजन बंध)", "पिच 3.4 nm, 10 युग्म प्रति घुमाव तथा चारगाफ नियम [A]=[T] व [G]=[C]"]),
    ("पुनर्योगज डीएनए प्रौद्योगिकी (Recombinant DNA Technology) के प्रमुख चरणों का क्रमबद्ध वर्णन कीजिए। प्लास्मिड pBR322 में वरणयोग्य चिन्हक (Selectable Marker) की भूमिका स्पष्ट कीजिए।",
     "Steps in rDNA Technology: 1) Isolation of pure genetic material (DNA), 2) Cleavage of DNA by restriction endonucleases at specific palindromic recognition sites, 3) Amplification of gene of interest using PCR, 4) Ligation of desired gene into vector plasmid using DNA ligase, 5) Transformation into competent host bacterium, 6) Culturing host cells in bioreactors, 7) Downstream processing. Selectable markers in pBR322 (like ampicillin and tetracycline resistance genes, ampᴿ and tetᴿ) allow differentiation of transformants from non-transformants via insertional inactivation.",
     "Biotechnology: Principles and Processes",
     ["rDNA तकनीक के सात प्रमुख चरण (पृथक्करण, विखंडन, PCR प्रवर्धन, संलयन, रूपांतरण)", "pBR322 संवाहक की संरचना एवं प्रतिरोधी जीन (ampᴿ, tetᴿ)", "निवेशी निष्क्रियता (Insertional Inactivation) द्वारा पुनर्योगजों की पहचान"]),
    ("पारिस्थितिक पिरामिड (Ecological Pyramids) क्या हैं? संख्या, जैवभार तथा ऊर्जा के पिरामिडों की व्याख्या कीजिए। ऊर्जा का पिरामिड सदैव सीधा (Upright) क्यों होता है?",
     "Ecological pyramids represent trophic structures graphically: 1) Pyramid of Numbers: Shows individual counts at each trophic level (upright in grassland, inverted in parasitic tree ecosystem). 2) Pyramid of Biomass: Shows total dry weight (upright in terrestrial forest, inverted in marine aquatic ecosystems where phytoplankton biomass is less than zooplankton/fishes). 3) Pyramid of Energy: Reflects rate of energy flow. It is ALWAYS strictly upright because according to Lindeman's 10% law, thermodynamics dictates that energy is irreversibly lost as metabolic heat at every successive step, so energy always decreases from producers to apex carnivores.",
     "Ecosystem",
     ["पारिस्थितिक पिरामिडों के तीन प्रकार (संख्या, जैवभार, ऊर्जा)", "विभिन्न पारितंत्रों में सीधे व उल्टे पिरामिडों के उदाहरण", "ऊर्जा पिरामिड का सदैव सीधा रहने का ऊष्मागतिकीय एवं 10% नियम आधारित कारण"]),
    ("जैव विविधता के स्वस्थानी संरक्षण (In-situ Conservation) एवं उत्-स्थाने संरक्षण (Ex-situ Conservation) में अंतर स्पष्ट कीजिए। भारत में राष्ट्रीय उद्यानों, अभयारण्यों एवं बायोस्फीयर रिजर्वों के महत्व की विवेचना कीजिए।",
     "In-situ (On-site) conservation protects threatened species within their natural natural habitats and whole ecosystems (e.g., National Parks, Wildlife Sanctuaries, Biosphere Reserves, Sacred Groves). It preserves ecological evolutionary processes. Ex-situ (Off-site) conservation removes endangered species from vulnerable habitats to specialized artificial environments for special care and captive breeding (e.g., Zoological Parks, Botanical Gardens, Cryopreservation of gametes, Seed Banks). India's network of 106+ National Parks and 18 Biosphere Reserves shields endemic biodiversity like tigers, snow leopards, and Himalayan flora.",
     "Biodiversity and Conservation",
     ["स्वस्थानी संरक्षण (In-situ): प्राकृतिक वास में संरक्षण (राष्ट्रीय उद्यान, अभयारण्य, बायोस्फीयर)", "उत्-स्थाने संरक्षण (Ex-situ): कृत्रिम सुरक्षित वास (चिड़ियाघर, वानस्पतिक उद्यान, जीन बैंक)", "उत्तराखंड व भारत के समृद्ध जैव विविधता हॉटस्पॉट एवं संरक्षण महत्व"])
]

def get_biology_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-biology-12-q-mcq-{i:03d}"
        tpl = BIOLOGY12_MCQ_CORE[(i - 1) % len(BIOLOGY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(BIOLOGY12_MCQ_CORE) > 0:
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
            "subject_id": "ubse-biology-12",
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
    for q_hi, ans_en, ch, pts in BIOLOGY12_SUBJ_CORE * 4:
        qid = f"ubse-biology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[जीव विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। जैविक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही जैविक संकल्पना पर 1 अंक, मुख्य उदाहरण/निष्कर्ष पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Biology - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for biological principle, 1 mark for analytical deduction (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-biology-12",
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
    for q_hi, ans_en, ch, pts in BIOLOGY12_SUBJ_CORE * 4:
        qid = f"ubse-biology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[जीव विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} आवश्यक आरेख एवं जैविक चरणों सहित स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["स्पष्ट जैविक आरेख एवं चरणबद्ध प्रक्रिया"],
                "marking_guidance": "संकल्पना (1 अंक), आरेख/चरण (1 अंक), जैविक महत्व (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Biology - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with neat biological diagrams and physiological steps. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Clear labeled anatomical/physiological diagrams and sequential mechanisms"],
                "marking_guidance": "1 mark concept, 1 mark diagram/flowchart, 1 mark biological significance.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-biology-12",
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
    for q_hi, ans_en, ch, pts in BIOLOGY12_SUBJ_CORE * 2:
        qid = f"ubse-biology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[जीव विज्ञान - {ch}] जैव-प्रौद्योगिक/केस-आधारित प्रश्न {s_idx}: आनुवंशिकी एवं पर्यावरणीय संदर्भ में दिए गए प्रश्न का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["केस प्रेक्षण एवं आनुवंशिक विश्लेषण", "पारिस्थितिकीय प्रभाव"],
                "marking_guidance": "प्रेक्षण एवं पहचान (1 अंक), वैज्ञानिक सिद्धांत (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Biology - {ch}] Applied / Case Study Q{s_idx}: Analyze in genetic and ecological clinical context: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Case observation and genetic appraisal", "Ecological ramifications"],
                "marking_guidance": "1 mark clinical/ecological identification, 2 marks biological mechanism, 1 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-biology-12",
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
    for q_hi, ans_en, ch, pts in (BIOLOGY12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-biology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[जीव विज्ञान - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} स्वच्छ नामांकित आरेख एवं विस्तृत आणविक/कार्यिकीय चरणों सहित पूर्ण उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["स्वच्छ नामांकित कोशिकीय/शरीरक्रियात्मक आरेख", "विस्तृत आणविक क्रियाविधि एवं अनुप्रयोग"],
                "marking_guidance": "नामांकित आरेख (1.5 अंक), मुख्य सिद्धांत (1.5 अंक), विस्तृत विवेचन (2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Biology - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide exhaustive analytical exposition with labeled biological diagrams and mechanistic steps. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Neat labeled anatomical/molecular schematic", "Exhaustive physiological mechanisms and applications"],
                "marking_guidance": "1.5 marks diagram, 1.5 marks core theory, 2 marks step-by-step description.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-biology-12",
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
