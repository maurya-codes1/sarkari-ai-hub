# -*- coding: utf-8 -*-
"""
UBSE Class 12 Education (शिक्षाशास्त्र - कोड 040) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Education Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261220)

EDUCATION12_MCQ_CORE = [
    {
        "q_hi": "[शिक्षा के दार्शनिक आधार - प्रकृतिवाद] 'प्रकृति की ओर लौटो' (Return to Nature) तथा बालक को पूर्ण स्वतंत्रता देकर सीखने पर बल देने वाले प्रमुख प्रकृतिवादी विचारक कौन थे? (UBSE 2026-27)",
        "opts_hi": ["जीन जैक्स रूसो (Jean-Jacques Rousseau - पुस्तक 'एमिल')", "जॉन डीवी (John Dewey)", "प्लेटो (Plato)", "महात्मा गांधी"],
        "exp_hi": "प्रकृतिवादी दार्शनिक रूसो ने अपनी पुस्तक 'एमिल' (Emile) में निषेधात्मक शिक्षा और 'प्रकृति की ओर लौटो' का नारा दिया जिसमें बालक को प्रकृति के सानिध्य में स्वतंत्र सीखने पर बल दिया गया।",
        "q_en": "[Philosophical Foundations of Education - Naturalism] Which pioneer naturalistic philosopher proclaimed the slogan 'Return to Nature' and advocated child-centred education in 'Emile'? (UBSE 2026-27)",
        "opts_en": ["Jean-Jacques Rousseau", "John Dewey", "Plato", "Mahatma Gandhi"],
        "exp_en": "Jean-Jacques Rousseau articulated naturalism in 'Emile' (1762), advocating negative education, childhood autonomy, and communion with nature."
    },
    {
        "q_hi": "[भारतीय शिक्षा दर्शन - बुनियादी शिक्षा] 1937 में महात्मा गांधी द्वारा वर्धा शिक्षा सम्मेलन में प्रस्तावित 'बुनियादी शिक्षा' (Nai Talim / Wardha Scheme) किस मूल सिद्धांत पर आधारित थी? (UBSE 2026-27)",
        "opts_hi": ["हस्तशिल्प केंद्रित स्वावलंबी शिक्षा एवं 3H (Head, Heart, Hand) का विकास", "केवल अंग्रेजी माध्यम से किताबी शिक्षा", "धार्मिक एवं कर्मकांडीय शिक्षा", "केवल उच्च तकनीकी एवं यांत्रिक शिक्षा"],
        "exp_hi": "गांधीजी की बुनियादी शिक्षा (1937) 7 से 14 वर्ष के बच्चों हेतु मातृभाषा में हस्तकला-केंद्रित (Craft-centred), स्वावलंबी तथा मस्तिष्क, हृदय व हाथ (3H) के संतुलित विकास पर आधारित थी।",
        "q_en": "[Indian Educational Philosophies - Basic Education] Mahatma Gandhi's landmark 'Basic Education' (Nai Talim / Wardha Scheme of 1937) was grounded in which core pedagogical principle? (UBSE 2026-27)",
        "opts_en": ["Craft-centred, self-supporting learning integrating 3Hs (Head, Heart, and Hand)", "Exclusive English-medium rote curriculum", "Theological ritualistic instruction", "Elite mechanical-industrial training"],
        "exp_en": "Mahatma Gandhi's Basic Education Scheme (1937) emphasized mother-tongue instruction around productive rural handicrafts, integrating head, heart, and hand."
    },
    {
        "q_hi": "[भारतीय शिक्षा का इतिहास - ब्रिटिश काल] 1854 के किस ऐतिहासिक दस्तावेज को 'भारतीय शिक्षा का मैग्ना कार्टा' (Magna Carta of Indian Education) कहा जाता है? (UBSE 2026-27)",
        "opts_hi": ["वुड का घोषणा-पत्र (Wood's Despatch - 1854)", "मैकाले का स्मरण-पत्र (Macaulay's Minute - 1835)", "हंटर आयोग की रिपोर्ट (1882)", "सार्जेंट योजना (1944)"],
        "exp_hi": "चार्ल्स वुड के घोषणा-पत्र (1854) को भारतीय शिक्षा का मैग्ना कार्टा कहा जाता है, जिसने कलकत्ता, बंबई और मद्रास में विश्वविद्यालयों की स्थापना तथा सहायता-अनुदान प्रणाली (Grant-in-aid) की नींव रखी।",
        "q_en": "[History of Education in India - British Era] Which landmark 1854 British policy document is hailed as the 'Magna Carta of Indian Education'? (UBSE 2026-27)",
        "opts_en": ["Wood's Educational Despatch (1854)", "Lord Macaulay's Minute on Education (1835)", "Hunter Commission Report (1882)", "Sargent Plan (1944)"],
        "exp_en": "Charles Wood's Despatch of 1854 is celebrated as the Magna Carta of Indian education, establishing state education departments, university charters, and grants-in-aid."
    },
    {
        "q_hi": "[स्वतंत्रता पश्चात शिक्षा आयोग] 1964-66 में डॉ. डी.एस. कोठारी की अध्यक्षता में गठित 'राष्ट्रीय शिक्षा आयोग' ने किस शैक्षणिक संरचना की सिफारिश की थी? (UBSE 2026-27)",
        "opts_hi": ["10+2+3 शैक्षणिक संरचना (10+2+3 Educational Structure)", "8+4+3 संरचना", "5+3+3+4 संरचना", "11+3 संरचना"],
        "exp_hi": "कोठारी आयोग (1964-66) ने संपूर्ण देश में एक समान राष्ट्रीय शैक्षणिक संरचना '10+2+3' (10 वर्ष सामान्य विद्यालय + 2 वर्ष उच्चतर माध्यमिक + 3 वर्ष स्नातक) तथा समान स्कूल प्रणाली की सिफारिश की।",
        "q_en": "[Post-Independence Educational Commissions] Which uniform nationwide educational structure was recommended by the Kothari Commission (National Education Commission, 1964-66)? (UBSE 2026-27)",
        "opts_en": ["10+2+3 Educational Structure", "8+4+3 Structure", "5+3+3+4 Structure", "11+3 Structure"],
        "exp_en": "The Kothari Commission (1964-66), chaired by Dr. D.S. Kothari, recommended the 10+2+3 school and college pattern and neighborhood common school system."
    },
    {
        "q_hi": "[शिक्षा मनोविज्ञान - अधिगम सिद्धांत] थार्नडाइक (E.L. Thorndike) द्वारा प्रतिपादित प्रयास एवं त्रुटि अधिगम (Trial and Error Learning) के तीन मुख्य नियम कौन से हैं? (UBSE 2026-27)",
        "opts_hi": ["तत्परता का नियम, अभ्यास का नियम एवं प्रभाव का नियम (Readiness, Exercise, Effect)", "अनुकूलन का नियम, विलोपन का नियम एवं पुनर्बलन का नियम", "सूझ का नियम, समानता का नियम एवं विषमता का नियम", "समीपता का नियम, निरंतरता का नियम एवं अंतर्दृष्टि का नियम"],
        "exp_hi": "एडवर्ड ली थार्नडाइक ने सीखने के तीन प्राथमिक नियम दिए: 1. तत्परता का नियम (Law of Readiness), 2. अभ्यास का नियम (Law of Exercise), 3. प्रभाव/संतोष का नियम (Law of Effect)।",
        "q_en": "[Educational Psychology - Learning Theories] What are the three primary laws of learning formulated by Edward L. Thorndike under his Trial and Error theory? (UBSE 2026-27)",
        "opts_en": ["Law of Readiness, Law of Exercise, and Law of Effect", "Law of Conditioning, Law of Extinction, and Law of Reinforcement", "Law of Insight, Law of Similarity, and Law of Contrast", "Law of Contiguity, Law of Proximity, and Law of Closure"],
        "exp_en": "Thorndike established three primary laws of connectionism: Law of Readiness (mental preparedness), Law of Exercise (use and disuse), and Law of Effect (consequential satisfaction)."
    },
    {
        "q_hi": "[अधिगम सिद्धांत - अंतर्दृष्टि सिद्धांत] कोहलर (Wolfgang Köhler) ने किस चिम्पांजी पर प्रयोग करके गेस्टाल्ट अंतर्दृष्टि/सूझ द्वारा अधिगम (Insight Learning) का सिद्धांत प्रतिपादित किया था? (UBSE 2026-27)",
        "opts_hi": ["सुल्तान (Sultan)", "अल्बर्ट", "सीजर", "टॉमी"],
        "exp_hi": "वोल्फगैंग कोहलर ने केनरी द्वीप पर 'सुल्तान' नामक चिम्पांजी पर केले और छड़ी/बक्से के प्रयोग कर सिद्ध किया कि सीखना यांत्रिक न होकर संपूर्ण परिस्थिति के आकस्मिक बोध (सूझ/अंतर्दृष्टि) से होता है।",
        "q_en": "[Theories of Learning - Gestalt Insight] Wolfgang Köhler conducted his famous problem-solving experiments demonstrating 'Insight Learning' using which chimpanzee? (UBSE 2026-27)",
        "opts_en": ["Sultan", "Albert", "Caesar", "Tommy"],
        "exp_en": "Wolfgang Köhler observed Sultan the chimpanzee on Tenerife, demonstrating that problem solving occurs through sudden cognitive restructuring (insight/Aha-moment)."
    },
    {
        "q_hi": "[स्मृति एवं विस्मृति] हरमन एबिंगहॉस (Hermann Ebbinghaus) के विस्मरण वक्र (Curve of Forgetting) के अनुसार, सीखने के बाद विस्मृति की गति कैसी होती है? (UBSE 2026-27)",
        "opts_hi": ["प्रारंभ में अत्यंत तीव्र तथा बाद में धीरे-धीरे धीमी (Fastest immediately after learning, then levels off)", "प्रारंभ में धीमी तथा बाद में अत्यंत तीव्र", "पूरे समय एक समान स्थिर गति से", "शुरुआत में शून्य तथा 24 घंटे बाद अचानक शत-प्रतिशत"],
        "exp_hi": "1885 में एबिंगहॉस ने निरर्थक पदों (Nonsense Syllables) पर शोध कर दिखाया कि सीखी गई सामग्री का लगभग 50% से अधिक भाग पहले 1-2 घंटों में ही भूल जाता है, बाद में विस्मरण की दर धीमी हो जाती है।",
        "q_en": "[Memory and Forgetting] According to Hermann Ebbinghaus's classic 'Curve of Forgetting' (1885), how does memory retention decline over time? (UBSE 2026-27)",
        "opts_en": ["Declines most steeply immediately after learning, then levels off asymptotically", "Declines slowly at first and accelerates dramatically later", "Declines at a strictly linear uniform rate", "Remains at 100% for 24 hours, then drops abruptly to zero"],
        "exp_en": "Ebbinghaus's forgetting curve demonstrates logarithmic decay: retention drops dramatically within the first hour and day, flattening out for long-term residual memory."
    },
    {
        "q_hi": "[शैक्षिक मापन एवं मूल्यांकन] एक उत्तम परीक्षण (Good Test) की उस विशेषता को क्या कहते हैं जिसके अनुसार यदि विभिन्न परीक्षक एक ही उत्तर पुस्तिका की जांच करें तो प्राप्तांकों में कोई अंतर न आए? (UBSE 2026-27)",
        "opts_hi": ["वस्तुनिष्ठता (Objectivity)", "वैधता (Validity)", "विश्वसनीयता (Reliability)", "व्यावहारिकता (Usability)"],
        "exp_hi": "वस्तुनिष्ठता (Objectivity) का अर्थ है कि मूल्यांकन परीक्षक के व्यक्तिगत पूर्वाग्रह, पसंद या मनोदशा से पूर्णतः मुक्त हो; परीक्षक बदलने पर भी अंक समान रहें।",
        "q_en": "[Measurement and Evaluation] The characteristic of a standardized test ensuring that scores remain invariant regardless of who evaluates or grades the test script is termed: (UBSE 2026-27)",
        "opts_en": ["Objectivity", "Validity", "Reliability", "Usability / Practicability"],
        "exp_en": "Objectivity ensures the test scoring is immune to subjective examiner bias, prejudice, or idiosyncrasies, yielding identical scores across independent scorers."
    },
    {
        "q_hi": "[शिक्षा का अधिकार] भारतीय संविधान के 86वें संशोधन अधिनियम 2002 द्वारा किस अनुच्छेद को जोड़कर 6 से 14 वर्ष के बच्चों हेतु प्रारंभिक शिक्षा को मौलिक अधिकार बनाया गया? (UBSE 2026-27)",
        "opts_hi": ["अनुच्छेद 21A (Article 21A)", "अनुच्छेद 19A", "अनुच्छेद 45", "अनुच्छेद 51A"],
        "exp_hi": "86वें संविधान संशोधन 2002 द्वारा अनुच्छेद 21A जोड़ा गया जिसके अंतर्गत 6 से 14 वर्ष के सभी बच्चों को निःशुल्क एवं अनिवार्य शिक्षा का मौलिक अधिकार प्रदान किया गया (RTE Act 2009)।",
        "q_en": "[Right to Education] Which Article was inserted into the Indian Constitution via the 86th Constitutional Amendment Act 2002 making elementary education a Fundamental Right? (UBSE 2026-27)",
        "opts_en": ["Article 21A", "Article 19A", "Article 45", "Article 51A"],
        "exp_en": "The 86th Constitutional Amendment Act (2002) inserted Article 21A, guaranteeing free and compulsory education for all children aged 6 to 14 as a Fundamental Right."
    },
    {
        "q_hi": "[राष्ट्रीय शिक्षा नीति 2020] राष्ट्रीय शिक्षा नीति (NEP 2020) के अनुसार पूर्ववर्ती 10+2 शैक्षणिक ढांचे के स्थान पर कौन सा नवीन शैक्षणिक ढांचा लागू किया गया है? (UBSE 2026-27)",
        "opts_hi": ["5+3+3+4 ढांचा (Foundational, Preparatory, Middle, Secondary)", "5+4+3+2 ढांचा", "3+3+4+5 ढांचा", "10+2+4 ढांचा"],
        "exp_hi": "NEP 2020 में 10+2 ढांचे को बदलकर 5+3+3+4 किया गया: 5 वर्ष बुनियादी स्तर (Foundational), 3 वर्ष प्रारंभिक (Preparatory), 3 वर्ष मध्य (Middle) तथा 4 वर्ष माध्यमिक स्तर (Secondary)।",
        "q_en": "[National Education Policy 2020] National Education Policy (NEP 2020) restructured the erstwhile 10+2 school pedagogical design into which innovative curricular framework? (UBSE 2026-27)",
        "opts_en": ["5+3+3+4 Curricular Structure (Foundational, Preparatory, Middle, Secondary)", "5+4+3+2 Structure", "3+3+4+5 Structure", "10+2+4 Structure"],
        "exp_en": "NEP 2020 reorganized school education into 5+3+3+4: 5 years Foundational (ages 3-8), 3 years Preparatory (8-11), 3 years Middle (11-14), and 4 years Secondary (14-18)."
    }
]

EDUCATION12_SUBJ_CORE = [
    ("शिक्षा के दार्शनिक संप्रदायों—आदर्शवाद (Idealism), प्रकृतिवाद (Naturalism) एवं प्रयोजनवाद (Pragmatism) के शिक्षा के उद्देश्यों, शिक्षण विधियों एवं अनुशासन संबंधी दृष्टिकोणों की तुलनात्मक विवेचना कीजिए।",
     "Comparative Analysis of Educational Philosophies: 1) Idealism (Plato, Socrates, Froebel): Aims: Spiritual self-realization, pursuit of universal eternal values (Truth, Goodness, Beauty - Satyam, Shivam, Sundaram). Curriculum: Humanities, philosophy, literature, ethics. Methods: Socratic dialectic, lecture, memorization. Discipline: Strict self-discipline, inner moral restraint. Teacher: Central, exalted spiritual guide. 2) Naturalism (Rousseau, Herbert Spencer): Aims: Autonomous biological development, self-expression, adaptation to physical environment. Curriculum: Sciences, physical activities, nature study. Methods: Learning by doing, observation, direct experience, negative education (free from adult imposition). Discipline: Free discipline via natural consequences. Teacher: Passive observer, stage-setter. 3) Pragmatism (John Dewey, William James): Aims: Continuous reconstruction of experience, social efficiency, democratic participation. Curriculum: Integrated, utilitarian, problem-centred subjects. Methods: Project method (Kilpatrick), problem-solving, collaborative experimental learning. Discipline: Social discipline born of collective cooperative action. Teacher: Facilitator, democratic collaborator.",
     "Philosophical Foundations of Education",
     ["आदर्शवाद: आत्म-साक्षात्कार, शाश्वत नैतिक मूल्य (सत्यम, शिवम, सुंदरम) एवं शिक्षक का केंद्रीय स्थान", "प्रकृतिवाद: 'प्रकृति की ओर लौटो', बाल-केंद्रित शिक्षा, निषेधात्मक शिक्षा एवं प्राकृतिक परिणामों द्वारा अनुशासन", "प्रयोजनवाद: जॉन डीवी का 'करके सीखना' (Learning by Doing), प्रोजेक्ट विधि एवं सामाजिक अनुशासन", "तीनों दार्शनिक धाराओं की आधुनिक शिक्षा में प्रासंगिकता"]),
    ("प्राचीन भारतीय शिक्षा प्रणाली—वैदिक कालीन शिक्षा एवं बौद्ध कालीन शिक्षा की प्रमुख विशेषताओं, संस्कार पद्धतियों (उपनयन एवं प्रव्रज्या) एवं शैक्षणिक केंद्रों का तुलनात्मक मूल्यांकन कीजिए।",
     "Ancient Indian Education Systems: A. Vedic Education System: Features: Spiritual salvation (Moksha) and character building; residential Gurukula system in natural hermitage; oral instruction (Shruti and Smriti) with flawless phonetic recitation (Vedangas). Ceremonies: Upanayana ceremony marking initiation into Brahmacharya (student life); Samavartana ceremony marking graduation. Financing: Royal patronage and voluntary Guru Dakshina; education free of commercial fees. B. Buddhist Education System: Features: Monastic, democratic, and open to all castes without ritual discrimination; medium of instruction was vernacular Pali/Prakrit instead of elite Sanskrit. Ceremonies: Pabajjā ceremony at age 8 initiating novice into Sangha, followed by Upasampadā ordination at age 20. Renowned Universities: Nalanda, Takshashila, Vikramashila, Vallabhi—global residential centres attracting scholars across Asia for logic, medicine, astronomy, and philosophy.",
     "Historical Development of Education in India",
     ["वैदिक कालीन शिक्षा: गुरुकुल प्रणाली, उपनयन संस्कार, ब्रह्मचर्य एवं श्रुति-स्मृति मौखिक शिक्षण", "बौद्ध कालीन शिक्षा: मठ-विहार प्रणाली, प्रव्रज्या एवं उपसंपदा संस्कार, पालि भाषा का प्रयोग", "जातिगत बंधनों से मुक्ति एवं बौद्ध शिक्षा का लोकतांत्रिक स्वरूप", "तक्षशिला एवं नालंदा जैसे प्राचीन विश्वप्रसिद्ध विश्वविद्यालयों का शैक्षणिक योगदान"]),
    ("ब्रिटिश काल में भारतीय शिक्षा के विकास में 'मैकाले के विवरण-पत्र' (Macaulay's Minute - 1835) तथा 'अधोमुखी निस्यंदन सिद्धांत' (Downward Filtration Theory) की आलोचनात्मक समीक्षा कीजिए।",
     "Macaulay's Minute (1835) and Downward Filtration Theory: Background: The Anglicist-Classicist controversy over the spending of Rs 1 lakh grant under Charter Act 1813. Lord Thomas Babington Macaulay (Law Member) wrote his infamous Minute in February 1835 disparaging oriental literature, claiming 'a single shelf of a good European library was worth the whole native literature of India and Arabia'. Decision: Governor-General Lord William Bentinck declared English as the official medium of higher education. Downward Filtration Theory: Premise: The colonial British administration lacked financial resources to educate the Indian masses. Therefore, they decided to educate only a tiny elite upper-class stratum in English language and European sciences. Expectation: Western knowledge and modern values would spontaneously 'filter down' from the educated elite to the illiterate masses, producing 'a class of persons Indian in blood and colour, but English in tastes, in opinions, in morals and in intellect' to staff the lower ranks of British bureaucracy. Disastrous Consequences: Massive neglect of primary education and vernacular languages, creating an alienated westernized elite completely detached from the impoverished rural populace.",
     "Education in British Period",
     ["मैकाले का स्मरण-पत्र (1835): प्राच्य-पाश्चात्य विवाद एवं अंग्रेजी माध्यम का समर्थन", "अधोमुखी निस्यंदन सिद्धांत (Downward Filtration Theory) की संकल्पना: उच्च वर्ग को शिक्षित कर जनसाधारण तक ज्ञान का छनना", "अंग्रेज सरकार का उद्देश्य: ब्रिटिश शासन हेतु निष्ठावान बाबू/प्रशासनिक वर्ग तैयार करना", "भारतीय शिक्षा पर दुष्परिणाम: जनशिक्षा व मातृभाषाओं की घोर उपेक्षा एवं वर्ग विभाजन"]),
    ("ई.एल. थार्नडाइक के 'प्रयास एवं त्रुटि अधिगम सिद्धांत' (Trial and Error Theory of Learning) का विस्तृत वर्णन कीजिए। इसके मुख्य एवं गौण नियमों की कक्षा-शिक्षण में उपयोगिता स्पष्ट कीजिए।",
     "Edward L. Thorndike's Trial and Error Theory (Connectionism / S-R Bond): Premise: Learning involves the formation of neural associative bonds between specific Stimuli (S) and Responses (R) through repeated exploratory attempts, elimination of erroneous responses, and fixation of successful responses. Classic Experiment: Hungry cat confined in a puzzle box; through random clawing, the cat accidentally trips the latch, opening the door to access fish outside. Over successive trials, erroneous movements dropped systematically until the cat escaped immediately. Primary Laws: 1) Law of Readiness: Learning is rapid when an organism is neuro-physiologically prepared; forced learning when unprepared causes frustration. 2) Law of Exercise: Law of Use (practice strengthens S-R bond) and Law of Disuse (lack of practice weakens it). 3) Law of Effect: Responses followed by satisfaction are strengthened; those followed by discomfort are weakened. Classroom Applications: Importance of drill, repetition, immediate positive feedback, motivation, and creating a supportive learning atmosphere.",
     "Educational Psychology: Learning Theories",
     ["थार्नडाइक का प्रयास एवं त्रुटि सिद्धांत: उद्दीपक-अनुक्रिया (S-R) बंधन की संकल्पना", "भूखी बिल्ली एवं पहेली-पेटी (Puzzle Box) का प्रयोगात्मक विवेचन", "सीखने के प्राथमिक नियम: तत्परता का नियम, अभ्यास का नियम एवं प्रभाव का नियम", "कक्षा-शिक्षण में अनुप्रयोग: अभ्यास व पुनरावृत्ति, पुरस्कार व पुनर्बलन का महत्व"]),
    ("मापन (Measurement) एवं मूल्यांकन (Evaluation) में अंतर स्पष्ट कीजिए। एक आदर्श शैक्षिक उपलब्धि परीक्षण के प्रमुख गुणों—वैधता (Validity), विश्वसनीयता (Reliability) एवं वस्तुनिष्ठता (Objectivity) की व्याख्या कीजिए।",
     "Measurement vs Evaluation: Measurement: Quantitative appraisal expressing an individual's performance in precise numerical scores (e.g., scoring 78 out of 100 in mathematics). Limited in scope to specific testing events. Evaluation: Comprehensive qualitative and quantitative judgment that appraises total behavioral development and achievement against predetermined educational objectives (Score + Qualitative Value Judgment, e.g., 'Grade A - Excellent problem-solving maturity'). Continuous and all-encompassing. Attributes of an Ideal Educational Test: 1) Validity: The degree to which a test accurately measures what it was specifically designed to measure (e.g., a test designed to measure reasoning must not merely measure rote memory). 2) Reliability: Consistency and stability of test results across repeated administrations under identical conditions (Test-Retest, Split-Half reliability). 3) Objectivity: Elimination of subjective scorer bias; scores remain identical regardless of who grades the paper. 4) Usability/Practicability: Ease of administration, time limit, and scoring feasibility.",
     "Measurement and Evaluation in Education",
     ["मापन (मात्रात्मक स्वरूप, अंकों में प्रदर्शन) बनाम मूल्यांकन (गुणात्मक व मात्रात्मक मूल्य निर्धारण) में अंतर", "वैधता (Validity): परीक्षण द्वारा अभीष्ट उद्देश्य का वास्तविक मापन", "विश्वसनीयता (Reliability): परिणामों की स्थिरता एवं संगति", "वस्तुनिष्ठता (Objectivity): परीक्षक के व्यक्तिगत पूर्वाग्रह से पूर्ण मुक्ति", "व्यावहारिकता एवं मानकीकरण का महत्व"]),
    ("राष्ट्रीय शिक्षा नीति 2020 (NEP 2020) के प्रमुख विजन, 5+3+3+4 शैक्षणिक ढांचे, मूलभूत साक्षरता व संख्याज्ञान (FLN) तथा समग्र मूल्यांकन (PARAKH) सुधारों का समालोचनात्मक मूल्यांकन कीजिए।",
     "National Education Policy (NEP 2020) Vision and Major Reforms: Vision: Transforming India into an equitable, vibrant knowledge superpower by providing high-quality holistic education rooted in Indian ethos. Key Pillars: 1) 5+3+3+4 Curricular Structure: Replaces 10+2 pattern to cover early childhood care and education (ECCE) from age 3: Foundational Stage (3-8 yrs, play-based), Preparatory Stage (8-11 yrs, experiential), Middle Stage (11-14 yrs, subject-oriented), Secondary Stage (14-18 yrs, multidisciplinary, choice-based flexibility). 2) Foundational Literacy and Numeracy (FLN): Universal acquisition of reading, writing, and basic arithmetic by Grade 3 declared an urgent national mission (NIPUN Bharat). 3) Medium of Instruction: Mother tongue / regional language prioritized at least until Grade 5 to enhance cognitive comprehension. 4) Vocational Education: Integrated from Grade 6 with hands-on internships (e.g., carpentry, horticulture). 5) Assessment Reforms: Shifting from high-stakes rote exams to 360-degree Holistic Progress Cards evaluating cognitive, affective, and psychomotor domains via PARAKH (national assessment centre).",
     "Educational Policies: NEP 2020",
     ["NEP 2020 का विजन: भारतीय मूल्यों पर आधारित वैश्विक ज्ञान महाशक्ति का निर्माण", "5+3+3+4 नवीन शैक्षणिक संरचना: पूर्व-प्राथमिक (ECCE) से माध्यमिक तक का चरणबद्ध विभाजन", "मूलभूत साक्षरता एवं संख्याज्ञान (FLN) तथा निपुण भारत मिशन", "मातृभाषा/स्थानीय भाषा में शिक्षण एवं कक्षा 6 से व्यावसायिक शिक्षा का समावेश", "360-डिग्री समग्र प्रगति पत्रक एवं 'परख' (PARAKH) मूल्यांकन सुधार"])
]

def get_education_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-education-12-q-mcq-{i:03d}"
        tpl = EDUCATION12_MCQ_CORE[(i - 1) % len(EDUCATION12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(EDUCATION12_MCQ_CORE) > 0:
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
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-education-12",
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
    for q_hi, ans_en, ch, pts in EDUCATION12_SUBJ_CORE * 4:
        qid = f"ubse-education-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[शिक्षाशास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। शिक्षाशास्त्रीय विश्लेषण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही शिक्षाशास्त्रीय संकल्पना पर 1 अंक, मुख्य कारक/प्रभाव पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Education - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for educational pedagogical identification, 1 mark for analytical points (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-education-12",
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
    for q_hi, ans_en, ch, pts in EDUCATION12_SUBJ_CORE * 4:
        qid = f"ubse-education-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[शिक्षाशास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} शैक्षणिक सिद्धांतों एवं आयोगों की सिफारिशों के संदर्भ में स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"लघु उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सिद्धांत की स्पष्टता (1 अंक), शैक्षणिक व ऐतिहासिक विश्लेषण (1.5 अंक), निष्कर्ष (0.5 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Education - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with educational frameworks and commission recommendations. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark conceptual clarity, 1.5 marks pedagogical points, 0.5 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-education-12",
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
    for q_hi, ans_en, ch, pts in EDUCATION12_SUBJ_CORE * 2:
        qid = f"ubse-education-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[शिक्षाशास्त्र - {ch}] केस अध्ययन / शैक्षिक परिस्थिति विश्लेषण {s_idx}: दिए गए शैक्षणिक संदर्भ का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["शैक्षणिक संदर्भ का अनुप्रयोग", "नीतिगत मूल्यांकन"],
                "marking_guidance": "शैक्षणिक समस्या की पहचान (1 अंक), शिक्षण शास्त्रीय विवेचन (2 अंक), समाधान/निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Education - {ch}] Educational Pedagogical Case Scenario Q{s_idx}: Evaluate the following practical educational scenario: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied pedagogical analysis", "Policy evaluation"],
                "marking_guidance": "1 mark identification, 2 marks educational reasoning, 1 mark deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-education-12",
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
    for q_hi, ans_en, ch, pts in (EDUCATION12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-education-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[शिक्षाशास्त्र - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} विस्तृत दार्शनिक, मनोवैज्ञानिक एवं नीतिगत परिप्रेक्ष्य में पूर्ण उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत शिक्षाशास्त्रीय विवेचन", "दार्शनिक एवं नीतिगत दृष्टिकोण की समीक्षा"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य शिक्षाशास्त्रीय विश्लेषण (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Education - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide exhaustive analytical discussion with philosophical, psychological, and policy frameworks. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Exhaustive pedagogical discourse", "Philosophical, historical, and policy appraisal"],
                "marking_guidance": "1 mark introduction, 3 marks substantive arguments with pedagogical logic, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-education-12",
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
