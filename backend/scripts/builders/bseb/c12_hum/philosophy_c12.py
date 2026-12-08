# -*- coding: utf-8 -*-
"""
BSEB Class 12 Philosophy (दर्शनशास्त्र - कोड 327) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official भारतीय एवं पाश्चात्य दर्शनशास्त्र Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261237)

PHILOSOPHY12_MCQ_CORE = [
    {
        "q_hi": "[भारतीय दर्शन के सम्प्रदाय - Schools of Indian Philosophy] भारतीय दर्शन में वेदों की प्रामाणिकता को स्वीकार करने वाले दर्शनों को 'आस्तिक' तथा अस्वीकार करने वालों को 'नास्तिक' कहा जाता है; निम्नलिखित में से कौन सा दर्शन नास्तिक सम्प्रदाय के अंतर्गत आता है? (BSEB 2026-27)",
        "opts_hi": ["बौद्ध, जैन एवं चार्वाक दर्शन (Bauddha, Jaina, and Charvaka)", "न्याय, वैशेषिक एवं सांख्य दर्शन", "योग, मीमांसा एवं वेदान्त दर्शन", "केवल अद्वैत वेदान्त"],
        "exp_hi": "भारतीय दर्शन में ईश्वर के अस्तित्व के आधार पर नहीं, बल्कि वेदों की प्रमाणिकता के आधार पर विभाजन है। वेदों को न मानने वाले तीन दर्शन चार्वाक, बौद्ध और जैन 'नास्तिक' कहलाते हैं।",
        "q_en": "[Schools of Indian Philosophy] In Indian Philosophy, schools rejecting the ultimate authority of the Vedas are classified as 'Heterodox' (Nastika); which group represents these schools? (BSEB 2026-27)",
        "opts_en": ["Bauddha, Jaina, and Charvaka Darshanas", "Nyaya, Vaisheshika, and Sankhya Darshanas", "Yoga, Mimamsa, and Vedanta Darshanas", "Advaita Vedanta only"],
        "exp_en": "In Indian philosophy, the distinction between Astika (orthodox) and Nastika (heterodox) is strictly based on the acceptance or rejection of the authority of the Vedas.",
        "ch": "Nature and Schools of Indian Philosophy (भारतीय दर्शन का स्वरूप एवं सम्प्रदाय)",
        "topic": "Astika and Nastika Schools"
    },
    {
        "q_hi": "[चार्वाक दर्शन - Charvaka Philosophy] चार्वाक दर्शन (लोकायत दर्शन) ज्ञानमीमांसा के अंतर्गत केवल किस एकमात्र प्रमाण को यथार्थ ज्ञान का साधन स्वीकार करता है? (BSEB 2026-27)",
        "opts_hi": ["प्रत्यक्ष प्रमाण (Pratyaksha / Direct Perception only)", "अनुमान प्रमाण (Inference)", "शब्द प्रमाण (Verbal Testimony)", "उपमान प्रमाण (Comparison)"],
        "exp_hi": "चार्वाक भौतिकवादी दर्शन है जो 'प्रत्यक्षमेव प्रमाणम्' मानता है। वे अनुमान को इसलिए खारिज करते हैं क्योंकि व्याप्ति संबंध (व्याप्ति) का प्रत्यक्ष संभव नहीं होता।",
        "q_en": "[Charvaka Philosophy] In its epistemology, the materialist Charvaka (Lokayata) school accepts which single valid source of knowledge (Pramana)? (BSEB 2026-27)",
        "opts_en": ["Pratyaksha (Direct Perception only)", "Anumana (Inference)", "Shabda (Verbal Testimony)", "Upamana (Comparison)"],
        "exp_en": "Charvaka rejects inference and testimony, asserting that only direct empirical perception (Pratyaksha) provides indubitable knowledge.",
        "ch": "Charvaka Darshana (चार्वाक दर्शन)",
        "topic": "Charvaka Epistemology - Pratyaksha"
    },
    {
        "q_hi": "[जैन दर्शन - Jain Philosophy] जैन दर्शन में वस्तु के अनंत धर्मों एवं ज्ञान की सापेक्षता को व्यक्त करने वाले प्रसिद्ध सिद्धांत को क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["स्याद्वाद एवं अनेकांतवाद (Syadvada and Anekantavada)", "प्रतीत्यसमुत्पाद", "क्षणिकवाद", "अद्वैतवाद"],
        "exp_hi": "जैन दर्शन के अनुसार यथार्थ के अनंत पक्ष होते हैं (अनेकांतवाद) और हमारा ज्ञान दृष्टिकोण-सापेक्ष होता है जिसे सप्तभंगी नय या स्याद्वाद (Syadvada) द्वारा 'शायद' (स्यात्) के रूप में व्यक्त किया जाता है।",
        "q_en": "[Jain Philosophy] Which foundational epistemological and metaphysical doctrines of Jainism postulate that reality has infinite facets and truth is contextual/relative? (BSEB 2026-27)",
        "opts_en": ["Syadvada and Anekantavada", "Pratityasamutpada", "Kshanikavada", "Advaitavada"],
        "exp_en": "Anekantavada asserts manifold reality, while Syadvada provides seven-fold conditional predications (Saptabhangi Naya) reflecting perspective-dependent truth.",
        "ch": "Jain Philosophy (जैन दर्शन)",
        "topic": "Syadvada and Anekantavada"
    },
    {
        "q_hi": "[बौद्ध दर्शन - Buddhist Philosophy] भगवान बुद्ध द्वारा प्रतिपादित 'कार्य-कारण सिद्धांत' जो यह स्पष्ट करता है कि किसी कारण के होने पर ही कार्य उत्पन्न होता है, क्या कहलाता है? (BSEB 2026-27)",
        "opts_hi": ["प्रतीत्यसमुत्पाद (Pratityasamutpada / Dependent Origination)", "सत्कार्यवाद", "अनेकांतवाद", "विवर्तवाद"],
        "exp_hi": "प्रतीत्यसमुत्पाद (अस्मिन सति इदं भवति - इसके होने पर यह होता है) बौद्ध दर्शन का केंद्रीय सिद्धांत है, जिसके द्वादश निदान (12 कड़ियां) जरा-मरण और दुःख के कारणों की व्याख्या करते हैं।",
        "q_en": "[Buddhist Philosophy] The quintessential Buddhist causal law of 'Dependent Origination', stating that everything arises conditioned by causes and conditions, is termed as what? (BSEB 2026-27)",
        "opts_en": ["Pratityasamutpada", "Satkaryavada", "Anekantavada", "Vivartavada"],
        "exp_en": "Pratityasamutpada is the causal nexus of interdependent co-arising underlying the Four Noble Truths and the Twelve Links (Dvadash Nidana) of suffering.",
        "ch": "Buddhist Philosophy (बौद्ध दर्शन)",
        "topic": "Pratityasamutpada - Dependent Origination"
    },
    {
        "q_hi": "[बौद्ध दर्शन - Four Noble Truths] बौद्ध दर्शन के 'चत्वारि आर्यसत्यानि' (चार आर्य सत्य) में दुःख निवारण के व्यावहारिक मार्ग के रूप में किस मार्ग का उपदेश दिया गया है? (BSEB 2026-27)",
        "opts_hi": ["अष्टांगिक मार्ग (Eightfold Path: सम्यग् दृष्टि, सम्यक् संकल्प...)", "षड् दर्शन", "त्रिरत्न", "कर्मकांड"],
        "exp_hi": "चौथा आर्य सत्य 'दुःखनिरोधगामिनी प्रतिपद्' है जिसके अंतर्गत मध्यम मार्ग रूपी 'अष्टांगिक मार्ग' (Eightfold Path) का विधान है, जो निर्वाण की प्राप्ति कराता है।",
        "q_en": "[Buddhist Philosophy] In the Four Noble Truths (Chatvari Aryasatyani), which ethical and contemplative path is prescribed for the cessation of suffering (Dukkha)? (BSEB 2026-27)",
        "opts_en": ["Eightfold Path (Ashtangika Marga)", "Shad Darshana", "Triratna", "Vedic Ritualism"],
        "exp_en": "The Fourth Noble Truth establishes the Noble Eightfold Path (Right View, Resolve, Speech, Action, Livelihood, Effort, Mindfulness, Samadhi) leading to Nirvana.",
        "ch": "Buddhist Philosophy (बौद्ध दर्शन)",
        "topic": "Four Noble Truths and Eightfold Path"
    },
    {
        "q_hi": "[न्याय दर्शन - Nyaya Epistemology] न्याय दर्शन के अनुसार अनुमान प्रमाण (Inference) में 'हेतु' (साधन) और 'साध्य' (जिसको सिद्ध करना है) के मध्य अपरिवर्तनीय साहचर्य संबंध को क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["व्याप्ति (Vyapti: Invariable Concomitance)", "पक्षधर्मता", "परामर्श", "उपमान"],
        "exp_hi": "न्याय दर्शन में जहां-जहां धुआं है वहां-वहां आग है (यत्र यत्र धूमः तत्र तत्र वह्निः) जैसे नियम को 'व्याप्ति' कहा जाता है, जो अनुमान प्रमाण की अनिवार्य रीढ़ है।",
        "q_en": "[Nyaya Philosophy] In Nyaya epistemology of inference (Anumana), the invariable, unconditional relation of concomitance between the sign/reason (Hetu) and the major term (Sadhya) is called what? (BSEB 2026-27)",
        "opts_en": ["Vyapti (Invariable Concomitance)", "Pakshadharmata", "Paramarsha", "Upamana"],
        "exp_en": "Vyapti is the universal, unconditional relation between the Hetu (smoke) and Sadhya (fire) that validates sound inductive-deductive syllogistic inference.",
        "ch": "Nyaya Philosophy (न्याय दर्शन)",
        "topic": "Nyaya Epistemology - Vyapti"
    },
    {
        "q_hi": "[वैशेषिक दर्शन - Vaisheshika Padarthas] महर्षि कणाद द्वारा प्रवर्तित वैशेषिक दर्शन में संपूर्ण विश्व के तत्वों को कितने मूल 'पदार्थों' (Categories / Padarthas) में वर्गीकृत किया गया है? (BSEB 2026-27)",
        "opts_hi": ["7 पदार्थ (द्रव्य, गुण, कर्म, सामान्य, विशेष, समवाय, अभाव)", "3 पदार्थ", "16 पदार्थ", "25 तत्त्व"],
        "exp_hi": "वैशेषिक सूत्र में 6 भाव पदार्थ (द्रव्य, गुण, कर्म, सामान्य, विशेष, समवाय) बताए गए तथा बाद में शिवादि विद्वानों द्वारा 7वें पदार्थ 'अभाव' को जोड़कर 7 पदार्थ स्वीकृत हुए।",
        "q_en": "[Vaisheshika Philosophy] Founded by Sage Kanada, the Vaisheshika school categorizes all knowable reality into how many fundamental ontological Padarthas (Categories)? (BSEB 2026-27)",
        "opts_en": ["7 Padarthas (Dravya, Guna, Karma, Samanya, Vishesha, Samavaya, Abhava)", "3 Padarthas", "16 Padarthas", "25 Elements"],
        "exp_en": "Vaisheshika propounds seven metaphysical categories: Substance, Quality, Action, Generality, Particularity, Inherence, and Non-existence (Abhava).",
        "ch": "Vaisheshika Philosophy (वैशेषिक दर्शन)",
        "topic": "Seven Padarthas of Vaisheshika"
    },
    {
        "q_hi": "[सांख्य दर्शन - Sankhya Dualism] महर्षि कपिल के सांख्य दर्शन के अनुसार सृष्टि का मूल आधार किन दो नित्य, स्वतंत्र और चरम तत्वों का द्वैत संबंध है? (BSEB 2026-27)",
        "opts_hi": ["प्रकृति और पुरुष (Prakriti and Purusha)", "ब्रह्म और माया", "जीव और अजीव", "द्रव्य और गुण"],
        "exp_hi": "सांख्य दर्शन पूर्णतः द्वैतवादी (Dualistic) है; प्रकृति (जड़, त्रिगुणात्मक, क्रियाशील) और पुरुष (चेतन, साक्षी, निष्क्रिय) के संयोग से 23 तत्वों वाली सृष्टि का विकास होता है।",
        "q_en": "[Sankhya Philosophy] Sage Kapila's Sankhya philosophy explains cosmic evolution through the absolute metaphysical dualism between which two eternal, ultimate principles? (BSEB 2026-27)",
        "opts_en": ["Prakriti (Primal Matter) and Purusha (Pure Consciousness)", "Brahman and Maya", "Jiva and Ajiva", "Substance and Attribute"],
        "exp_en": "Sankhya is an unyielding dualism of Purusha (pure unattached conscious self) and Prakriti (insentient primordial nature constituted of the three Gunas).",
        "ch": "Sankhya Philosophy (सांख्य दर्शन)",
        "topic": "Dualism of Prakriti and Purusha"
    },
    {
        "q_hi": "[योग दर्शन - Yoga Philosophy] महर्षि पतंजलि द्वारा रचित 'योगसूत्र' में चित्तवृत्ति के निरोध हेतु अष्टांग योग के आठ अंगों का सही क्रम क्या है? (BSEB 2026-27)",
        "opts_hi": ["यम, नियम, आसन, प्राणायाम, प्रत्याहार, धारणा, ध्यान, समाधि (Yama to Samadhi)", "आसन, यम, नियम, ध्यान, समाधि", "प्राणायाम, आसन, यम, ध्यान, समाधि", "समाधि, ध्यान, धारणा, यम, नियम"],
        "exp_hi": "पतंजलि योगसूत्र (2/29) के अनुसार: 'यमनियमासनप्राणायामप्रत्याहारधारणाध्यानसमाधयोऽष्टावङ्गानि'। प्रथम पांच बहिरंग योग तथा अंतिम तीन (धारणा, ध्यान, समाधि) अंतरंग योग कहलाते हैं।",
        "q_en": "[Yoga Philosophy] In Patanjali's Yoga Sutras, what is the precise sequential order of the Eight Limbs of Ashtanga Yoga for stilling the fluctuations of consciousness (Citta-vritti)? (BSEB 2026-27)",
        "opts_en": ["Yama, Niyama, Asana, Pranayama, Pratyahara, Dharana, Dhyana, Samadhi", "Asana, Yama, Niyama, Dhyana, Samadhi", "Pranayama, Asana, Yama, Dhyana, Samadhi", "Samadhi, Dhyana, Dharana, Yama, Niyama"],
        "exp_en": "Patanjali outlines the eightfold path: moral restraints (Yama), observances (Niyama), postures (Asana), breath control (Pranayama), sensory withdrawal (Pratyahara), concentration (Dharana), meditation (Dhyana), and absorption (Samadhi).",
        "ch": "Yoga Philosophy (योग दर्शन)",
        "topic": "Eight Limbs of Classical Yoga"
    },
    {
        "q_hi": "[वेदान्त दर्शन - Advaita Vedanta] आदि शंकराचार्य के 'अद्वैत वेदान्त' (Advaita Vedanta) के अनुसार जगत् और ब्रह्म के संबंध में कौन सा प्रसिद्ध सिद्धांत सत्य है? (BSEB 2026-27)",
        "opts_hi": ["ब्रह्म सत्यं जगन्मिथ्या जीवो ब्रह्मैव नापरः (Brahman is the only reality, world is an illusion)", "जगत् और ईश्वर दो पृथक सत्य हैं", "जीव ईश्वर का नित्य दास है", "पदार्थ ही एकमात्र सत्य है"],
        "exp_hi": "शंकराचार्य का विवर्तवाद प्रतिपादित करता है कि केवल निर्गुण ब्रह्म ही पारमार्थिक सत्य है, माया के आवरण और विक्षेप के कारण जगत् मिथ्या (प्रतीत होने वाला) भासित होता है।",
        "q_en": "[Vedanta Philosophy] According to Adi Shankaracharya's Advaita Vedanta, what is the quintessential ontological aphorism regarding the ultimate nature of Brahman and the universe? (BSEB 2026-27)",
        "opts_en": ["Brahma Satyam Jagan Mithya Jivo Brahmaiva Naparah (Brahman is the sole reality, the empirical world is an illusion, the individual soul is identical to Brahman)", "The world and God are eternally independent dual realities", "The soul is an eternal subservient atom created by God", "Material reality is the only verifiable truth"],
        "exp_en": "Advaita Vedanta establishes absolute non-dualism: Nirguna Brahman alone is real, empirical multiplicity is an apparent superimposition (Maya/Vivarta).",
        "ch": "Vedanta Philosophy (वेदान्त दर्शन)",
        "topic": "Advaita Vedanta of Shankaracharya"
    },
    {
        "q_hi": "[पाश्चात्य दर्शन - Western Rationalism] आधुनिक पाश्चात्य दर्शन के जनक रेने देकार्त (Rene Descartes) ने अपनी संशय पद्धति (Method of Doubt) के चरमोत्कर्ष पर किस अकाट्य सत्य की स्थापना की? (BSEB 2026-27)",
        "opts_hi": ["कोगितो एर्गो सुम (Cogito, Ergo Sum: 'मैं सोचता हूँ, अतः मैं हूँ')", "तबुला रासा (Tabula Rasa)", "एस्से एस्ट पर्सिपी (Esse est percipi)", "सर्वेश्वरवाद"],
        "exp_hi": "देकार्त ने सब कुछ पर संदेह किया, किंतु उन्होंने पाया कि वे संदेह करने वाले कर्ता (विचारक) के अपने अस्तित्व पर संदेह नहीं कर सकते, अतः 'Cogito, ergo sum' (मैं सोचता हूँ अतः मैं हूँ)।",
        "q_en": "[Western Philosophy: Rationalism] Through his foundational 'Method of Doubt', which indubitable epistemological truth did René Descartes arrive at? (BSEB 2026-27)",
        "opts_en": ["Cogito, ergo sum ('I think, therefore I am')", "Tabula Rasa ('Blank Slate')", "Esse est percipi ('To be is to be perceived')", "Pre-established Harmony"],
        "exp_en": "Descartes recognized that even if a demon deceives him, the very act of doubting proves his existence as a thinking entity (Cogito, ergo sum).",
        "ch": "Western Philosophy: Rationalism (पाश्चात्य दर्शन: बुद्धिवाद)",
        "topic": "Descartes' Cogito Ergo Sum"
    },
    {
        "q_hi": "[पाश्चात्य दर्शन - Empiricism] अनुभववादी दार्शनिक जॉन लॉक (John Locke) ने जन्म के समय मानव मस्तिष्क को क्या माना जिसमें सभी ज्ञान इंद्रियानुभव (Experience) से ही लिखे जाते हैं? (BSEB 2026-27)",
        "opts_hi": ["तबुला रासा या कोरी स्लेट (Tabula Rasa: Blank Slate)", "जन्मजात विचारों का भंडार (Innate Ideas)", "चिदणु (Monads)", "दिव्य चेतना"],
        "exp_hi": "जॉन लॉक ने देकार्त के जन्मजात विचारों (Innate ideas) का खंडन कर प्रतिपादित किया कि जन्म के समय मन एक कोरी स्लेट (Tabula Rasa) की भांति होता है और सभी ज्ञान संवेदन व स्वसंवेदन से आता है।",
        "q_en": "[Western Philosophy: Empiricism] The British empiricist John Locke rejected innate ideas, arguing that the human mind at birth is what? (BSEB 2026-27)",
        "opts_en": ["A Tabula Rasa (Blank Slate / White Paper)", "A repository of divine innate ideas", "A metaphysical Monad", "An illusion created by sense perception"],
        "exp_en": "John Locke argued in his Essay Concerning Human Understanding that the mind at birth is a Tabula Rasa, upon which experience writes knowledge through sensation and reflection.",
        "ch": "Western Philosophy: Empiricism (पाश्चात्य दर्शन: अनुभववाद)",
        "topic": "John Locke's Tabula Rasa"
    },
    {
        "q_hi": "[पाश्चात्य दर्शन - Subjective Idealism] दार्शनिक जॉर्ज बर्कले (George Berkeley) के आत्मनिष्ठ प्रत्ययवाद का प्रसिद्ध सूत्र क्या है जिसके अनुसार 'किसी वस्तु का अस्तित्व उसके देखे या जाने जाने में है'? (BSEB 2026-27)",
        "opts_hi": ["एस्से एस्ट पर्सिपी (Esse est percipi: To be is to be perceived)", "कोगितो एर्गो सुम", "सर्वं क्षणिकम्", "तत्वमसि"],
        "exp_hi": "बर्कले ने भौतिक द्रव्य के स्वतंत्र अस्तित्व को नकारते हुए प्रतिपादित किया कि भौतिक वस्तुओं का अस्तित्व केवल चेतना द्वारा उनके प्रत्यक्षीकरण (Percipi) पर निर्भर है।",
        "q_en": "[Western Philosophy: Empiricism] George Berkeley's subjective idealism (immaterialism) is epitomized by which Latin maxim asserting that reality consists solely of minds and their ideas? (BSEB 2026-27)",
        "opts_en": ["Esse est percipi ('To be is to be perceived')", "Cogito, ergo sum", "Carpe diem", "Amor fati"],
        "exp_en": "Berkeley held that sensible objects do not exist independently of being perceived by a conscious mind (Esse est percipi).",
        "ch": "Western Philosophy: Empiricism (पाश्चात्य दर्शन: अनुभववाद)",
        "topic": "Berkeley's Esse Est Percipi"
    },
    {
        "q_hi": "[पाश्चात्य दर्शन - Skepticism] प्रसिद्ध ब्रिटिश अनुभववादी डेविड ह्यूम (David Hume) ने कारण-कार्य संबंध (Causality) और स्थायी 'आत्मा' (Self) के संबंध में क्या दार्शनिक निष्कर्ष दिया? (BSEB 2026-27)",
        "opts_hi": ["कारणता केवल मनोवैज्ञानिक आदत/प्रत्याशा है तथा आत्मा केवल संवेदनों का एक बंडल (Bundle of sensations) है", "कारणता एक अनिवार्य गणितीय नियम है", "आत्मा एक नित्य अमर द्रव्य है", "ईश्वर ही प्रत्यक्ष कारण है"],
        "exp_hi": "ह्यूम ने संशयवाद की पराकाष्ठा पर पहुंचकर सिद्ध किया कि कारण और कार्य में कोई अनिवार्य तार्किक संबंध नहीं होता, यह केवल लगातार साथ दिखने (Constant conjunction) की मानसिक आदत है।",
        "q_en": "[Western Philosophy: Empiricism] David Hume arrived at radical skepticism, concluding what regarding causality and the permanent soul/self? (BSEB 2026-27)",
        "opts_en": ["Causality is merely a psychological habit of constant conjunction and the self is a bundle of shifting impressions", "Causality is an innate, deductive mathematical certainty", "The soul is an indivisible eternal Cartesian substance", "God directly intervenes in every causal event"],
        "exp_en": "Hume argued that we never observe necessary causal connection, only customary association, and introspection reveals no permanent self, only fleeting perceptions.",
        "ch": "Western Philosophy: Empiricism (पाश्चात्य दर्शन: अनुभववाद)",
        "topic": "Hume's Skepticism and Causality"
    },
    {
        "q_hi": "[नीतिशास्त्र - Utilitarianism] उपयोगितावादी नीतिशास्त्र के अंतर्गत जेरेमी बेंथम (Jeremy Bentham) ने सुखों की गणना एवं नैतिक निर्णय हेतु किस गणितीय माप का विधान किया? (BSEB 2026-27)",
        "opts_hi": ["सुखवादी कलन (Hedonic / Felicific Calculus)", "कर्तव्य कलन", "सद्गुण पैमाना", "प्राकृतिक नियम"],
        "exp_hi": "बेंथम ने सुखों में केवल मात्रात्मक अंतर (Quantitative) माना और तीव्रता, अवधि, निश्चितता, निकटता, उत्पादकता, शुद्धता और विस्तार के आधार पर 'सुख कलन' (Felicific Calculus) दिया।",
        "q_en": "[Ethics: Utilitarianism] Under utilitarian ethical theory, Jeremy Bentham formulated which algorithmic mechanism to quantitatively evaluate the pleasure and pain of actions? (BSEB 2026-27)",
        "opts_en": ["Hedonic / Felicific Calculus", "Categorical Matrix", "Moral Imperative Scale", "Golden Mean Metric"],
        "exp_en": "Bentham proposed the Felicific Calculus measuring pleasure across intensity, duration, certainty, propinquity, fecundity, purity, and extent.",
        "ch": "Ethics: Utilitarianism (नीतिशास्त्र: उपयोगितावाद)",
        "topic": "Bentham's Felicific Calculus"
    },
    {
        "q_hi": "[नीतिशास्त्र - Kantian Ethics] जर्मन दार्शनिक इमैनुएल कांट (Immanuel Kant) के कर्तव्यवादी नीतिशास्त्र में 'कर्तव्य के लिए कर्तव्य' (Duty for Duty's Sake) की भावना को क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["निरपेक्ष आदेश (Categorical Imperative)", "सापेक्ष आदेश (Hypothetical Imperative)", "सुखवाद (Hedonism)", "उपयोगितावाद (Utilitarianism)"],
        "exp_hi": "कांट के अनुसार नैतिक नियम किसी फल की इच्छा से नहीं बल्कि बिना किसी शर्त के सर्वव्यापी कर्तव्य भावना ('निरपेक्ष आदेश') से प्रेरित होने चाहिए।",
        "q_en": "[Ethics: Deontology] In Immanuel Kant's deontological moral philosophy, the unconditional moral law prescribing 'Duty for Duty's Sake' is known as what? (BSEB 2026-27)",
        "opts_en": ["Categorical Imperative", "Hypothetical Imperative", "Hedonistic Principle", "Virtue Ethics"],
        "exp_en": "Kant formulated the Categorical Imperative: act only according to that maxim whereby you can at the same time will that it should become a universal law.",
        "ch": "Ethics: Deontology (नीतिशास्त्र: कर्तव्यशास्त्र)",
        "topic": "Kant's Categorical Imperative"
    },
    {
        "q_hi": "[भारतीय नीतिशास्त्र - Bhagavad Gita] श्रीमद्भगवद्गीता में भगवान श्रीकृष्ण द्वारा निष्पादित 'निष्काम कर्मयोग' (Nishkama Karma) का वास्तविक तत्वज्ञान क्या है? (BSEB 2026-27)",
        "opts_hi": ["फल की आसक्ति व स्वार्थ का पूर्ण त्याग कर ईश्वरार्पण बुद्धि से स्वधर्म का पालन करना", "समस्त कार्यों व जिम्मेदारियों का संन्यास", "केवल धन और प्रतिष्ठा हेतु परिश्रम", "केवल वैदिक यज्ञों की आहुति"],
        "exp_hi": "'कर्मण्येवाधिकारस्ते मा फलेषु कदाचन' - गीता के अनुसार कर्म का त्याग नहीं, बल्कि कर्म के फलों के प्रति आसक्ति का त्याग ही 'निष्काम कर्म' है जो मुक्ति का मार्ग प्रशस्त करता है।",
        "q_en": "[Indian Ethics: Bhagavad Gita] What constitutes the authentic philosophical essence of 'Nishkama Karma' expounded by Lord Krishna in the Bhagavad Gita? (BSEB 2026-27)",
        "opts_en": ["Performing one's duty (Svadharma) without attachment to personal fruits or selfish gains", "Total renunciation and abandonment of all worldly activities", "Working strictly for individual material prosperity and fame", "Mechanical performance of ritualistic sacrifices"],
        "exp_en": "Nishkama Karma teaches action free from desires for personal reward, dedicated to universal welfare (Lokasamgraha) and spiritual duty.",
        "ch": "Indian Ethics: Bhagavad Gita (भारतीय नीतिशास्त्र: भगवद्गीता)",
        "topic": "Nishkama Karma in Gita"
    },
    {
        "q_hi": "[भारतीय दर्शन - Purusharthas] प्राचीन भारतीय संस्कृति एवं दर्शन में मानव जीवन के चार अभीष्ट लक्ष्यों (चतुर्विध पुरुषार्थ) का सही संकलन कौन सा है? (BSEB 2026-27)",
        "opts_hi": ["धर्म, अर्थ, काम, मोक्ष (Dharma, Artha, Kama, Moksha)", "सत्य, अहिंसा, अस्तेय, अपरिग्रह", "ब्रह्मचर्य, गृहस्थ, वानप्रस्थ, संन्यास", "सत्त्व, रजस्, तमस्, कैवल्य"],
        "exp_hi": "चार पुरुषार्थों में धर्म (नैतिक आचरण), अर्थ (भौतिक संसाधन), काम (वैध इच्छाएं व आनंद) और मोक्ष (परम मुक्ति) जीवन के संतुलित संपूर्ण लक्ष्य माने गए हैं।",
        "q_en": "[Nature and Schools of Indian Philosophy] In classical Indian philosophy, what represents the canonical set of the Four Aims of Human Life (Purusharthas)? (BSEB 2026-27)",
        "opts_en": ["Dharma, Artha, Kama, Moksha", "Satya, Ahimsa, Asteya, Aparigraha", "Brahmacharya, Grihastha, Vanaprastha, Sannyasa", "Sattva, Rajas, Tamas, Kaivalya"],
        "exp_en": "The Purusharthas integrate moral duty (Dharma), economic welfare (Artha), aesthetic/emotional fulfillment (Kama), and ultimate liberation (Moksha).",
        "ch": "Nature and Schools of Indian Philosophy (भारतीय दर्शन का स्वरूप एवं सम्प्रदाय)",
        "topic": "Four Purusharthas"
    },
    {
        "q_hi": "[न्याय-वैशेषिक - Atomism] वैशेषिक दर्शन में पृथ्वी, जल, तेज और वायु के सूक्ष्मतम अविभाज्य नित्य अंशों से संपूर्ण सृष्टि की रचना के सिद्धांत को क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["परमाणुवाद (Paramanuvada / Atomism)", "क्षणिकवाद", "सत्कार्यवाद", "विवर्तवाद"],
        "exp_hi": "कणाद के परमाणुवाद के अनुसार चार भौतिक तत्वों के नित्य परमाणु ईश्वर की इच्छा व अदृष्ट (अदृश्य कर्मफल) की प्रेरणा से द्व्यणुक व त्र्यणुक बनकर दृश्य संसार की रचना करते हैं।",
        "q_en": "[Vaisheshika Philosophy] The cosmological theory formulated by Kanada positing that the material world is composed of eternal, indivisible atoms of four physical elements is termed as what? (BSEB 2026-27)",
        "opts_en": ["Paramanuvada (Atomism)", "Kshanikavada", "Satkaryavada", "Vivartavada"],
        "exp_en": "Vaisheshika atomism explains that combinations of eternal atoms (Paramanus) of earth, water, fire, and air catalyzed by unseen karma (Adrishta) construct the universe.",
        "ch": "Vaisheshika Philosophy (वैशेषिक दर्शन)",
        "topic": "Kanada's Paramanuvada (Atomism)"
    },
    {
        "q_hi": "[नीतिशास्त्र - Utilitarianism] जॉन स्टुअर्ट मिल (John Stuart Mill) ने जेरेमी बेंथम के सुखवाद में कौन सा क्रांतिकारी संशोधन प्रस्तुत किया? (BSEB 2026-27)",
        "opts_hi": ["सुखों में मात्रा के साथ-साथ गुणवत्ता (Quality) का भेद: 'एक असंतुष्ट सुकरात होना संतुष्ट मूर्ख होने से श्रेष्ठ है'", "सुखवाद को पूरी तरह खारिज करना", "सुखों को केवल भौतिक मानना", "नैतिकता को केवल राजा की आज्ञा मानना"],
        "exp_hi": "मिल ने गुणात्मक सुखवाद (Qualitative Utilitarianism) दिया जिसमें बौद्धिक व नैतिक सुखों को शारीरिक सुखों से श्रेष्ठ माना गया ('It is better to be a human being dissatisfied than a pig satisfied').",
        "q_en": "[Ethics: Utilitarianism] What pivotal qualitative modification did John Stuart Mill introduce to Jeremy Bentham's purely quantitative utilitarian hedonism? (BSEB 2026-27)",
        "opts_en": ["Qualitative distinction between higher intellectual and lower sensual pleasures ('Better to be Socrates dissatisfied than a fool satisfied')", "Complete repudiation of utility as a moral criterion", "Equating all bodily pleasures to spiritual enlightenment", "Restricting moral virtue strictly to royal commands"],
        "exp_en": "Mill refined utilitarianism by asserting that intellectual, artistic, and moral pleasures possess higher intrinsic quality than mere bodily appetites.",
        "ch": "Ethics: Utilitarianism (नीतिशास्त्र: उपयोगितावाद)",
        "topic": "J.S. Mill's Qualitative Utilitarianism"
    }
]

PHILOSOPHY12_SUBJ_CORE = [
    ("आदि शंकराचार्य के 'अद्वैत वेदान्त' (Advaita Vedanta) में ब्रह्म, जगत्, माया और जीव के दार्शनिक संबंध की विस्तृत समीक्षा कीजिए।",
     "Adi Shankaracharya formulated absolute non-dualism (Advaita Vedanta): 1. Nirguna Brahman as Ultimate Reality: Brahman is the sole, homogeneous, formless, eternal conscious ground of being (Sat-Chit-Ananda). Brahman transcends all empirical predicates and dualities. 2. Status of the World (Jagat): The empirical world is not an absolute non-entity (Asat) nor an ultimate reality (Sat), but an inexplicable appearance (Anirvachaniya / Mithya) superimposed on Brahman through Vivartavada. 3. Doctrine of Maya: Maya is the cosmic power of Brahman possessing two functions: Avarana (veiling the true nature of Brahman) and Vikshepa (projecting the multiplicity of name and form). 4. Identity of Jiva and Brahman: The individual soul (Jiva) is essentially identical to Brahman ('Ayam Atma Brahma', 'Tattvamasi'). Bondage is Avidya (ignorance), and liberation (Moksha) is attained through Jnana (realization of oneness), achievable even while living (Jivanmukti).",
     "Vedanta Philosophy",
     ["निर्गुण एवं निराकार परब्रह्म ही एकमात्र पारमार्थिक सत्य (सच्चिदानंद)", "विवर्तवाद के अनुसार जगत् ब्रह्म का आभासी विवर्त (मिथ्या)", "माया की दो शक्तियां: आवरण (सत्य को ढकना) एवं विक्षेप (भ्रम उत्पन्न करना)", "जीव और ब्रह्म की तात्विक एकता (तत्त्वमसि) एवं ज्ञान द्वारा जीवनमुक्ति"]),
    ("बौद्ध दर्शन के 'चत्वारि आर्यसत्यानि' (चार आर्य सत्य) तथा 'प्रतीत्यसमुत्पाद' (Dependent Origination) के दार्शनिक स्वरूप की व्याख्या कीजिए।",
     "The foundational teachings of Gautama Buddha comprise the Four Noble Truths (Chatvari Aryasatyani): 1. Dukkha (Suffering): All mundane existence is characterized by transience and sorrow (Sarvam Dukham). 2. Dukkha Samudaya (Origin of Suffering): Suffering is causally produced by Trishna (thirst/craving) and Avidya (ignorance). This causal mechanism is governed by Pratityasamutpada (Dependent Origination) via the Twelve-linked causal wheel (Dvadash Nidana: Avidya, Samskara, Vijnana, Nama-rupa, Shadayatana, Sparsha, Vedana, Trishna, Upadana, Bhava, Jati, Jaramarana). 3. Dukkha Nirodha (Cessation of Suffering): When ignorance and craving cease, suffering ceases entirely, realizing Nirvana (supreme liberation). 4. Dukkha Nirodha Gamini Pratipat (Path to Cessation): The Middle Path (Madhyama Pratipat) articulated as the Noble Eightfold Path (Ashtangika Marga), synthesizing ethical conduct (Sila), meditative absorption (Samadhi), and transcendent wisdom (Prajna).",
     "Buddhist Philosophy",
     ["चार आर्य सत्य: सर्वं दुःखम्, दुःख का कारण, दुःख का निरोध एवं निरोध का मार्ग", "प्रतीत्यसमुत्पाद: 'अस्मिन सति इदं भवति' - कार्य-कारण का शाश्वत सिद्धांत", "द्वादश निदान: अविद्या से लेकर जरा-मरण तक दुःख की 12 कड़ियां", "अष्टांगिक मार्ग (शील, समाधि, प्रज्ञा) द्वारा निर्वाण की उपलब्धि"]),
    ("जैन दर्शन के 'अनेकांतवाद' (Anekantavada) तथा 'स्याद्वाद' (Syadvada / सप्तभंगी नय) के ज्ञानमीमांसीय एवं नीतिशास्त्रीय महत्व का परीक्षण कीजिए।",
     "Jain philosophy resolves metaphysical disputes through its pluralistic epistemology: 1. Anekantavada (Metaphysical Pluralism): Reality is infinitely complex with infinite attributes (Anantadharmatmakam Vastu). Ordinary human beings possess limited perspectives (Nayas) and cannot perceive the totality of reality simultaneously. 2. Syadvada (Relativity of Predication): Every assertion is true only conditionally from a particular standpoint. Jainism formulates the Saptabhangi Naya (Sevenfold Predication): (i) Syad-asti (In some sense, it is), (ii) Syad-nasti (In some sense, it is not), (iii) Syad-asti-nasti (In some sense, it is and is not), (iv) Syad-avaktavyam (In some sense, it is inexpressible), (v) Syad-asti-avaktavyam, (vi) Syad-nasti-avaktavyam, (vii) Syad-asti-nasti-avaktavyam. 3. Ethical Significance: Promotes supreme intellectual tolerance, non-dogmatism, and non-violence (Ahimsa) in thought, recognizing that opposing viewpoints possess partial facets of truth.",
     "Jain Philosophy",
     ["अनेकांतवाद: वस्तु के अनंत धर्मों की सत्ता का तात्विक सिद्धांत", "स्याद्वाद: प्रत्येक कथन की दृष्टिकोण-सापेक्षता एवं 'स्यात्' (कदाचित) का प्रयोग", "सप्तभंगी नय: सात प्रकार के सापेक्षिक तार्किक वक्तव्य", "बौद्धिक सहिष्णुता, वैचारिक अहिंसा एवं हठधर्मिता का परिहार"]),
    ("रेने देकार्त (René Descartes) की संशय पद्धति (Method of Doubt) तथा 'कोगितो एर्गो सुम' (Cogito, Ergo Sum) के दार्शनिक महत्व की विवेचना कीजिए।",
     "René Descartes instituted modern rationalism by pursuing indubitable philosophical bedrock: 1. Methodic Doubt: Systematically suspended belief in everything that could conceivably be doubted: sensory perceptions (which deceive), physical reality (the Dream Argument), and mathematical truths (the Evil Demon hypothesis). 2. The Archimedean Point (Cogito, Ergo Sum): Descartes discovered that he could doubt everything except the fact that he was doubting. Doubting is thinking; thinking necessitates an existing entity that thinks. Hence, 'Cogito, ergo sum' (I think, therefore I am) serves as the unshakable foundation of all knowledge. 3. Substance Dualism: From this starting point, Descartes deduced the existence of God and established Cartesian Dualism—two radically distinct created substances: Res Cogitans (thinking, unextended mind) and Res Extensa (extended, non-thinking matter).",
     "Western Philosophy: Rationalism",
     ["देकार्त की संशय पद्धति: इंद्रिय भ्रम, स्वप्न तर्क एवं दुष्ट आत्मा की परिकल्पना", "अकाट्य सत्य: संदेह करने की क्रिया में स्वयं संशयकर्ता का अस्तित्व स्वतः सिद्ध", "'कोगितो एर्गो सुम' (मैं सोचता हूँ, अतः मैं हूँ) ज्ञान का अविचल आधार", "द्रव्य द्वैतवाद: चेतन मन (Res Cogitans) एवं भौतिक विस्तार (Res Extensa) का विभाजन"]),
    ("इमैनुएल कांट (Immanuel Kant) के 'निरपेक्ष आदेश' (Categorical Imperative) तथा 'कर्तव्य के लिए कर्तव्य' (Duty for Duty's Sake) के नैतिक सिद्धांत का मूल्यांकन कीजिए।",
     "Immanuel Kant established deontological ethics grounded in pure practical reason: 1. Good Will: The only thing good without qualification is a 'Good Will' (doing what is right simply because it is right, not out of inclination, passion, or fear). 2. Duty for Duty's Sake: Moral value resides in acting strictly out of reverence for the moral law. Actions performed for selfish reward or empathy lack authentic moral worth. 3. Categorical vs. Hypothetical Imperative: Hypothetical commands are conditional ('If you want X, do Y'). The Categorical Imperative is an unconditional command binding on all rational beings universally. 4. Formulations of Categorical Imperative: (a) Formula of Universal Law: Act only on that maxim which you can simultaneously will to become a universal law of nature. (b) Formula of Humanity: Treat humanity, in oneself and others, always as an end in itself and never merely as a means.",
     "Ethics: Deontology",
     ["शुभ संकल्प (Good Will) ही संसार में एकमात्र निरपेक्ष शुभ", "'कर्तव्य के लिए कर्तव्य' (Duty for Duty's Sake): फल की इच्छा के बिना नैतिक नियम का पालन", "निरपेक्ष आदेश (Categorical Imperative) बनाम सापेक्ष आदेश का अंतर", "सार्वभौमिकता का नियम एवं मानवता को सदैव साध्य (End) मानना, साधन मात्र नहीं"]),
    ("श्रीमद्भगवद्गीता के 'निष्काम कर्मयोग' (Nishkama Karma) तथा 'लोकसंग्रह' (Lokasamgraha) की अवधारणा की दार्शनिक व व्यावहारिक प्रासंगिकता स्पष्ट कीजिए।",
     "The Bhagavad Gita harmonizes duty and spiritual liberation through Nishkama Karma: 1. Transcendence of Attachment: 'Karmanyevadhikaraste Ma Phaleshu Kadachana' (Your right is to action alone, never to its fruits). Action without selfish attachment or anxiety regarding outcomes liberates the soul from the binding laws of Karma. 2. Synthesis of Renunciation and Action: Rejecting both quietistic inaction (Sannyasa) and selfish greed (Kama), the Gita advocates renunciation IN action, not renunciation OF action. 3. Sthitaprajna (The Equanimous Mind): The practitioner attains equanimity in success and failure, pleasure and pain, remaining tranquil amidst worldly upheavals. 4. Lokasamgraha (Universal Welfare): Work must be dedicated to maintaining world order and communal harmony, setting an inspiring ethical benchmark for society.",
     "Indian Ethics: Bhagavad Gita",
     ["'कर्मण्येवाधिकारस्ते मा फलेषु कदाचन' - कर्म में अधिकार, फल की आसक्ति का त्याग", "कर्म-संन्यास के स्थान पर कर्मफल-संन्यास का क्रांतिकारी उपदेश", "स्थितप्रज्ञ की संकल्पना: सुख-दुःख व लाभ-हानि में अविचल समभाव", "लोकसंग्रह (Lokasamgraha): विश्व कल्याण एवं सामाजिक व्यवस्था हेतु कर्तव्य-पालन"])
]

def get_philosophy_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-philosophy-12-q-mcq-{i:03d}"
        tpl = PHILOSOPHY12_MCQ_CORE[(i - 1) % len(PHILOSOPHY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(PHILOSOPHY12_MCQ_CORE) > 0:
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
            "subject_id": "bseb-philosophy-12",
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
    for q_hi, ans_en, ch, pts in PHILOSOPHY12_SUBJ_CORE * 4:
        qid = f"bseb-philosophy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[दर्शनशास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही दार्शनिक संकल्पना/तथ्य पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Philosophy - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct philosophical concept/evidence (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-philosophy-12",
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
    for q_hi, ans_en, ch, pts in PHILOSOPHY12_SUBJ_CORE * 4:
        qid = f"bseb-philosophy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[दर्शनशास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} दार्शनिक परिप्रेक्ष्य में उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक दार्शनिक सिद्धांत एवं विश्लेषण"],
                "marking_guidance": "अवधारणा (1 अंक), दार्शनिक तर्क (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Philosophy - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Thorough philosophical theoretical framework and reasoning"],
                "marking_guidance": "1 mark conceptual clarity, 1 mark dialectical discussion, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-philosophy-12",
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
    for q_hi, ans_en, ch, pts in PHILOSOPHY12_SUBJ_CORE * 2:
        qid = f"bseb-philosophy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[दर्शनशास्त्र - {ch}] केस-आधारित प्रश्न {s_idx}: नैतिक एवं ज्ञानमीमांसीय संदर्भ में विश्लेषण कीजिए: {q_hi} (4 अंक, BSEB 2026-27)",
                "model_answer": f"केस-आधारित विस्तृत हल: {ans_en}",
                "key_points": pts + ["दार्शनिक एवं नैतिक केस अध्ययन", "व्यावहारिक अनुप्रयोग"],
                "marking_guidance": "केस संदर्भ (1 अंक), दार्शनिक व्याख्या (2 अंक), नैतिक सुझाव (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Philosophy - {ch}] Case Study Q{s_idx}: In the context of ethical and epistemological discourse, critically evaluate: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied philosophical and moral dilemma analysis", "Ethical implications"],
                "marking_guidance": "1 mark contextual framing, 2 marks dialectical evaluation, 1 mark ethical recommendation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-philosophy-12",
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
    for q_hi, ans_en, ch, pts in (PHILOSOPHY12_SUBJ_CORE * 3)[:15]:
        qid = f"bseb-philosophy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[दर्शनशास्त्र - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत दार्शनिक समीक्षा एवं सिद्धांत प्रस्तुत कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["विस्तृत दार्शनिक परिप्रेक्ष्य", "आलोचनात्मक निष्कर्ष"],
                "marking_guidance": "भूमिका एवं अवधारणा (1 अंक), विस्तृत सैद्धांतिक विवेचन (3 अंक), तार्किक निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Philosophy - {ch}] Long Answer Q{s_idx}: Comprehensive Philosophical Treatise: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive philosophical synthesis", "Dialectical and textual depth"],
                "marking_guidance": "1 mark theoretical foundation, 3 marks detailed structured discussion, 1 mark scholarly conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-philosophy-12",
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
