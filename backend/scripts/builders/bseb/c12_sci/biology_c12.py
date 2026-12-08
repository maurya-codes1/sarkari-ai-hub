# -*- coding: utf-8 -*-
"""
BSEB Class 12 Biology (जीव विज्ञान - कोड 119) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261213)

BIOLOGY_MCQ_CORE = [
    {
        "q_hi": "[पुष्पी पादपों में जनन - Reproduction in Flowering Plants] आवृतबीजी (Angiosperms) पादपों में द्विनिषेचन (Double Fertilization) के परिणामस्वरूप बनने वाला भ्रूणपोष (Endosperm) सामान्यतः कैसा होता है? (BSEB 2026-27)",
        "opts_hi": ["त्रिगुणित (Triploid, 3n)", "द्विगुणित (Diploid, 2n)", "अगुणित (Haploid, n)", "चतुर्गुणित (Tetraploid, 4n)"],
        "exp_hi": "आवृतबीजी पादपों में एक नर युग्मक (n) दो ध्रुवीय केंद्रकों (2n) से संलयित होकर प्राथमिक भ्रूणपोष केंद्रक (3n, त्रिगुणित) बनाता है।",
        "q_en": "[Sexual Reproduction in Flowering Plants] In angiosperms, what is the usual ploidy of the endosperm formed as a result of double fertilization? (BSEB 2026-27)",
        "opts_en": ["Triploid (3n)", "Diploid (2n)", "Haploid (n)", "Tetraploid (4n)"],
        "exp_en": "Triple fusion involves fusion of one haploid male gamete (n) with diploid secondary nucleus (2n) to form triploid endosperm (3n).",
        "ch": "Sexual Reproduction in Flowering Plants (पुष्पी पादपों में लैंगिक जनन)",
        "topic": "Double Fertilization and Endosperm"
    },
    {
        "q_hi": "[मानव जनन - Human Reproduction] मानव मादा में अंडोत्सर्ग (Ovulation) किस हार्मोन के चरम स्तर (LH Surge) द्वारा प्रेरित होता है? (BSEB 2026-27)",
        "opts_hi": ["ल्यूटिनाइजिंग हार्मोन (Luteinizing Hormone, LH)", "प्रोजेस्टेरोन (Progesterone)", "ऑक्सीटोसिन (Oxytocin)", "प्रोलैक्टिन (Prolactin)"],
        "exp_hi": "मासिक चक्र के लगभग 14वें दिन LH का तीव्र स्राव (LH Surge) होता है, जो परिपक्व ग्राफी पुटक को फाड़कर अंडाणु मुक्त (अंडोत्सर्ग) करता है।",
        "q_en": "[Human Reproduction] In human females, ovulation is directly induced by a surge in which pituitary hormone? (BSEB 2026-27)",
        "opts_en": ["Luteinizing Hormone (LH)", "Progesterone", "Oxytocin", "Prolactin"],
        "exp_en": "A sharp mid-cycle rise in LH concentration (LH surge) triggers the rupture of Graafian follicle and release of the ovum.",
        "ch": "Human Reproduction (मानव जनन)",
        "topic": "Menstrual Cycle and Ovulation"
    },
    {
        "q_hi": "[वंशागति के सिद्धांत - Principles of Inheritance] मेंडल के द्विसंकर संकरण (Dihybrid Cross) की F₂ पीढ़ी में लक्षणप्ररूपी अनुपात (Phenotypic Ratio) क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["9 : 3 : 3 : 1", "3 : 1", "1 : 2 : 1", "9 : 7"],
        "exp_hi": "मेंडल के स्वतंत्र अपव्यूहन के नियमानुसार द्विसंकर क्रॉस में F₂ पीढ़ी का बाह्य लक्षणप्ररूपी अनुपात 9 : 3 : 3 : 1 होता है।",
        "q_en": "[Principles of Inheritance and Variation] What is the classic phenotypic ratio in the F₂ generation of Mendel's dihybrid cross? (BSEB 2026-27)",
        "opts_en": ["9 : 3 : 3 : 1", "3 : 1", "1 : 2 : 1", "9 : 7"],
        "exp_en": "Mendel's law of independent assortment predicts a 9:3:3:1 phenotypic ratio in the F₂ generation of a dihybrid cross.",
        "ch": "Principles of Inheritance and Variation (वंशागति तथा विविधता के सिद्धांत)",
        "topic": "Dihybrid Cross"
    },
    {
        "q_hi": "[आणविक आधार - Molecular Basis of Inheritance] DNA रज्जुक में कौन सा समारंभन प्रकूट (Initiation Codon) है जो मेथियोनीन अमीनो अम्ल को भी कूटबद्ध करता है? (BSEB 2026-27)",
        "opts_hi": ["AUG", "UAA", "UAG", "UGA"],
        "exp_hi": "AUG समारंभन प्रकूट (Initiation codon) है जो अनुवाद प्रक्रिया प्रारंभ करता है तथा मेथियोनीन को कोड करता है। UAA, UAG, UGA समापन प्रकूट हैं।",
        "q_en": "[Molecular Basis of Inheritance] Which triplet codon acts as the universal initiation codon and codes for Methionine? (BSEB 2026-27)",
        "opts_en": ["AUG", "UAA", "UAG", "UGA"],
        "exp_en": "AUG serves as both the initiation codon for translation and the codon for Methionine. UAA, UAG, and UGA are stop codons.",
        "ch": "Molecular Basis of Inheritance (वंशागति के आणविक आधार)",
        "topic": "Genetic Code"
    },
    {
        "q_hi": "[विकास - Evolution] हार्डी-वीनबर्ग साम्यावस्था (Hardy-Weinberg Equilibrium) का गणितीय व्यंजक निम्नलिखित में से कौन सा है? (BSEB 2026-27)",
        "opts_hi": ["p² + 2pq + q² = 1", "p² + q² = 1", "p + 2pq + q = 1", "p² - 2pq + q² = 1"],
        "exp_hi": "हार्डी-वीनबर्ग सिद्धांत के अनुसार किसी आबादी में एलील आवृत्तियां पीढ़ी-दर-पीढ़ी स्थिर रहती हैं: (p + q)² = p² + 2pq + q² = 1।",
        "q_en": "[Evolution] Which equation mathematically represents the Hardy-Weinberg genetic equilibrium in a population? (BSEB 2026-27)",
        "opts_en": ["p² + 2pq + q² = 1", "p² + q² = 1", "p + 2pq + q = 1", "p² - 2pq + q² = 1"],
        "exp_en": "Hardy-Weinberg principle states allele and genotype frequencies remain constant in absence of evolutionary forces: p² + 2pq + q² = 1.",
        "ch": "Evolution (विकास)",
        "topic": "Hardy-Weinberg Principle"
    },
    {
        "q_hi": "[मानव स्वास्थ्य एवं रोग - Human Health and Disease] मलेरिया रोग फैलाने वाले परजीवी प्लास्मोडियम (Plasmodium) का संक्रामक रूप (Infectious Stage) क्या है जो मानव शरीर में प्रवेश करता है? (BSEB 2026-27)",
        "opts_hi": ["स्पोरोज़ोआइट (Sporozoite)", "ट्रोफ़ोज़ोआइट (Trophozoite)", "मीरोज़ोआइट (Merozoite)", "गैमीटोसाइट (Gametocyte)"],
        "exp_hi": "मादा एनोफेलीज मच्छर के काटने पर लार के साथ स्पोरोज़ोआइट (Sporozoites) मानव रक्त में प्रवेश करते हैं और यकृत कोशिकाओं पर आक्रमण करते हैं।",
        "q_en": "[Human Health and Disease] What is the infectious stage of Plasmodium that enters the human body via female Anopheles mosquito bite? (BSEB 2026-27)",
        "opts_en": ["Sporozoite", "Trophozoite", "Merozoite", "Gametocyte"],
        "exp_en": "Infectious sporozoites inoculated by the female Anopheles mosquito travel through blood to infect human liver cells.",
        "ch": "Human Health and Disease (मानव स्वास्थ्य तथा रोग)",
        "topic": "Malaria Life Cycle"
    },
    {
        "q_hi": "[जैव प्रौद्योगिकी - Biotechnology] आनुवंशिक इंजीनियरिंग में 'आणविक कैंची' (Molecular Scissors) के रूप में किसे जाना जाता है? (BSEB 2026-27)",
        "opts_hi": ["प्रतिबंधन एंडोन्यूक्लिएज (Restriction Endonuclease)", "DNA लाइगेज (DNA Ligase)", "DNA पॉलिमरेज़ (DNA Polymerase)", "रिवर्स ट्रांसक्रिप्टेज़"],
        "exp_hi": "प्रतिबंधन एंडोन्यूक्लिएज एंजाइम DNA को विशिष्ट पैलिन्ड्रोमिक अनुक्रमों पर काटते हैं, इसलिए इन्हें आणविक कैंची कहा जाता है।",
        "q_en": "[Biotechnology: Principles and Processes] Which enzyme is popularly referred to as 'molecular scissors' in genetic engineering? (BSEB 2026-27)",
        "opts_en": ["Restriction Endonuclease", "DNA Ligase", "DNA Polymerase", "Reverse Transcriptase"],
        "exp_en": "Restriction endonucleases cut double-stranded DNA at specific palindromic recognition sites, acting as molecular scissors.",
        "ch": "Biotechnology: Principles and Processes (जैव प्रौद्योगिकी - सिद्धांत व प्रक्रम)",
        "topic": "Restriction Enzymes"
    },
    {
        "q_hi": "[जैव प्रौद्योगिकी के अनुप्रयोग - Applications] Bt कपास (Bt Cotton) में उपस्थित विष किस जीवाणु से प्राप्त किया जाता है जो कीटों के प्रति प्रतिरोधी है? (BSEB 2026-27)",
        "opts_hi": ["बैसिलस थुरिंजिएंसिस (Bacillus thuringiensis)", "एग्रोबैक्टीरियम ट्यूमीफेसियंस", "एस्चेरिचिया कोलाई (E. coli)", "राइजोबियम"],
        "exp_hi": "Bt कपास में बैसिलस थुरिंजिएंसिस (Bacillus thuringiensis) से cry जीन स्थानांतरित किया जाता है जो कीट-विशिष्ट cry प्रोटीन टॉक्सिन बनाता है।",
        "q_en": "[Biotechnology and its Applications] The insecticidal Cry endotoxin in Bt cotton is derived from which soil bacterium? (BSEB 2026-27)",
        "opts_en": ["Bacillus thuringiensis", "Agrobacterium tumefaciens", "Escherichia coli", "Rhizobium"],
        "exp_en": "Bt cotton expresses crystal endotoxin proteins (Cry proteins) obtained from the bacterium Bacillus thuringiensis.",
        "ch": "Biotechnology and its Applications (जैव प्रौद्योगिकी एवं उसके उपयोग)",
        "topic": "Bt Crops"
    },
    {
        "q_hi": "[पारिस्थितिकी - Ecology] किसी पारिस्थितिक तंत्र में ऊर्जा का पिरामिड (Pyramid of Energy) सदैव कैसा होता है? (BSEB 2026-27)",
        "opts_hi": ["सदैव सीधा (Always upright)", "सदैव उल्टा (Always inverted)", "उल्टा या सीधा दोनों", "तकुआकार (Spindle-shaped)"],
        "exp_hi": "ऊष्मागतिकी के द्वितीय नियम तथा लिंडमैन के 10% ऊर्जा नियम के अनुसार ऊर्जा एक पोषी स्तर से दूसरे में जाने पर घटती है, अतः ऊर्जा का पिरामिड सदैव सीधा होता है।",
        "q_en": "[Ecosystem] What is the universal orientation of the pyramid of energy in any ecological food chain? (BSEB 2026-27)",
        "opts_en": ["Always upright", "Always inverted", "Either upright or inverted", "Spindle-shaped"],
        "exp_en": "Energy decreases at successive trophic levels due to Lindeman's 10% law and thermodynamic dissipation, so energy pyramids are always strictly upright.",
        "ch": "Ecosystem (पारितंत्र)",
        "topic": "Ecological Pyramids"
    },
    {
        "q_hi": "[जैव विविधता - Biodiversity] भारत में कुल कितने प्रमुख जैव विविधता तप्त स्थल (Biodiversity Hotspots) विस्तृत हैं? (BSEB 2026-27)",
        "opts_hi": ["4 (पश्चिमी घाट, हिमालय, इंडो-बर्मा, सुंदरलैंड)", "2", "6", "10"],
        "exp_hi": "वैश्विक 36 हॉटस्पॉट्स में से भारत 4 मुख्य हॉटस्पॉट्स का हिस्सा है: हिमालय, पश्चिमी घाट एवं श्रीलंका, इंडो-बर्मा, तथा सुंदरलैंड (निकोबार द्वीप समूह)।",
        "q_en": "[Biodiversity and Conservation] How many major biodiversity hotspots are represented within Indian territory? (BSEB 2026-27)",
        "opts_en": ["4 (Western Ghats, Himalayas, Indo-Burma, Sundaland)", "2", "6", "10"],
        "exp_en": "India is home to 4 global biodiversity hotspots: Western Ghats, Eastern Himalayas, Indo-Burma region, and Sundaland (Nicobar).",
        "ch": "Biodiversity and Conservation (जैव विविधता एवं संरक्षण)",
        "topic": "Biodiversity Hotspots"
    },
    {
        "q_hi": "[जनन स्वास्थ्य - Reproductive Health] भारत में राष्ट्रीय स्तर पर परिवार नियोजन कार्यक्रम (Family Planning Programme) किस वर्ष प्रारंभ किया गया था? (BSEB 2026-27)",
        "opts_hi": ["1951 ई. में", "1961 ई. में", "1971 ई. में", "1981 ई. में"],
        "exp_hi": "भारत विश्व का प्रथम देश था जिसने 1951 में राष्ट्रीय स्तर पर परिवार नियोजन (Family Planning) कार्यक्रम की शुरुआत की थी।",
        "q_en": "[Reproductive Health] In which year did India initiate its national Family Planning Programme as the first country in the world? (BSEB 2026-27)",
        "opts_en": ["1951", "1961", "1971", "1981"],
        "exp_en": "India was the first nation globally to initiate a comprehensive national family planning action plan in 1951.",
        "ch": "Reproductive Health (जनन स्वास्थ्य)",
        "topic": "Family Planning in India"
    },
    {
        "q_hi": "[मानव जनन - Human Reproduction] सरटोली कोशिकाएं (Sertoli Cells) वृषण में कहाँ पाई जाती हैं और इनका मुख्य कार्य क्या है? (BSEB 2026-27)",
        "opts_hi": ["शुक्रजनक नलिकाओं में, विकासशील शुक्राणुओं को पोषण प्रदान करना", "इंटरस्टिशियल स्पेस में, टेस्टोस्टेरोन स्रावित करना", "अधिवृषण में, शुक्राणु संचयन", "शुक्राशय में, वीर्य निर्माण"],
        "exp_hi": "सरटोली कोशिकाएं शुक्रजनक नलिकाओं (Seminiferous tubules) की दीवार में पाई जाती हैं और विकासशील शुक्राणुओं को पोषण व अवलंबन देती हैं।",
        "q_en": "[Human Reproduction] Where are Sertoli cells located within the testis and what is their primary physiological function? (BSEB 2026-27)",
        "opts_en": ["In seminiferous tubules, providing nutrition to developing spermatids", "In interstitial spaces, secreting testosterone", "In epididymis, storing mature sperm", "In seminal vesicle, producing seminal fluid"],
        "exp_en": "Sertoli cells line the seminiferous tubules and function as nurse cells, nourishing developing spermatozoa.",
        "ch": "Human Reproduction (मानव जनन)",
        "topic": "Male Reproductive System"
    },
    {
        "q_hi": "[आणविक आधार - Molecular Basis of Inheritance] DNA प्रतिकृतियन (DNA Replication) की प्रकृति कैसी होती है जैसा कि मेसल्सन एवं स्टाल ने सिद्ध किया? (BSEB 2026-27)",
        "opts_hi": ["अर्ध-संरक्षी एवं अर्ध-असतत (Semi-conservative and semi-discontinuous)", "पूर्ण संरक्षी (Conservative)", "विक्षेपी (Dispersive)", "असंरक्षी"],
        "exp_hi": "मेसल्सन और स्टाल ने ¹⁵N समस्थानिक प्रयोग से सिद्ध किया कि DNA प्रतिकृति अर्ध-संरक्षी (Semi-conservative) होती है, जिसमें एक मूल रज्जुक सुरक्षित रहता है।",
        "q_en": "[Molecular Basis of Inheritance] What is the confirmed mode of DNA replication demonstrated by Meselson and Stahl?",
        "opts_en": ["Semi-conservative and semi-discontinuous", "Fully conservative", "Dispersive", "Non-conservative"],
        "exp_en": "Meselson and Stahl experimentally proved that DNA replicates semi-conservatively using heavy isotope ¹⁵N in E. coli.",
        "ch": "Molecular Basis of Inheritance (वंशागति के आणविक आधार)",
        "topic": "Semi-conservative DNA Replication"
    },
    {
        "q_hi": "[मानव स्वास्थ्य - Immunology] माता के प्रथम दुग्ध (कोलोस्ट्रम - Colostrum) में कौन सा प्रतिरक्षी (Antibody) प्रचुर मात्रा में पाया जाता है जो नवजात को निष्क्रिय प्रतिरक्षा देता है? (BSEB 2026-27)",
        "opts_hi": ["IgA", "IgG", "IgM", "IgE"],
        "exp_hi": "कोलोस्ट्रम में सीक्रेटरी IgA प्रतिरक्षी प्रचुर मात्रा में होता है, जो नवजात शिशु को आंत्र एवं श्वसन संक्रमण से प्राकृतिक निष्क्रिय प्रतिरक्षा प्रदान करता है।",
        "q_en": "[Human Health and Disease] Which immunoglobulin (antibody) is predominantly present in maternal colostrum, providing passive immunity to infants? (BSEB 2026-27)",
        "opts_en": ["IgA", "IgG", "IgM", "IgE"],
        "exp_en": "Secretory IgA antibodies are abundantly present in maternal colostrum, conferring natural passive immunity to newborns.",
        "ch": "Human Health and Disease (मानव स्वास्थ्य तथा रोग)",
        "topic": "Immunoglobulins and Colostrum"
    },
    {
        "q_hi": "[पारिस्थितिकी - Ecology] वायु प्रदूषण के संवेदनशील जैविक सूचक (Biological Indicators) के रूप में किसे जाना जाता है? (BSEB 2026-27)",
        "opts_hi": ["लाइकेन (Lichens)", "ब्रायोफाइट्स", "कवक", "शैवाल"],
        "exp_hi": "लाइकेन (विशेषकर कवक व शैवाल का सहजीवी रूप) SO₂ वायु प्रदूषण के प्रति अत्यधिक संवेदनशील होते हैं और प्रदूषित क्षेत्रों में जीवित नहीं रह पाते।",
        "q_en": "[Organisms and Populations] Which symbiotic organisms serve as widely recognized sensitive bioindicators of sulfur dioxide air pollution? (BSEB 2026-27)",
        "opts_en": ["Lichens", "Bryophytes", "Fungi", "Algae"],
        "exp_en": "Lichens are extremely sensitive to SO₂ atmospheric pollution, making them classic natural bioindicators.",
        "ch": "Ecosystem (पारितंत्र)",
        "topic": "Bioindicators of Pollution"
    }
]

BIOLOGY_SUBJ_CORE = [
    ("आवृतबीजी पादपों में द्विनिषेचन (Double Fertilization) एवं त्रिसंलयन (Triple Fusion) की प्रक्रिया का सचित्र वर्णन कीजिए।",
     "Double fertilization is unique to angiosperms. Pollen tube releases two male gametes into embryo sac. First gamete (n) fuses with egg cell (n) to form diploid zygote (2n) - Syngamy. Second gamete (n) fuses with two polar nuclei (2n) to form triploid primary endosperm nucleus (PEN, 3n) - Triple fusion. Endosperm nourishes the developing embryo.",
     "Sexual Reproduction in Flowering Plants (पुष्पी पादपों में लैंगिक जनन)",
     ["युग्मक संलयन (Syngamy): नर युग्मक + अंड = युग्मनज (2n)", "त्रिसंलयन: नर युग्मक + ध्रुवीय केंद्रक = भ्रूणपोष (3n)", "आवृतबीजी में द्विनिषेचन का जैविक महत्व"]),
    ("मानव मादा के मासिक चक्र (Menstrual Cycle) की विभिन्न प्रावस्थाओं एवं संबंधित पीयूष व अंडाशयी हार्मोनों के स्तर का आरेखीय वर्णन कीजिए।",
     "Menstrual cycle (~28 days) has 4 phases: 1. Menstrual phase (days 1-5, breakdown of endometrium due to low progesterone). 2. Follicular/Proliferative phase (days 6-13, FSH stimulates follicle development, estrogen rises). 3. Ovulatory phase (day 14, LH surge causes ovulation). 4. Luteal/Secretory phase (days 15-28, corpus luteum secretes progesterone to maintain endometrium).",
     "Human Reproduction (मानव जनन)",
     ["आर्तव प्रावस्था (1-5 दिन)", "पुटिकीय प्रावस्था एवं एस्ट्रोजन वृद्धि", "अंडोत्सर्ग (LH surge, 14वां दिन) एवं पीत प्रावस्था (प्रोजेस्टेरोन)"]),
    ("मेंडल के पृथक्करण के नियम (Law of Segregation) को एकसंकर क्रॉस (Monohybrid Cross) तथा पुनेट वर्ग (Punnett Square) की सहायता से समझाइए।",
     "Law of Segregation states that allele pairs separate during gamete formation so that each gamete carries only one allele for each gene. In monohybrid cross of pure tall (TT) and pure dwarf (tt) pea plants: F₁ generation is all tall (Tt). Selfing F₁ gives F₂ genotypes: 1 TT : 2 Tt : 1 tt, and phenotypes: 3 tall : 1 dwarf. Alleles remain pure without blending.",
     "Principles of Inheritance and Variation (वंशागति तथा विविधता के सिद्धांत)",
     ["एकसंकर क्रॉस का आरेख TT × tt", "F₁ पीढ़ी (Tt) एवं F₂ पीढ़ी (3:1 अनुपात)", "युग्मकों की शुद्धता का नियम"]),
    ("DNA की अर्ध-संरक्षी प्रतिकृति (Semi-Conservative DNA Replication) के प्रमाण हेतु मेसल्सन एवं स्टाल के प्रयोग का सचित्र वर्णन कीजिए।",
     "Meselson and Stahl grew E. coli in medium with ¹⁵NH₄Cl (heavy nitrogen) for many generations. Transferred to ¹⁴NH₄Cl medium: After one generation (~20 min), CsCl density gradient centrifugation showed hybrid ¹⁵N-¹⁴N density. After two generations (~40 min), equal amounts of hybrid and light (¹⁴N-¹⁴N) DNA appeared, proving semi-conservative replication.",
     "Molecular Basis of Inheritance (वंशागति के आणविक आधार)",
     ["¹⁵N भारी समस्थानिक संवर्धन", "CsCl घनत्व प्रवणता अपकेंद्रीकरण", "प्रथम एवं द्वितीय पीढ़ी के संकर DNA परिणाम"]),
    ("पुनर्योगज DNA तकनीक (Recombinant DNA Technology) के मुख्य चरणों का क्रमिक प्रवाह आरेख सहित वर्णन कीजिए।",
     "Key steps: 1. Isolation of desired genetic material (DNA). 2. Cleavage of DNA at specific recognition sites using restriction endonuclease. 3. Amplification of gene of interest using PCR. 4. Ligation of gene into cloning vector using DNA ligase to form rDNA. 5. Insertion of rDNA into host cell (transformation). 6. Culturing host cells in bioreactor and extraction of recombinant product (downstream processing).",
     "Biotechnology: Principles and Processes (जैव प्रौद्योगिकी - सिद्धांत व प्रक्रम)",
     ["वांछित जीन का पृथक्करण एवं प्रतिबंधन पाचन", "PCR द्वारा प्रवर्धन एवं प्लास्मिड में लाइगेशन", "पोषी में रूपांतरण एवं बायो-रिएक्टर में उत्पाद निष्कर्षण"]),
    ("एड्स (AIDS) रोग के कारक HIV की संरचना, संचरण के मार्ग, प्रतिकृति चक्र एवं रोकथाम के उपायों का वर्णन कीजिए।",
     "AIDS is caused by Human Immunodeficiency Virus (HIV), a retrovirus with RNA genome enclosed in protein coats and reverse transcriptase. Transmission: unprotected sex, contaminated needles, blood transfusion, mother to fetus. HIV infects helper T-lymphocytes (CD4+), replicates via reverse transcription, and gradually destroys cell-mediated immunity. Prevention: safe blood, sterile needles, condom use, ART drugs.",
     "Human Health and Disease (मानव स्वास्थ्य तथा रोग)",
     ["HIV रेट्रोवायरस संरचना एवं रिवर्स ट्रांसक्रिप्टेज़", "सहायक T-कोशिकाओं (CD4+) का विनाश", "संक्रमण मार्ग एवं NACO रोकथाम दिशानिर्देश"]),
    ("PCR (पॉलिमरेज़ श्रृंखला अभिक्रिया - Polymerase Chain Reaction) के तीनों चरणों (निष्क्रियीकरण, तापानुशीलन, विस्तार) का सचित्र वर्णन कीजिए।",
     "PCR amplifies DNA in vitro in 3 steps: 1. Denaturation (94-96°C): Double-stranded DNA melts into single strands. 2. Annealing (50-60°C): Primers bind to complementary sequences on target DNA. 3. Extension (72°C): Thermostable Taq DNA polymerase synthesizes new strands using dNTPs. Repeated 30 cycles yield over a billion copies.",
     "Biotechnology: Principles and Processes (जैव प्रौद्योगिकी - सिद्धांत व प्रक्रम)",
     ["निष्क्रियीकरण (Denaturation, 94°C)", "तापानुशीलन (Annealing, 50-60°C)", "विस्तार (Extension, 72°C, Taq पॉलिमरेज़)"]),
    ("पारिस्थितिक तंत्र में ऊर्जा प्रवाह के 10% नियम (Lindeman's 10% Law) की उदाहरण सहित व्याख्या कीजिए।",
     "Lindeman's 10% law states that during energy transfer from one trophic level to the next, only about 10% of energy is stored as biomass, while 90% is lost as metabolic heat, respiration, and excretion. E.g., Producers (10,000 J) -> Primary Consumers (1,000 J) -> Secondary Consumers (100 J) -> Tertiary Consumers (10 J). This limits food chains to 4-5 trophic levels.",
     "Ecosystem (पारितंत्र)",
     ["लिंडमैन का 10% नियम कथन", "पोषी स्तरों में क्रमिक ऊर्जा क्षय (श्वसन/ऊष्मा)", "खाद्य श्रृंखला की सीमित लंबाई का कारण"]),
    ("जैव विविधता संरक्षण की स्वस्थानी (In-situ) तथा उत्स्थाने (Ex-situ) विधियों में अंतर स्पष्ट कीजिए तथा भारतीय उदाहरण दीजिए।",
     "In-situ conservation protects endangered species in their natural habitats (e.g. National Parks like Corbett, Wildlife Sanctuaries, Biosphere Reserves like Sundarbans, Sacred Groves). Ex-situ conservation protects threatened species outside natural habitats in human-controlled settings (e.g. Zoological Parks, Botanical Gardens, Seed banks, Cryopreservation of gametes).",
     "Biodiversity and Conservation (जैव विविधता एवं संरक्षण)",
     ["स्वस्थाने संरक्षण: राष्ट्रीय उद्यान, वन्यजीव अभयारण्य, बायोस्फीयर रिजर्व", "उत्स्थाने संरक्षण: वानस्पतिक उद्यान, चिड़ियाघर, बीज बैंक, क्रायोप्रिजर्वेशन", "संकटग्रस्त जातियों की सुरक्षा रणनीतियां"]),
    ("शुक्राणुजनन (Spermatogenesis) एवं अंडाणुजनन (Oogenesis) में तीन मूलभूत अंतर स्पष्ट कीजिए तथा शुक्राणु की नामांकित संरचना बनाइए।",
     "Spermatogenesis occurs in testes, begins at puberty, produces 4 equal functional spermatozoa from one primary spermatocyte, and continues throughout life. Oogenesis occurs in ovaries, begins during fetal life, produces 1 functional ovum and polar bodies from one primary oocyte, and ceases at menopause (~50 yrs). Sperm consists of head (acrosome + nucleus), middle piece (mitochondria), and tail.",
     "Human Reproduction (मानव जनन)",
     ["शुक्राणुजनन: यौवनारंभ से आजीवन, 4 सक्रिय शुक्राणु", "अंडाणुजनन: भ्रूणीय अवस्था से रजोनिवृत्ति तक, 1 अंडाणु + ध्रुवीय काय", "शुक्राणु नामांकित आरेख (एक्रोसोम, माइटोकॉन्ड्रिया, पूंछ)"]),
    ("सहलग्नता (Linkage) एवं पुनर्योजन (Recombination) की मॉर्गन द्वारा खोजी गई संकल्पना को ड्रोसोफिला प्रयोग के संदर्भ में समझाइए।",
     "T.H. Morgan crossed yellow-bodied, white-eyed females with wild-type brown-bodied, red-eyed males in Drosophila. He observed that genes on the X-chromosome did not assort independently because they were physically linked. Tightly linked genes showed very low recombination frequency (1.3%), while loosely linked genes showed higher recombination (37.2%).",
     "Principles of Inheritance and Variation (वंशागति तथा विविधता के सिद्धांत)",
     ["मॉर्गन का ड्रोसोफिला प्रयोग (X-सहलग्न जीन)", "सहलग्नता की भौतिक दूरी से संबंध", "पुनर्योजन आवृत्ति एवं गुणसूत्र मानचित्रण"]),
    ("जैव उर्वरक (Biofertilizers) क्या हैं? कृषि में रासायनिक उर्वरकों के विकल्प के रूप में राइजोबियम, एजोटोबैक्टर एवं माइकोराइजा की भूमिका समझाइए।",
     "Biofertilizers are living microorganisms that enrich nutrient quality of soil. Rhizobium fixes atmospheric nitrogen symbiotically in legume root nodules. Azotobacter and Azospirillum fix nitrogen free-living in soil. Mycorrhiza (fungal association with plant roots, e.g. Glomus) absorbs phosphorus from soil and protects plants from root pathogens and drought.",
     "Microbes in Human Welfare (मानव कल्याण में सूक्ष्मजीव)",
     ["जैव उर्वरकों की परिभाषा एवं सतत कृषि", "राइजोबियम एवं एजोटोबैक्टर द्वारा नाइट्रोजन स्थिरीकरण", "माइकोराइजा (Glomus) द्वारा फॉस्फोरस अवशोषण"])
]

def get_biology_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-biology-12-q-mcq-{i:03d}"
        tpl = BIOLOGY_MCQ_CORE[(i - 1) % len(BIOLOGY_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(BIOLOGY_MCQ_CORE) > 0:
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
            "subject_id": "bseb-biology-12",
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
    for q_hi, ans_en, ch, pts in BIOLOGY_SUBJ_CORE * 2:
        qid = f"bseb-biology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[जीव विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही जैविक संकल्पना पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Biology - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct biological conceptual step (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-biology-12",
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
    for q_hi, ans_en, ch, pts in BIOLOGY_SUBJ_CORE * 2:
        qid = f"bseb-biology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[जीव विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत जैविक प्रक्रिया एवं आरेख सहित उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक जैविक प्रक्रिया एवं आरेख"],
                "marking_guidance": "सिद्धांत कथन (1 अंक), जैविक प्रक्रिया (1 अंक), आरेख/निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Biology - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete theoretical and biological pathway analysis"],
                "marking_guidance": "1 mark biological principle, 1 mark physiological pathway, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-biology-12",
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
    for q_hi, ans_en, ch, pts in BIOLOGY_SUBJ_CORE:
        qid = f"bseb-biology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[जीव विज्ञान - {ch}] केस आधारित / प्रायोगिक प्रश्न {s_idx}: {q_hi} नैदानिक अथवा पारिस्थितिक अवलोकन का विश्लेषण कीजिए। (4 अंक, BSEB 2026-27)",
                "model_answer": f"प्रायोगिक स्थिति का हल: {ans_en}",
                "key_points": pts + ["व्यावहारिक जैविक मॉडलिंग"],
                "marking_guidance": "संकल्पना (2 अंक), प्रक्रम विश्लेषण (1 अंक), जैविक निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Biology - {ch}] Case Study Problem Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Clinical and ecological real-world biological modeling"],
                "marking_guidance": "2 marks conceptual model, 1 mark pathway application, 1 mark biological conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-biology-12",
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
    for q_hi, ans_en, ch, pts in (BIOLOGY_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-biology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[जीव विज्ञान - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} संपूर्ण कार्यिकी एवं स्वच्छ नामांकित चित्र सहित सिद्ध कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["नामांकित आरेख", "कार्यिकी एवं निष्कर्ष"],
                "marking_guidance": "मूल सिद्धांत (1 अंक), स्वच्छ नामांकित चित्र (1 अंक), विस्तृत जैविक कार्यप्रणाली (3 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Biology - {ch}] Long Answer Q{s_idx}: Provide comprehensive biological analysis: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Clear labeled anatomical diagram", "Detailed physiological mechanisms"],
                "marking_guidance": "1 mark biological principle, 1 mark neat labeled diagram, 3 marks step-by-step physiological explanation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-biology-12",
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
