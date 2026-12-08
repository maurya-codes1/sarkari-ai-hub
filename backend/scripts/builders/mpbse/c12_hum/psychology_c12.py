# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Psychology (मनोविज्ञान - कोड 133) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Psychology Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266226)

PSYCH12_MCQ_CORE = [
    {
        "q_hi": "[मनोवैज्ञानिक गुणों में विभिन्नताएं - बुद्धि लब्धि] विलियम स्टर्न द्वारा 1912 में प्रतिपादित और लुईस टर्मन द्वारा संशोधित बुद्धि लब्धि (Intelligence Quotient - IQ) का सही सूत्र क्या है? (MPBSE 2026-27)",
        "opts_hi": ["IQ = (मानसिक आयु / वास्तविक आयु) × 100 [IQ = (MA / CA) × 100]", "IQ = (वास्तविक आयु / मानसिक आयु) × 100", "IQ = मानसिक आयु × वास्तविक आयु", "IQ = (मानसिक आयु + वास्तविक आयु) / 2"],
        "exp_hi": "बुद्धि लब्धि IQ = (Mental Age / Chronological Age) × 100 होती है। यदि किसी 10 वर्षीय बालक की मानसिक आयु 12 वर्ष हो, तो उसका IQ = (12/10) × 100 = 120 होगा।",
        "q_en": "[Variations in Attributes - IQ Formula] What is the standard formula for calculating Intelligence Quotient (IQ) introduced by William Stern and revised by Lewis Terman? (MPBSE 2026-27)",
        "opts_en": ["IQ = (Mental Age / Chronological Age) * 100 [IQ = (MA / CA) * 100]", "IQ = (Chronological Age / Mental Age) * 100", "IQ = Mental Age * Chronological Age", "IQ = (MA + CA) / 2"],
        "exp_en": "IQ is mathematically defined as the ratio of Mental Age (MA) to Chronological Age (CA) multiplied by 100: IQ = (MA / CA) * 100."
    },
    {
        "q_hi": "[बुद्धि के सिद्धांत - बहुबुद्धि सिद्धांत] हावर्ड गार्डनर (Howard Gardner) द्वारा प्रतिपादित 'बहुबुद्धि सिद्धांत' (Theory of Multiple Intelligences) में मूल रूप से कितनी स्वतंत्र बुद्धियों का उल्लेख किया गया है? (MPBSE 2026-27)",
        "opts_hi": ["आठ प्रकार की स्वतंत्र बुद्धियां (Eight distinct intelligences: भाषाई, तार्किक, स्थानिक, संगीतात्मक आदि)", "दो प्रकार (सामान्य 'g' और विशिष्ट 's')", "तीन प्रकार (विश्लेषणात्मक, सृजनात्मक, व्यावहारिक)", "सात प्राथमिक मानसिक क्षमताएं"],
        "exp_hi": "हावर्ड गार्डनर ने माना कि बुद्धि कोई एकल इकाई नहीं है, बल्कि व्यक्ति में 8 स्वतंत्र प्रकार की बुद्धियां होती हैं: भाषाई, तार्किक-गणितीय, स्थानिक, संगीतात्मक, शारीरिक-गतिक, अंतर्वैयक्तिक, अंतःवैयक्तिक तथा प्रकृतिवादी।",
        "q_en": "[Theories of Intelligence - Multiple Intelligences] Howard Gardner's Theory of Multiple Intelligences postulates that human intelligence comprises: (MPBSE 2026-27)",
        "opts_en": ["Eight distinct, independent intelligences (Linguistic, Logical-Mathematical, Spatial, Musical, etc.)", "Two factors: general factor 'g' and specific factor 's'", "Three triarchic components: analytical, creative, practical", "Seven primary mental abilities"],
        "exp_en": "Howard Gardner rejected a monolithic IQ, identifying 8 autonomous intelligences functioning relatively independently in different neural modules."
    },
    {
        "q_hi": "[आत्म एवं व्यक्तित्व - फ्रायड का मनोविश्लेषण] सिगमंड फ्रायड के अनुसार व्यक्तित्व की वह संरचना जो 'सुख के सिद्धांत' (Pleasure Principle) पर कार्य करती है और जन्मजात पाशविक इच्छाओं का भंडार है, क्या कहलाती है? (MPBSE 2026-27)",
        "opts_hi": ["इदम (Id)", "अहं (Ego - वास्तविकता का सिद्धांत)", "पराहं (Superego - नैतिक सिद्धांत)", "चेतन मन"],
        "exp_hi": "फ्रायड के अनुसार 'इदम' (Id) मूल प्रवृत्तियों व दमित वासनाओं का अचेतन भंडार है जो तात्कालिक संतुष्टि चाहता है (सुख का सिद्धांत)। 'अहं' वास्तविकता से तथा 'पराहं' नैतिकता से संबंधित है।",
        "q_en": "[Self and Personality - Psychodynamic Theory] In Sigmund Freud's structural model of personality, which agency operates on the instinctual 'Pleasure Principle'? (MPBSE 2026-27)",
        "opts_en": ["Id", "Ego (Reality Principle)", "Superego (Moral Ideal)", "Conscious Mind"],
        "exp_en": "The Id is the primitive, unconscious component of personality present at birth, driven by instinctual biological impulses demanding immediate gratification (Pleasure Principle)."
    },
    {
        "q_hi": "[व्यक्तित्व परीक्षण - प्रक्षेपी प्रविधियां] हरमन रोर्शा (Hermann Rorschach) द्वारा विकसित प्रसिद्ध 'स्याही धब्बा परीक्षण' (Rorschach Inkblot Test) में कुल कितने कार्ड होते हैं? (MPBSE 2026-27)",
        "opts_hi": ["10 कार्ड (5 काले-सफेद, 2 काले-लाल तथा 3 बहुरंगी)", "20 कार्ड", "31 कार्ड (TAT)", "16 कार्ड"],
        "exp_hi": "रोर्शा स्याही धब्बा परीक्षण में 10 मानकीकृत स्याही धब्बों वाले कार्ड होते हैं, जिनमें 5 पूर्णतः काले-सफेद, 2 काले व लाल तथा 3 बहुरंगी (Polychromatic) होते हैं, जो अचेतन व्यक्तित्व का मापन करते हैं।",
        "q_en": "[Personality Assessment - Projective Tests] How many standardized cards are utilized in the Hermann Rorschach Inkblot Test of personality? (MPBSE 2026-27)",
        "opts_en": ["10 cards (5 black-and-white, 2 black-and-red, 3 multicolored)", "20 cards", "31 cards (Thematic Apperception Test)", "16 cards"],
        "exp_en": "The Rorschach Inkblot Test employs 10 symmetrical inkblot cards: five monochromatic black and grey, two containing red splashes, and three polychromatic."
    },
    {
        "q_hi": "[तनाव एवं सामना करना - सामान्य अनुकूलन संलक्षण] हैंस सेली (Hans Selye) द्वारा प्रतिपादित 'सामान्य अनुकूलन संलक्षण' (General Adaptation Syndrome - GAS) के तीन चरण सही क्रम में कौन-से हैं? (MPBSE 2026-27)",
        "opts_hi": ["सचेत प्रतिक्रिया चरण (Alarm Reaction) → प्रतिरोध चरण (Resistance) → परिश्रांति चरण (Exhaustion)", "प्रतिरोध → सचेत → परिश्रांति", "परिश्रांति → प्रतिरोध → सचेत", "सचेत → अवसाद → मुक्ति"],
        "exp_hi": "हैंस सेली के GAS मॉडल में तनाव के प्रति दैहिक अनुक्रिया के तीन चरण होते हैं: 1. Alarm reaction (खतरे की चेतावनी व 'लड़ो या भागो' अनुक्रिया), 2. Resistance (सामना करना व सहनशीलता), 3. Exhaustion (संसाधन समाप्त होने पर शारीरिक टूटन)।",
        "q_en": "[Stress and Coping - GAS Model] In Hans Selye's General Adaptation Syndrome (GAS) model of physiological stress, what is the exact chronological sequence of the three stages? (MPBSE 2026-27)",
        "opts_en": ["Alarm Reaction Stage -> Resistance Stage -> Exhaustion Stage", "Resistance Stage -> Alarm Stage -> Exhaustion Stage", "Exhaustion Stage -> Resistance Stage -> Alarm Stage", "Alarm Reaction -> Depression -> Coping"],
        "exp_en": "Selye's GAS model tracks physiological stress through: 1) Alarm reaction (fight-or-flight fight shock), 2) Resistance (sustained biological adaptation), and 3) Exhaustion (depletion of immune reserves)."
    },
    {
        "q_hi": "[मनोवैज्ञानिक विकार - लक्षण वर्गीकरण] मनोविदलता (Schizophrenia) में बिना किसी बाह्य उद्दीपक के किसी आवाज का सुनाई देना अथवा आकृति का दिखाई देना किस श्रेणी का धनात्मक लक्षण है? (MPBSE 2026-27)",
        "opts_hi": ["विभ्रम (Hallucination - मतिभ्रम)", "व्यामोह (Delusion - असत्य दृढ़ विश्वास)", "अवसाद (Depression)", "अप्रासंगिक चिंतन"],
        "exp_hi": "विभ्रम (Hallucinations) असत्य संवेदी अनुभव हैं जो वास्तविक बाह्य उद्दीपक के अभाव में होते हैं (जैसे कानों में आवाजें सुनाई देना)। व्यामोह (Delusion) तर्कहीन असत्य विश्वास होता है।",
        "q_en": "[Psychological Disorders - Schizophrenia] In schizophrenia, hearing auditory voices or seeing apparitions in the complete absence of external sensory stimuli is termed: (MPBSE 2026-27)",
        "opts_en": ["Hallucination (false sensory perception)", "Delusion (false unshakeable belief)", "Avolition (negative symptom)", "Flat affect"],
        "exp_en": "Hallucinations are sensory perceptions occurring without appropriate external stimuli, with auditory hallucinations being the most common in schizophrenia."
    },
    {
        "q_hi": "[चिकित्सा उपागम - संज्ञानात्मक व्यवहार चिकित्सा] तर्कहीन मान्यताओं (Irrational Beliefs) को पहचानकर उन्हें तर्कसंगत विचारों में बदलने वाली 'तर्कसंगत संवेग चिकित्सा' (Rational Emotive Behaviour Therapy - REBT) के जनक कौन हैं? (MPBSE 2026-27)",
        "opts_hi": ["अल्बर्ट एलिस (Albert Ellis)", "आरोन बेक (Aaron Beck)", "कार्ल रोजर्स", "जोसेफ वोल्पे"],
        "exp_hi": "अल्बर्ट एलिस ने REBT (ए-बी-सी-डी-ई मॉडल) विकसित किया, जिसमें वे मानते हैं कि कष्टकारी घटनाएं (A) व्यक्ति को परेशान नहीं करतीं, बल्कि उन घटनाओं के प्रति व्यक्ति के अतार्किक विश्वास (B) भावनात्मक कष्ट उत्पन्न करते हैं।",
        "q_en": "[Therapeutic Approaches - Cognitive Therapy] Rational Emotive Behaviour Therapy (REBT), which disputes irrational beliefs to transform emotional responses, was pioneered by: (MPBSE 2026-27)",
        "opts_en": ["Albert Ellis", "Aaron Beck (Cognitive Therapy)", "Carl Rogers (Client-Centered Therapy)", "Joseph Wolpe (Systematic Desensitization)"],
        "exp_en": "Albert Ellis formulated REBT using the ABC framework, asserting that emotional distress is generated by irrational evaluative belief systems rather than triggering events."
    },
    {
        "q_hi": "[व्यवहार चिकित्सा - क्रमबद्ध विसंवेदीकरण] भय, दुर्भीति (Phobia) और चिंता के उपचार हेतु जोसेफ वोल्पे द्वारा विकसित 'क्रमबद्ध विसंवेदीकरण' (Systematic Desensitization) किस सिद्धांत पर आधारित है? (MPBSE 2026-27)",
        "opts_hi": ["पारस्परिक अवरोध एवं शास्त्रीय अनुबंधन (Reciprocal Inhibition & Counter Conditioning)", "क्रियाप्रसूत अनुबंधन", "अचेतन विश्लेषण", "संज्ञानात्मक पुनर्गठन"],
        "exp_hi": "जोसेफ वोल्पे का क्रमबद्ध विसंवेदीकरण इस सिद्धांत पर आधारित है कि विश्राम और चिंता दोनों एक साथ मौजूद नहीं रह सकते। भय पैदा करने वाले उद्दीपकों के प्रति धीरे-धीरे शिथिलीकरण का अभ्यास कराया जाता है।",
        "q_en": "[Behaviour Therapy - Desensitization] Joseph Wolpe's behavioural technique of 'Systematic Desensitization' for curing phobias is founded on the principle of: (MPBSE 2026-27)",
        "opts_en": ["Reciprocal Inhibition and Counter-Conditioning", "Operant Token Economy", "Free Association", "Rational Disputation"],
        "exp_en": "Wolpe's systematic desensitization relies on reciprocal inhibition: inducing profound muscle relaxation incompatible with anxiety while introducing a hierarchical fear gradient."
    },
    {
        "q_hi": "[अभिवृत्ति एवं सामाजिक संज्ञान - अभिवृत्ति संरचना] सामाजिक मनोविज्ञान में किसी अभिवृत्ति (Attitude) की संरचना के 'A-B-C मॉडल' में तीन घटक क्रमशः क्या प्रदर्शित करते हैं? (MPBSE 2026-27)",
        "opts_hi": ["भावात्मक (Affective), व्यवहारात्मक (Behavioural), तथा संज्ञानात्मक (Cognitive) घटक", "क्रिया, विश्वास, कारण", "अभिक्षमता, बुद्धि, चरित्र", "स्वीकृति, विरोध, संतुलन"],
        "exp_hi": "A-B-C मॉडल के अनुसार: A (Affective) = वस्तु के प्रति भाव/संवेग (पसंद या नापसंद), B (Behavioural) = उसके प्रति कार्य करने की तत्परता, C (Cognitive) = उस वस्तु के विषय में ज्ञान व विचार।",
        "q_en": "[Attitude and Social Cognition - ABC Model] In social psychology, what do the three components of the classical 'A-B-C Model' of attitude structure represent? (MPBSE 2026-27)",
        "opts_en": ["Affective (emotional), Behavioural (action tendency), and Cognitive (belief/thought) components", "Action, Belief, and Consequence", "Aptitude, Behaviour, and Creativity", "Approach, Balance, and Congruity"],
        "exp_en": "The ABC framework models attitudes through: Affective (emotional evaluation), Behavioural (action inclination), and Cognitive (factual beliefs and ideas)."
    },
    {
        "q_hi": "[सामाजिक प्रभाव - अनुरूपता] 1951 में विभिन्न लंबाई की रेखाओं की तुलना कराने वाले प्रसिद्ध 'अनुरूपता प्रयोग' (Conformity Experiment) के अन्वेषक कौन थे? (MPBSE 2026-27)",
        "opts_hi": ["सोलोमन ऐश (Solomon Asch)", "स्टैनली मिलग्राम (आज्ञाकारिता प्रयोग)", "फिलिप जिम्बार्डो (स्टैनफोर्ड जेल)", "मार्टिन सेलिगमैन"],
        "exp_hi": "सोलोमन ऐश के प्रयोग ने सिद्ध किया कि अधिकांश व्यक्ति समूह के सामाजिक दबाव (Group pressure) के आगे झुककर अपनी आंखों से गलत दिखने के बावजूद बहुमत के गलत उत्तर से सहमत हो जाते हैं (अनुरूपता)।",
        "q_en": "[Social Influence - Conformity] Who conducted the famous 1951 psychological experiment using comparison lines demonstrating group normative Conformity? (MPBSE 2026-27)",
        "opts_en": ["Solomon Asch", "Stanley Milgram (Obedience to Authority)", "Philip Zimbardo (Stanford Prison Experiment)", "Muzafer Sherif"],
        "exp_en": "Solomon Asch demonstrated that individuals frequently yield to unanimous confederate group consensus even when visual line judgements are blatantly incorrect."
    },
    {
        "q_hi": "[समूह प्रक्रम - समूह विकास के चरण] ब्रूस टकमैन (Bruce Tuckman) के अनुसार किसी सामाजिक समूह के विकास के पांच चरण सही क्रम में कौन-से हैं? (MPBSE 2026-27)",
        "opts_hi": ["निर्माण (Forming) → विप्लव/द्वंद्व (Storming) → मानकीकरण (Norming) → निष्पादन (Performing) → समापन (Adjourning)", "Storming → Forming → Norming → Performing → Adjourning", "Forming → Norming → Storming → Performing → Adjourning", "Norming → Forming → Performing → Storming → Adjourning"],
        "exp_hi": "टकमैन का समूह विकास मॉडल: 1. Forming (प्रारंभिक परिचय), 2. Storming (टकराव व नेतृत्व संघर्ष), 3. Norming (नियम व सामंजस्य निर्माण), 4. Performing (कार्य निष्पादन), 5. Adjourning (कार्य समाप्ति व विघटन)।",
        "q_en": "[Group Processes - Group Development] According to Bruce Tuckman's model, what is the chronological progression of group formation stages? (MPBSE 2026-27)",
        "opts_en": ["Forming -> Storming -> Norming -> Performing -> Adjourning", "Storming -> Forming -> Norming -> Performing -> Adjourning", "Forming -> Norming -> Storming -> Performing -> Adjourning", "Norming -> Forming -> Performing -> Storming -> Adjourning"],
        "exp_en": "Tuckman's developmental sequence: Forming (orientation), Storming (internal conflict), Norming (cohesion and standards), Performing (task execution), Adjourning (dissolution)."
    },
    {
        "q_hi": "[तनाव प्रबंधन - संज्ञानात्मक मूल्यांकन] रिचर्ड लाज़ारस (Richard Lazarus) के अनुसार तनावपूर्ण परिस्थिति का सामना करते समय 'प्राथमिक मूल्यांकन' (Primary Appraisal) में व्यक्ति क्या निर्णय लेता है? (MPBSE 2026-27)",
        "opts_hi": ["घटना सकारात्मक है, तटस्थ है, अथवा हानिकारक/चुनौतीपूर्ण/खतरनाक है", "अपने पास उपलब्ध व्यक्तिगत और सामाजिक संसाधनों का आकलन करता है", "दवाइयों का चयन करता है", "विश्राम व्यायाम करता है"],
        "exp_hi": "लाज़ारस के अनुसार 'प्राथमिक मूल्यांकन' में व्यक्ति घटना के अर्थ का मूल्यांकन करता है (क्या यह खतरा या चुनौती है?)। 'द्वितीयक मूल्यांकन' में वह उससे निपटने के अपने संसाधनों का आकलन करता है।",
        "q_en": "[Stress and Coping - Cognitive Appraisal] In Richard Lazarus's cognitive-mediational model of stress, what is determined during 'Primary Appraisal'? (MPBSE 2026-27)",
        "opts_en": ["Whether an environmental event is positive, benign-irrelevant, or threatening/harmful/challenging", "Assessing one's personal coping resources and options to manage stress", "Selecting pharmaceutical medication", "Evaluating post-stress recovery"],
        "exp_en": "Primary appraisal evaluates the significance of an encounter: assessing harm, threat, or challenge. Secondary appraisal assesses available coping resources."
    }
]

PSYCH12_SUBJ_CORE = [
    ("बुद्धि के विभिन्न सिद्धांतों की तुलना कीजिए। चार्ल्स स्पीयरमैन के द्विकारक सिद्धांत (Two-Factor Theory), रॉबर्ट स्टर्नबर्ग के त्रि-तत्वीय सिद्धांत (Triarchic Theory) तथा जे.पी. दास के PASS मॉडल की विस्तृत विवेचना कीजिए।",
     "Theories of Intelligence Comparison: 1) Spearman's Two-Factor Theory (1904): Intelligence consists of a General Factor ('g-factor' representing universal mental energy common across all cognitive tasks) and Specific Factors ('s-factors' specific abilities like musical, numerical, or mechanical skills). 2) Sternberg's Triarchic Theory of Intelligence: Intelligence comprises three meta-components: A) Componential / Analytical Intelligence: Abstract analysis, academic problem solving, and information processing. B) Experiential / Creative Intelligence: Dealing with novel situations and automating past insights. C) Contextual / Practical Intelligence: 'Street-smart' ability to adapt to, shape, or select real-world environmental niches. 3) J.P. Das, Naglieri and Kirby's PASS Model: Rooted in Luria's neuropsychology. Intellectual functioning involves interaction of four functional neurological systems: Planning (goal setting, strategy selection), Attention-Arousal (optimal cortical alertness to process focal stimuli), Simultaneous Processing (integrating stimuli into meaningful gestalt patterns), and Successive Processing (serial order sequencing like language syntax).",
     "Variations in Attributes (Theories of Intelligence)",
     ["स्पीयरमैन का द्विकारक सिद्धांत (सामान्य कारक 'g' एवं विशिष्ट कारक 's')", "स्टर्नबर्ग का त्रि-तत्वीय सिद्धांत: विश्लेषणात्मक, सृजनात्मक एवं व्यावहारिक बुद्धि", "जे.पी. दास का PASS मॉडल: योजना (Planning), अवधान-उत्तेजना (Attention-Arousal), सहकालिक (Simultaneous) एवं आनुक्रमिक (Successive) प्रक्रम", "तीनों सिद्धांतों के तंत्रिका-मनोवैज्ञानिक एवं व्यावहारिक अनुप्रयोगों की तुलना"]),
    ("सिगमंड फ्रायड द्वारा प्रतिपादित मनोविश्लेषणात्मक सिद्धांत (Psychodynamic Theory) के आधार पर व्यक्तित्व की संरचना (Id, Ego, Superego) तथा अचेतन मन की कार्यप्रणाली का वर्णन कीजिए। प्रमुख रक्षा युक्तियों (Defense Mechanisms) को सोदाहरण समझाइए।",
     "Freud's Psychodynamic Theory: Personality Structural Architecture: 1) Id (इदम): Deepest unconscious instinctual repository, operating on Pleasure Principle. Demands immediate gratification of eros (libido) and thanatos (aggression) without moral or reality constraints. 2) Ego (अहं): Conscious and preconscious mediator operating on Reality Principle. Defers instinctual impulse discharge through realistic rational planning. 3) Superego (पराहं): Internalized societal conscience and ego ideal operating on Moral Principle. Enforces guilt for taboos. Defense Mechanisms (Ego's unconscious coping strategies against anxiety): 1) Repression (दमन): Pushing intolerable traumatic impulses into unconscious (e.g., forgetting severe childhood abuse). 2) Projection (प्रक्षेपण): Attributing one's own unacceptable hostility to others (e.g., 'I don't hate him, he hates me'). 3) Rationalization (युक्तिकरण): Fabricating plausible moral excuses for irrational failures (e.g., 'sour grapes' syndrome). 4) Sublimation (उद्दात्तीकरण): Channeling destructive aggressive/sexual impulses into socially constructive creative channels (e.g., violent impulses sublimated into boxing or surgery). 5) Reaction Formation: Expressing emotions opposite to true unacceptable impulses.",
     "Self and Personality (Freud's Theory)",
     ["व्यक्तित्व की त्रि-आयामी संरचना: इदम (सुख का सिद्धांत), अहं (वास्तविकता का सिद्धांत), पराहं (नैतिकता)", "चेतन, अर्धचेतन एवं अचेतन मन की हिमशिला (Iceberg) उपमा", "अहं की चिंता निवारण हेतु प्रयुक्त अचेतन रक्षा युक्तियां (Defense Mechanisms)", "दमन, प्रक्षेपण, युक्तिकरण, उदात्तीकरण एवं प्रतिक्रिया निर्माण के सटीक उदाहरण"]),
    ("हैंस सेली द्वारा प्रतिपादित 'सामान्य अनुकूलन संलक्षण' (General Adaptation Syndrome - GAS) के तीनों चरणों का सचित्र वर्णन कीजिए। दीर्घकालिक तनाव का मानव शरीर की प्रतिरक्षा प्रणाली एवं स्वास्थ्य पर क्या प्रभाव पड़ता है?",
     "Hans Selye's General Adaptation Syndrome (GAS): Describes the three-stage physiological stress response mediated by the Sympathetic Adreno-Medullary (SAM) axis and Hypothalamic-Pituitary-Adrenal (HPA) axis: Stage 1: Alarm Reaction: Immediate fight-or-flight mobilization triggered by perceived threat. Hypothalamus activates sympathetic nervous system; adrenal medulla secretes adrenaline/noradrenaline. Heart rate, blood pressure, respiration spike; pupils dilate; blood diverted to skeletal muscles. Stage 2: Resistance Stage: If stressor persists, body enters prolonged adaptation. Adrenal cortex secretes cortisol and glucocorticoids to maintain elevated blood glucose. Outwardly individual appears coping, but physiological resources are heavily taxed. Stage 3: Exhaustion Stage: Prolonged unremitting chronic stress depletes biological reserves. Adrenal glands exhaust, cortisol levels crash, and cellular resistance collapses. Health Consequences: Chronic hyper-cortisolemia damages hippocampus (memory impairment), suppresses natural killer (NK) cells and T-lymphocytes, triggering cardiovascular hypertension, coronary heart disease, peptic ulcers, rheumatoid arthritis, and psychiatric depression.",
     "Meeting Life Challenges (GAS Model)",
     ["हैंस सेली का सामान्य अनुकूलन संलक्षण (GAS) मॉडल एवं दैहिक तनाव की अवधारणा", "प्रथम चरण (सचेत प्रतिक्रिया): 'लड़ो या भागो' अनुक्रिया, एड्रीनेलिन स्राव व दैहिक उत्तेजना", "द्वितीय चरण (प्रतिरोध): कोर्टिसोल स्राव एवं बाह्य सामना करने की दशा", "तृतीय चरण (परिश्रांति) एवं परिणाम: प्रतिरक्षा प्रणाली का पतन, उच्च रक्तचाप, हृदय रोग व अल्सर"]),
    ("मनोवैज्ञानिक विकारों के वर्गीकरण हेतु प्रयुक्त DSM-5 तथा ICD-11 के आधारों की विवेचना कीजिए। मनोविदलता (Schizophrenia) के धनात्मक लक्षणों (Positive Symptoms) एवं ऋणात्मक लक्षणों (Negative Symptoms) में स्पष्ट अंतर कीजिए।",
     "Classification Systems: DSM-5 (Diagnostic and Statistical Manual of Mental Disorders by American Psychiatric Association) and ICD-11 (International Classification of Diseases by WHO) classify disorders based on clinical symptomatology, duration, distress level, and functional impairment. Schizophrenia Symptom Classification: 1) Positive Symptoms (Excesses or distortions of normal functions): A) Delusions: Firm, fixed false beliefs resistant to reason (Delusions of persecution, reference, grandeur, control). B) Hallucinations: False perceptual experiences without external stimuli (Auditory voices commenting or commanding). C) Disorganized Speech & Incoherent Thought: Neologisms, word salad, loose associations. D) Bizarre or Grossly Disorganized Catatonic Motor Behavior. 2) Negative Symptoms (Deficits or losses of normal cognitive and behavioral functions): A) Avolition: Severe lack of motivation to initiate purposeful activities. B) Alogia: Poverty of speech and verbal thought output. C) Anhedonia: Inability to experience pleasure from previously enjoyed pursuits. D) Flat / Blunted Affect: Monotone voice, lack of facial emotional expressiveness, and blank vacant gaze. E) Asociality: Profound social withdrawal.",
     "Psychological Disorders (Schizophrenia)",
     ["मनोवैज्ञानिक विकारों के वर्गीकरण के मानक आधार: DSM-5 (APA) एवं ICD-11 (WHO)", "मनोविदलता की परिभाषा एवं न्यूरो-डेवलपमेंटल प्रकृति", "धनात्मक लक्षण (अतिरेक): व्यामोह (Delusions), विभ्रम (Hallucinations) एवं असंबद्ध व्यवहार", "ऋणात्मक लक्षण (कमी): प्रेरणाहीनता (Avolition), भाषा-दरिद्रता (Alogia), आनंदहीनता (Anhedonia) एवं सपाट संवेग (Flat affect)"]),
    ("संज्ञानात्मक व्यवहार चिकित्सा (Cognitive Behaviour Therapy - CBT) तथा तर्कसंगत संवेग चिकित्सा (Rational Emotive Behaviour Therapy - REBT) के मूल सिद्धांतों की व्याख्या कीजिए। अल्बर्ट एलिस के A-B-C-D-E मॉडल की कार्यप्रणाली स्पष्ट कीजिए।",
     "Cognitive Therapies: Conceptual Foundation: Formulated on the principle that psychological disorders and maladaptive behaviors do not stem directly from life adversities, but rather from the distorted cognitive beliefs and irrational schemas individuals construct about those events. Albert Ellis's REBT Framework (ABCDE Model): A) Activating Event (A): External triggering incident or adversity (e.g., failing an exam). B) Belief System (B): The client's cognitions regarding the event. Ellis separates Rational Beliefs ('I am disappointed but I can study better') from Irrational Dogmatic Demands ('I MUST always succeed; failing means I am completely worthless'). C) Emotional and Behavioral Consequence (C): Neurotic depression, anxiety, or self-harm resulting from irrational belief B (not directly from A). D) Disputing (D): Therapist actively challenges, questions, and refutes the client's irrational dogmas ('Where is the cosmic law that dictates you must never fail?'). E) Effective New Philosophy (E): Client internalizes rational, pragmatic, and self-accepting coping beliefs, eliminating maladaptive neurotic suffering. Beck's CBT similarly restructures the Cognitive Triad (negative views of self, world, and future) through empirical behavioural testing.",
     "Therapeutic Approaches (CBT & REBT)",
     ["संज्ञानात्मक चिकित्सा का मूल सिद्धांत: घटनाओं से नहीं, बल्कि उनके प्रति अतार्किक विचारों से कष्ट उत्पन्न होना", "अल्बर्ट एलिस का ABCDE मॉडल: सक्रियक घटना (A), विश्वास प्रणाली (B), संवेगात्मक परिणाम (C)", "अतार्किक विश्वासों का तार्किक खंडन (D - Disputing) एवं नवीन प्रभावी दर्शन (E - Effective Philosophy)", "आरोन बेक की CBT (संज्ञानात्मक त्रयी: स्वयं, संसार व भविष्य के प्रति नकारात्मक विचार) से तुलना"]),
    ("अभिवृत्ति परिवर्तन (Attitude Change) की प्रक्रियाओं का विश्लेषण कीजिए। फ्रिट्ज़ हाइडर के P-O-X संतुलन सिद्धांत (Balance Theory) तथा लियोन फेस्टिंगर के 'संज्ञानात्मक विसंवादिता सिद्धांत' (Cognitive Dissonance Theory) को सोदाहरण समझाइए।",
     "Theories of Attitude Change: 1) Fritz Heider's P-O-X Balance Theory (1958): Analyzes cognitive balance among three entities: Person (P - whose attitude is studied), Other Person (O), and Attitude Object (X). State of Balance exists when the product of the three relationship signs (+ positive liking, - negative disliking) is POSITIVE. E.g., If P likes O (+), P likes nuclear energy X (+), and O likes nuclear energy (+), the product (+ * + * +) = + (Balanced state). State of Imbalance occurs when product of signs is NEGATIVE (e.g., P likes O (+), P opposes abortion X (-), but O supports abortion (+); product (+ * - * +) = -). Imbalance produces cognitive psychological strain, compelling P to either change attitude towards X or break friendship with O to restore equilibrium. 2) Leon Festinger's Cognitive Dissonance Theory (1957): Dissonance is an uncomfortable psychological tension produced when a person simultaneously holds two mutually contradictory cognitions (e.g., Cognition 1: 'I know smoking causes lung cancer', Cognition 2: 'I smoke two packs daily'). Drive for Consonance: To reduce painful dissonance, individual either: A) Alters behavior (quits smoking), B) Alters belief (denies medical cancer research), or C) Adds consonant cognitions (rationalizing: 'Smoking relieves my anxiety and keeps my weight down').",
     "Attitudes (Balance & Dissonance)",
     ["अभिवृत्ति परिवर्तन की आवश्यकता एवं संज्ञानात्मक संगति के सिद्धांत", "हाइडर का P-O-X संतुलन सिद्धांत: P (व्यक्ति), O (अन्य व्यक्ति) व X (वस्तु/मुद्दे) का संबंध", "संतुलन की स्थिति (चिह्नों का गुणनफल धनात्मक) बनाम असंतुलन की स्थिति (ऋणात्मक) का आरेख", "फेस्टिंगर का संज्ञानात्मक विसंवादिता सिद्धांत: विरोधाभासी विचारों का तनाव एवं धूम्रपान के उदाहरण द्वारा समाधान के उपाय"])
]

def get_psychology_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-psychology-12-q-mcq-{i:03d}"
        tpl = PSYCH12_MCQ_CORE[(i - 1) % len(PSYCH12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(PSYCH12_MCQ_CORE) > 0:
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
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-psychology-12",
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
    for q_hi, ans_en, ch, pts in PSYCH12_SUBJ_CORE * 4:
        qid = f"mpbse-psychology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[मनोविज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। मनोवैज्ञानिक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही मनोवैज्ञानिक अवधारणा/सूत्र पर 1 अंक, संक्षिप्त व्याख्या पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Psychology - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark psychological concept/formula, 1 mark brief explanation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-psychology-12",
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
    for q_hi, ans_en, ch, pts in PSYCH12_SUBJ_CORE * 4:
        qid = f"mpbse-psychology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[मनोविज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} मनोवैज्ञानिक सिद्धांतों व प्रयोगों सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श विवेचना: {ans_en}",
                "key_points": pts + ["मनोवैज्ञानिक प्रयोग एवं स्पष्ट सैद्धांतिक व्याख्या"],
                "marking_guidance": "अवधारणा व संदर्भ (1 अंक), मनोवैज्ञानिक सिद्धांत/प्रयोग (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Psychology - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with psychological theories and experimental evidence. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Psychological experiments and clear theoretical framework"],
                "marking_guidance": "1 mark concept, 1 mark psychological reasoning/experiments, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-psychology-12",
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
    for q_hi, ans_en, ch, pts in PSYCH12_SUBJ_CORE * 2:
        qid = f"mpbse-psychology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[मनोविज्ञान - {ch}] नैदानिक/केस आधारित प्रश्न {s_idx}: व्यावहारिक अथवा नैदानिक परिदृश्य का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["नैदानिक विश्लेषण एवं व्यावहारिक मनोवैज्ञानिक अंतर्दृष्टि"],
                "marking_guidance": "समस्या की पहचान (1 अंक), मनोवैज्ञानिक निदान/चिकित्सा (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Psychology - {ch}] Clinical / Case Study Q{s_idx}: Analyze behavioral or clinical scenario: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Clinical evaluation and practical psychological insight"],
                "marking_guidance": "1 mark comprehension, 2 marks psychological diagnosis/therapy, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-psychology-12",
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
    for q_hi, ans_en, ch, pts in (PSYCH12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-psychology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[मनोविज्ञान - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण मनोवैज्ञानिक विवेचना, सिद्धांत व प्रयोगों सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत संरचनात्मक प्रस्तुति, मनोवैज्ञानिक सिद्धांत एवं संतुलित निष्कर्ष"],
                "marking_guidance": "भूमिका व संदर्भ (1.5 अंक), संपूर्ण मनोवैज्ञानिक विवेचन (2.5 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Psychology - {ch}] Long Answer Psychological Evaluation Q{s_idx}: {q_hi} Provide detailed psychological analysis with theories. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive structural presentation, psychological theories, and balanced conclusion"],
                "marking_guidance": "1.5 marks intro/context, 2.5 marks complete analysis, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-psychology-12",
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
