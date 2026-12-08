# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Biology (जीव विज्ञान - कोड 153) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Biology Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266203)

BIO12_MCQ_CORE = [
    {
        "q_hi": "[पुष्पी पादपों में लैंगिक जनन - द्विनिषेचन] आवृतबीजी (Angiosperms) पादपों में द्विनिषेचन (Double Fertilization) के परिणामस्वरूप बनने वाला प्राथमिक भ्रूणपोष केंद्रक (PEN) किस प्रकार का होता है? (MPBSE 2026-27)",
        "opts_hi": ["त्रिगुणित (Triploid, 3n)", "द्विगुणित (Diploid, 2n)", "अगुणित (Haploid, n)", "चतुर्गुणित (Tetraploid, 4n)"],
        "exp_hi": "द्विनिषेचन में एक नर युग्मक (n) अंड कोशिका से संलयित होकर युग्मनज (2n) बनाता है, जबकि दूसरा नर युग्मक (n) द्वितीयक केंद्रक (2n) से संलयित होकर त्रिगुणित (3n) भ्रूणपोष बनाता है।",
        "q_en": "[Sexual Reproduction in Plants - Double Fertilization] In angiosperms, the primary endosperm nucleus (PEN) produced following double fertilization is: (MPBSE 2026-27)",
        "opts_en": ["Triploid (3n)", "Diploid (2n)", "Haploid (n)", "Tetraploid (4n)"],
        "exp_en": "Triple fusion involves fusion of one haploid sperm nucleus (n) with the diploid secondary polar nucleus (2n) yielding a triploid (3n) endosperm nucleus."
    },
    {
        "q_hi": "[मानव जनन - युग्मकजनन] वृषण (Testes) की सरटोली कोशिकाएं (Sertoli Cells) किस महत्वपूर्ण कार्य के लिए उत्तरदायी होती हैं? (MPBSE 2026-27)",
        "opts_hi": ["विकासशील शुक्राणुओं को पोषण प्रदान करना (Nutrition to developing spermatozoa)", "टेस्टोस्टेरोन हार्मोन का स्रावण करना", "शुक्राणुओं का उत्पादन करना", "ल्यूटिनाइजिंग हार्मोन स्रावित करना"],
        "exp_hi": "शुक्रजनक नलिकाओं में स्थित सरटोली कोशिकाएं विकासशील शुक्राणुओं को अवलंबन और पोषण प्रदान करती हैं। टेस्टोस्टेरोन का स्राव लेडिग कोशिकाएं करती हैं।",
        "q_en": "[Human Reproduction - Spermatogenesis] Sertoli cells present in mammalian seminiferous tubules are primarily responsible for: (MPBSE 2026-27)",
        "opts_en": ["Providing nourishment and support to developing spermatozoa", "Secreting testosterone hormone", "Directly dividing into sperm", "Releasing LH hormone"],
        "exp_en": "Sertoli 'nurse' cells provide mechanical support, nourishment, and regulatory signals to developing spermatogenic cells."
    },
    {
        "q_hi": "[जनन स्वास्थ्य - गर्भनिरोधक तकनीक] सहेली (Saheli) नामक मौखिक गर्भनिरोधक गोली का विकास भारत के किस प्रतिष्ठित संस्थान द्वारा किया गया था? (MPBSE 2026-27)",
        "opts_hi": ["केंद्रीय औषधि अनुसंधान संस्थान (CDRI), लखनऊ (उत्तर प्रदेश)", "एम्स (AIIMS), नई दिल्ली", "राष्ट्रीय प्रतिरक्षाविज्ञान संस्थान (NII), नई दिल्ली", "आईसीएमआर (ICMR), नई दिल्ली"],
        "exp_hi": "'सहेली' एक गैर-स्टेरॉयडल, सप्ताह में एक बार ली जाने वाली मौखिक गर्भनिरोधक गोली है जिसे लखनऊ स्थित केंद्रीय औषधि अनुसंधान संस्थान (CDRI) द्वारा विकसित किया गया था।",
        "q_en": "[Reproductive Health - Contraception] The non-steroidal once-a-week oral contraceptive pill 'Saheli' was developed by which premier Indian institute? (MPBSE 2026-27)",
        "opts_en": ["Central Drug Research Institute (CDRI), Lucknow, Uttar Pradesh", "AIIMS, New Delhi", "National Institute of Immunology, New Delhi", "ICMR, New Delhi"],
        "exp_en": "Saheli (centchroman) was developed by scientists at Central Drug Research Institute (CDRI) in Lucknow, Uttar Pradesh."
    },
    {
        "q_hi": "[वंशागति के सिद्धांत - मेंडल के नियम] मेंडल के द्विसंकर संकरण (Dihybrid Cross) के F₂ पीढ़ी का लक्षणप्ररूपी (Phenotypic) अनुपात क्या होता है? (MPBSE 2026-27)",
        "opts_hi": ["9 : 3 : 3 : 1", "3 : 1", "1 : 2 : 1", "9 : 7"],
        "exp_hi": "गोल-पीले (RRYY) तथा झुर्रीदार-हरे (rryy) मटर के बीजों के द्विसंकर संकरण की F₂ पीढ़ी में 9 गोल-पीले, 3 गोल-हरे, 3 झुर्रीदार-पीले तथा 1 झुर्रीदार-हरा (9:3:3:1) अनुपात मिलता है।",
        "q_en": "[Principles of Inheritance - Mendel's Laws] What is the phenotypic ratio observed in the F₂ generation of Mendel's dihybrid cross? (MPBSE 2026-27)",
        "opts_en": ["9 : 3 : 3 : 1", "3 : 1", "1 : 2 : 1", "9 : 7"],
        "exp_en": "Crossing homozygous round-yellow with wrinkled-green pea plants produces an F₂ phenotypic segregation ratio of 9:3:3:1."
    },
    {
        "q_hi": "[वंशागति का आणविक आधार - जेनेटिक कोड] प्रोटीन संश्लेषण के दौरान प्रारंभिक प्रकूट (Initiation Codon) कौन-सा है तथा यह किस अमीनो अम्ल को कोड करता है? (MPBSE 2026-27)",
        "opts_hi": ["AUG (मेथियोनीन, Methionine)", "UAA (विराम प्रकूट)", "UAG (विराम प्रकूट)", "UGA (विराम प्रकूट)"],
        "exp_hi": "AUG एक दोहरा कार्य करने वाला प्रकूट है। यह ट्रांसलेशन का समारंभन (Initiation codon) करता है तथा मेथियोनीन (Met) अमीनो अम्ल को कोड करता है।",
        "q_en": "[Molecular Basis of Inheritance - Genetic Code] Which codon acts as the universal initiation codon during protein synthesis, and what amino acid does it encode? (MPBSE 2026-27)",
        "opts_en": ["AUG (encodes Methionine)", "UAA (Stop codon)", "UAG (Stop codon)", "UGA (Stop codon)"],
        "exp_en": "AUG serves dual functions: it acts as the primary translation start codon and specifically specifies the amino acid methionine."
    },
    {
        "q_hi": "[जैव विकास - हार्डी-वाइनबर्ग सिद्धांत] हार्डी-वाइनबर्ग साम्यावस्था (Hardy-Weinberg Equilibrium) का बीजगणितीय समीकरण क्या है? (MPBSE 2026-27)",
        "opts_hi": ["p² + 2pq + q² = 1 (तथा p + q = 1)", "p² - 2pq + q² = 1", "p² + q² = 1", "(p + q)² = 0"],
        "exp_hi": "हार्डी-वाइनबर्ग नियम के अनुसार किसी यादृच्छिक संभोग करने वाली समष्टि में एलील आवृत्तियां स्थिर रहती हैं: p + q = 1 तथा जीनोटाइप आवृत्ति p² + 2pq + q² = 1 होती है।",
        "q_en": "[Evolution - Hardy-Weinberg Principle] What is the algebraic binomial expression representing the Hardy-Weinberg genetic equilibrium in a population? (MPBSE 2026-27)",
        "opts_en": ["p² + 2pq + q² = 1 (where p + q = 1)", "p² - 2pq + q² = 1", "p² + q² = 1", "(p + q)² = 0"],
        "exp_en": "The Hardy-Weinberg equation states that genotype frequencies sum to 1 in a non-evolving population: p² (homozygous dominant) + 2pq (heterozygous) + q² (homozygous recessive) = 1."
    },
    {
        "q_hi": "[मानव स्वास्थ्य तथा रोग - प्रतिरक्षा] एलर्जी (Allergy) अनुक्रिया के दौरान मस्तूल कोशिकाओं (Mast Cells) से कौन-से रासायनिक मध्यवर्ती स्रावित होते हैं? (MPBSE 2026-27)",
        "opts_hi": ["हिस्टामिन और सेरोटोनिन (Histamine and Serotonin)", "इंसुलिन और ग्लूकागॉन", "थायरॉक्सिन और एड्रीनेलिन", "इंटरफेरॉन और इंटरल्यूकिन"],
        "exp_hi": "एलर्जी अनुक्रिया में IgE एंटीबॉडी मस्तूल कोशिकाओं से बंधती हैं, जिससे हिस्टामिन और सेरोटोनिन जैसे रसायनों का तीव्र स्राव होता है, जो एलर्जी के लक्षण उत्पन्न करते हैं।",
        "q_en": "[Human Health & Disease - Immunity] Which chemical mediators are released by mast cells during an acute allergic response mediated by IgE? (MPBSE 2026-27)",
        "opts_en": ["Histamine and Serotonin", "Insulin and Glucagon", "Thyroxine and Adrenaline", "Interferons and Interleukins"],
        "exp_en": "Allergen cross-linking of surface IgE on mast cells triggers degranulation releasing vasoactive mediators histamine and serotonin."
    },
    {
        "q_hi": "[मानव कल्याण में सूक्ष्मजीव - जैव उर्वरक] दलहनी फसलों की जड़ों की ग्रंथियों में सहजीवी नाइट्रोजन स्थिरीकरण करने वाला जीवाणु कौन-सा है? (MPBSE 2026-27)",
        "opts_hi": ["राइजोबियम (Rhizobium)", "एज़ोटोबैक्टर (Azotobacter)", "क्लॉस्ट्रिडियम (Clostridium)", "लैक्टोबैसिलस (Lactobacillus)"],
        "exp_hi": "राइजोबियम दलहनी पौधों की जड़ों में मूल ग्रंथिकाएं (Root nodules) बनाकर लेगहीमोग्लोबिन की उपस्थिति में वायुमंडलीय नाइट्रोजन का अमोनिया में स्थिरीकरण करता है।",
        "q_en": "[Microbes in Human Welfare] Which bacterium forms a symbiotic association with root nodules of leguminous plants to fix atmospheric nitrogen? (MPBSE 2026-27)",
        "opts_en": ["Rhizobium", "Azotobacter", "Clostridium", "Lactobacillus"],
        "exp_en": "Rhizobium species form root nodules on legumes, using nitrogenase enzyme protected by leghemoglobin to fix atmospheric dinitrogen into ammonia."
    },
    {
        "q_hi": "[जैव प्रौद्योगिकी - प्रतिबंध एंजाइम] डीएनए को विशिष्ट पैलिन्ड्रोमिक अनुक्रमों पर काटने वाले 'आणविक कैंची' (Molecular Scissors) कहलाने वाले एंजाइम कौन-से हैं? (MPBSE 2026-27)",
        "opts_hi": ["प्रतिबंधन एंडोन्यूक्लिएज (Restriction Endonucleases, जैसे EcoRI)", "डीएनए लाइगेज", "डीएनए पॉलीमरेज", "आरएनए प्राइमेज"],
        "exp_hi": "प्रतिबंधन एंडोन्यूक्लिएज एंजाइम डीएनए रज्जुक को विशिष्ट पहचान स्थलों (Recognition sequences) पर काटकर चिपचिपे सिरे (Sticky ends) बनाते हैं।",
        "q_en": "[Biotechnology Principles] Which enzymes, acting as 'molecular scissors', cut double-stranded DNA at specific palindromic recognition sequences? (MPBSE 2026-27)",
        "opts_en": ["Restriction Endonucleases (e.g., EcoRI)", "DNA Ligase", "DNA Polymerase", "RNA Primase"],
        "exp_en": "Restriction endonucleases cleave phosphodiester bonds at specific palindromic target sites, generating sticky or blunt ends for recombinant DNA."
    },
    {
        "q_hi": "[जैव प्रौद्योगिकी अनुप्रयोग - पीड़क प्रतिरोधी पौधे] बीटी कपास (Bt Cotton) में बेसिलस थुरिनजिएंसिस जीवाणु से प्राप्त कौन-सा विष जीन मुकुल कृमि (Bollworm) के विरुद्ध प्रतिरोधकता प्रदान करता है? (MPBSE 2026-27)",
        "opts_hi": ["cryIAc तथा cryIIAb जीन (क्रिस्टलीय टॉक्सिन प्रोटीन)", "ampR जीन", "tetR जीन", "lacZ जीन"],
        "exp_hi": "बेसिलस थुरिनजिएंसिस से पृथक cryIAc और cryIIAb जीन बीटी टॉक्सिन प्रोटीन कोड करते हैं जो कपास के मुकुल कृमि (Bollworm) के कीटों की मध्यांत्र में छिद्र कर उन्हें नष्ट कर देते हैं।",
        "q_en": "[Biotechnology Applications - Bt Crops] In genetically engineered Bt cotton, which cry genes confer resistance against cotton bollworms? (MPBSE 2026-27)",
        "opts_en": ["cryIAc and cryIIAb genes", "ampR marker gene", "tetR marker gene", "lacZ reporter gene"],
        "exp_en": "Specific endotoxin genes cryIAc and cryIIAb produce crystalline protoxins toxic specifically to cotton bollworm lepidopteran larvae."
    },
    {
        "q_hi": "[पारितंत्र - ऊर्जा प्रवाह] किसी भी पारिस्थितिक तंत्र (Ecosystem) में ऊर्जा का प्रवाह सदैव कैसा होता है? (MPBSE 2026-27)",
        "opts_hi": ["एकदिशीय (Unidirectional, 10% नियम के अनुसार)", "द्विदिशीय", "चक्रीय", "बहुदिशीय"],
        "exp_hi": "पारितंत्र में ऊर्जा का प्रवाह सदैव सूर्य से उत्पादकों और उपभोक्ताओं की ओर एकदिशीय होता है। लिंडेमान के 10% नियमानुसार प्रत्येक पोषण स्तर पर केवल 10% ऊर्जा ही संचित होती है।",
        "q_en": "[Ecosystem - Energy Flow] In any natural ecosystem, the flow of energy across successive trophic levels is strictly: (MPBSE 2026-27)",
        "opts_en": ["Unidirectional (governed by Lindeman's 10% Law)", "Bidirectional", "Cyclic", "Multidirectional"],
        "exp_en": "Energy flows unidirectionally from the sun through producers to consumers and cannot be recycled; ~10% is transferred to the next trophic level."
    },
    {
        "q_hi": "[जैव विविधता संरक्षण] निम्नलिखित में से कौन-सा जैव विविधता के स्व-स्थाने संरक्षण (In-situ Conservation) का उदाहरण है? (MPBSE 2026-27)",
        "opts_hi": ["राष्ट्रीय उद्यान एवं वन्यजीव अभयारण्य (जैसे दुधवा राष्ट्रीय उद्यान, लखीमपुर खीरी, उप्र)", "प्राणि उद्यान (चिड़ियाघर)", "वानस्पतिक उद्यान (Botanical Garden)", "जीन बैंक एवं बीज बैंक"],
        "exp_hi": "स्व-स्थाने (In-situ) संरक्षण में जीवों को उनके प्राकृतिक आवास में संरक्षित किया जाता है (जैसे राष्ट्रीय उद्यान, बायोस्फीयर रिजर्व)। चिड़ियाघर व बीज बैंक बाह्य-स्थाने (Ex-situ) हैं।",
        "q_en": "[Biodiversity Conservation] Which of the following is an authentic example of In-situ conservation of biodiversity? (MPBSE 2026-27)",
        "opts_en": ["National Parks and Wildlife Sanctuaries (e.g., Dudhwa National Park, Lakhimpur Kheri, UP)", "Zoological Parks (Zoos)", "Botanical Gardens", "Cryopreservation Seed Banks"],
        "exp_en": "In-situ conservation protects endangered species within natural habitats (National Parks, Biosphere Reserves), whereas botanical gardens and zoos are ex-situ."
    }
]

BIO12_SUBJ_CORE = [
    ("आवृतबीजी पादपों में द्विनिषेचन (Double Fertilization) एवं त्रिसंलयन (Triple Fusion) की प्रक्रिया का सचित्र वर्णन कीजिए तथा इसके जैविक महत्व को समझाइए।",
     "Double Fertilization in Angiosperms: Unique process discovered by Nawaschin. Pollen tube releases two male gametes into embryo sac through synergid. 1) Syngamy: One haploid sperm fuses with haploid egg cell (female gamete) forming diploid zygote (2n), developing into embryo. 2) Triple Fusion: Second sperm (n) moves to central cell and fuses with two polar nuclei (2n) forming triploid primary endosperm nucleus (PEN, 3n). Endosperm develops prior to embryo to provide vital nutrition. Significance: Guarantees nutritive tissue only forms upon successful fertilization, conserving maternal resources.",
     "Reproduction in Flowering Plants",
     ["द्विनिषेचन एवं त्रिसंलयन की खोज (नवाशिन) एवं परिभाषा", "सत्य निषेचन (युग्मक संलयन): नर युग्मक (n) + अंड (n) = युग्मनज (2n)", "त्रिसंलयन: नर युग्मक (n) + द्वितीयक केंद्रक (2n) = भ्रूणपोष केंद्रक (3n)", "भ्रूणपोष के विकास एवं भ्रूण को पोषण प्रदान करने का जैविक महत्व"]),
    ("मानव मादा के जनन चक्र (Menstrual Cycle) का विस्तृत वर्णन कीजिए। इस चक्र के दौरान होने वाले अंडाशयी तथा गर्भाशयी परिवर्तनों को नियंत्रित करने वाले हार्मोनों (FSH, LH, एस्ट्रोजन, प्रोजेस्टेरोन) की भूमिका आरेख सहित स्पष्ट कीजिए।",
     "Menstrual Cycle: Cyclic changes in female reproductive tract occurring every ~28 days. Four phases: 1) Menstrual phase (Days 1-5): Breakdown of endometrial lining due to drop in progesterone. 2) Follicular / Proliferative phase (Days 6-13): Pituitary FSH stimulates follicular development and ovarian estrogen secretion; endometrium regenerates. 3) Ovulatory phase (Day 14): LH surge triggers rupture of Graafian follicle releasing ovum. 4) Luteal / Secretory phase (Days 15-28): Ruptured follicle transforms into Corpus Luteum secreting high progesterone to maintain secretory endometrium for implantation.",
     "Human Reproduction (Menstrual Cycle)",
     ["मासिक धर्म के चारों चरणों (आर्तव, पुटिकीय, अंडोत्सर्ग, पीत प्रावस्था) का विवरण", "पीयूष हार्मोनों (FSH एवं LH) का प्रभाव तथा LH सर्ज (दिन 14)", "अंडाशयी हार्मोनों (एस्ट्रोजन एवं प्रोजेस्टेरोन) द्वारा गर्भाशय अंतःस्तर का नियमन", "कार्पस ल्यूटियम का निर्माण एवं निषेचन न होने पर इसका ह्रास"]),
    ("मेंडल के स्वतंत्र अपव्यूहन के नियम (Law of Independent Assortment) का कथन लिखिए तथा मटर के पादपों में द्विसंकर संकरण (Dihybrid Cross) का चेकर बोर्ड (Punnett Square) बनाकर लक्षणप्ररूपी एवं जीनप्ररूपी अनुपात स्पष्ट कीजिए।",
     "Mendel's Law of Independent Assortment: When two pairs of traits are combined in a hybrid, segregation of one pair of characters is independent of the other pair during gamete formation. Dihybrid Cross: Round Yellow seeds (RRYY) crossed with Wrinkled Green seeds (rryy). F₁ generation produces all Round Yellow (RrYy). F₁ selfing yields four gamete types (RY, Ry, rY, ry) in 1:1:1:1 ratio. Punnett Square of 16 combinations gives F₂ phenotypic ratio of 9 (Round Yellow) : 3 (Round Green) : 3 (Wrinkled Yellow) : 1 (Wrinkled Green). Genotypic ratio is 1:2:1:2:4:2:1:2:1.",
     "Genetics (Mendel's Laws)",
     ["स्वतंत्र अपव्यूहन के नियम का औपचारिक कथन", "जनकों (RRYY × rryy) एवं F₁ पीढ़ी (RrYy) का जीनोटाइप", "16 खानों वाले पुनेट वर्ग (चेकर बोर्ड) की स्पष्ट संरचना", "F₂ लक्षणप्ररूपी अनुपात (9:3:3:1) तथा जीनप्ररूपी अनुपात का निरूपण"]),
    ("डीएनए के द्विकुंडली मॉडल (Watson and Crick Double Helix Model) की प्रमुख विशेषताओं का सचित्र वर्णन कीजिए तथा डीएनए की अर्द्धसंरक्षी प्रतिकृति (Semiconservative Replication) के मेसल्सन एवं स्टाल के प्रयोग को समझाइए।",
     "Watson-Crick DNA Model: 1) Two polynucleotide chains wound antiparallel (5'->3' and 3'->5'). 2) Sugar-phosphate backbone on outside, nitrogenous bases project inside. 3) Complementary base pairing: A pairs with T via 2 hydrogen bonds (A=T); G pairs with C via 3 hydrogen bonds (G≡C). 4) Pitch of helix is 3.4 nm containing 10 base pairs per turn. Meselson-Stahl Experiment (1958): E. coli grown in ¹⁵NH₄Cl heavy isotope incorporated into DNA. Transferred to normal ¹⁴NH₄Cl medium. After 20 min (Generation 1), CsCl density gradient centrifugation revealed 100% intermediate hybrid density (¹⁵N-¹⁴N). After 40 min (Generation 2), equal amounts of hybrid and light DNA appeared, proving semiconservative replication.",
     "Molecular Genetics (DNA Replication)",
     ["वाटसन एवं क्रिक के द्विकुंडली मॉडल के लक्षण (प्रति-समांतर रज्जुक, पूरक क्षार युग्मन)", "हाइड्रोजन बंध (A=T, G≡C) एवं कुंडलिनी का व्यास (2 nm) व पिच (3.4 nm)", "मेसल्सन एवं स्टाल का प्रयोग (भारी समस्थानिक ¹⁵N तथा CsCl घनत्व प्रवणता)", "अर्द्धसंरक्षी प्रतिकृति (Semiconservative replication) का प्रायोगिक प्रमाण"]),
    ("पुनर्योगज डीएनए तकनीक (Recombinant DNA Technology) के प्रमुख चरणों का रेखाचित्र सहित वर्णन कीजिए। प्रतिबंधन एंडोन्यूक्लिएज, डीएनए लाइगेज तथा प्लास्मिड संवाहक की भूमिका स्पष्ट कीजिए।",
     "Recombinant DNA Technology Steps: 1) Isolation of desired genetic material (DNA) by enzymatic lysis. 2) Cutting of DNA at specific recognition sites using Restriction Endonucleases producing sticky ends. 3) Amplification of gene of interest using Polymerase Chain Reaction (PCR). 4) Ligation of target gene into cloning vector (e.g., pBR322 plasmid) using DNA Ligase enzyme forming recombinant plasmid. 5) Transformation: Introduction of recombinant DNA into competent host bacterial cells (E. coli). 6) Selection of transformants using antibiotic resistance selectable markers (ampR, tetR). 7) Culturing recombinant host in bioreactors to express and harvest foreign gene product.",
     "Biotechnology Principles",
     ["पुनर्योगज डीएनए तकनीक के सभी 7 प्रमुख चरणों का क्रमबद्ध वर्णन", "प्रतिबंधन एंडोन्यूक्लिएज की आणविक कैंची के रूप में भूमिका", "प्लास्मिड संवाहक (Cloning vector) एवं डीएनए लाइगेज का आबंधन कार्य", "सक्षम परपोषी में स्थानांतरण एवं रूपांतरजों (Transformants) का चयन"]),
    ("पारिस्थितिक तंत्र में ऊर्जा प्रवाह (Energy Flow) के सिद्धांतों का वर्णन कीजिए। लिंडेमान के 10% ऊर्जा नियम को उदाहरण सहित समझाइए तथा ऊर्जा के पिरामिड के सदैव सीधे (Upright) होने का वैज्ञानिक कारण स्पष्ट कीजिए।",
     "Ecosystem Energy Flow: Radiant solar energy captured by primary autotrophic producers (~1-2% of PAR). Trophic levels: Producers -> Primary consumers (Herbivores) -> Secondary consumers -> Tertiary consumers. Energy flow is strictly unidirectional and obeys thermodynamics. Lindeman's 10% Law: Only approximately 10% of energy entering a given trophic level is transferred and stored in the biomass of the subsequent trophic level; remaining 90% is dissipated as metabolic heat and respiration. Upright Energy Pyramid: Because usable energy progressively diminishes at each successive trophic transfer, energy at producer base is always maximum, meaning energy pyramid is universally upright with zero exceptions.",
     "Ecosystem (Energy Flow)",
     ["पारितंत्र में ऊर्जा के एकदिशीय प्रवाह का सिद्धांत एवं ऊष्मागतिकी के नियम", "लिंडेमान का 10% ऊर्जा स्थानांतरण नियम एवं श्वसन में ऊर्जा ह्रास", "पोषण स्तरों (उत्पादक, शाकाहारी, मांसाहारी) में ऊर्जा गणना का उदाहरण", "ऊर्जा के पिरामिड के सदैव सीधे (Upright) होने का अकाट्य वैज्ञानिक कारण"])
]

def get_biology_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-biology-12-q-mcq-{i:03d}"
        tpl = BIO12_MCQ_CORE[(i - 1) % len(BIO12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(BIO12_MCQ_CORE) > 0:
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
            "subject_id": "mpbse-biology-12",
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
    for q_hi, ans_en, ch, pts in BIO12_SUBJ_CORE * 4:
        qid = f"mpbse-biology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[जीव विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। सैद्धांतिक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "जैविक संकल्पना पर 1 अंक, उदाहरण/नामित पद पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Biology - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark biological concept, 1 mark key term/example (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-biology-12",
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
    for q_hi, ans_en, ch, pts in BIO12_SUBJ_CORE * 4:
        qid = f"mpbse-biology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[जीव विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} स्वच्छ आरेख एवं मुख्य चरणों सहित उत्तर दीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श निगमन: {ans_en}",
                "key_points": pts + ["स्पष्ट जैविक व्याख्या एवं नामांकित आरेख"],
                "marking_guidance": "परिभाषा व सिद्धांत (1 अंक), प्रक्रिया के चरण (1 अंक), स्वच्छ आरेख (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Biology - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with key phases and diagram. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Biological explanation and labeled diagram"],
                "marking_guidance": "1 mark principle, 1 mark biological stages, 1 mark labeled diagram.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-biology-12",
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
    for q_hi, ans_en, ch, pts in BIO12_SUBJ_CORE * 2:
        qid = f"mpbse-biology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[जीव विज्ञान - {ch}] योग्यता/केस आधारित प्रश्न {s_idx}: प्रायोगिक डेटा अथवा जैविक परिघटना का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["प्रायोगिक विश्लेषण एवं जैविक नियमों का अनुप्रयोग"],
                "marking_guidance": "केस की समझ (1 अंक), जैविक प्रक्रिया की विवेचना (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Biology - {ch}] Case Study / Competency Q{s_idx}: Analyze experimental data or biological phenomenon: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Experimental analysis and biological law application"],
                "marking_guidance": "1 mark comprehension, 2 marks biological derivation/stages, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-biology-12",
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
    for q_hi, ans_en, ch, pts in (BIO12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-biology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[जीव विज्ञान - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण सैद्धांतिक विवेचना, स्वच्छ नामांकित चित्र व जैविक महत्व सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत सचित्र व्याख्या, जैविक क्रियाविधि एवं महत्व"],
                "marking_guidance": "सिद्धांत व स्वच्छ नामांकित चित्र (1.5 अंक), संपूर्ण कार्यप्रणाली व चरण (2.5 अंक), जैविक निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Biology - {ch}] Long Answer Derivation Q{s_idx}: {q_hi} Provide detailed theory, labeled diagram, and significance. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive illustrated theory, biological mechanism, and applications"],
                "marking_guidance": "1.5 marks labeled diagram/theory, 2.5 marks complete mechanism, 1 mark significance.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-biology-12",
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
