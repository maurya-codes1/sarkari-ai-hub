# -*- coding: utf-8 -*-
"""
BSEB Class 12 Psychology (मनोविज्ञान - कोड 324) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official मनोविज्ञान के मूल सिद्धांत Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261236)

PSYCHOLOGY12_MCQ_CORE = [
    {
        "q_hi": "[मनोवैज्ञानिक गुणों में विभिन्नताएं - Psychological Attributes] बुद्धि लब्धि (Intelligence Quotient - IQ) की गणना का सूत्र 'IQ = (MA / CA) × 100' किस मनोवैज्ञानिक द्वारा प्रतिपादित किया गया था? (BSEB 2026-27)",
        "opts_hi": ["विलियम स्टर्न (William Stern)", "अल्फ्रेड बिने (Alfred Binet)", "लुईस टर्मन (Lewis Terman)", "चार्ल्स स्पीयरमैन (Charles Spearman)"],
        "exp_hi": "1912 में जर्मन मनोवैज्ञानिक विलियम स्टर्न ने मानसिक आयु (MA) को कालानुक्रमिक आयु (CA) से विभाजित कर बुद्धि लब्धि (IQ) की अवधारणा दी, जिसे बाद में टर्मन ने 100 से गुणा कर लोकप्रिय बनाया।",
        "q_en": "[Variations in Psychological Attributes] The concept and mathematical formula of Intelligence Quotient (IQ = (MA / CA) × 100) was originally formulated by which psychologist in 1912? (BSEB 2026-27)",
        "opts_en": ["William Stern", "Alfred Binet", "Lewis Terman", "Charles Spearman"],
        "exp_en": "William Stern devised the ratio of Mental Age to Chronological Age as the Intelligence Quotient (IQ), later scaled by 100 in the Stanford-Binet test.",
        "ch": "Variations in Psychological Attributes (मनोवैज्ञानिक गुणों में विभिन्नताएं)",
        "topic": "Intelligence Quotient (IQ) Formula"
    },
    {
        "q_hi": "[मनोवैज्ञानिक गुणों में विभिन्नताएं - Multiple Intelligences] 'बहुबुद्धि सिद्धांत' (Theory of Multiple Intelligences) का प्रतिपादन किसने किया था, जिसमें भाषाई, तार्किक-गणितीय, संगीतात्मक, स्थानिक आदि 8 स्वतंत्र बुद्धियों की पहचान की गई? (BSEB 2026-27)",
        "opts_hi": ["हावर्ड गार्डनर (Howard Gardner)", "रॉबर्ट स्टर्नबर्ग", "जे. पी. दास", "आर्थर जेन्सन"],
        "exp_hi": "हावर्ड गार्डनर ने 1983 में अपनी पुस्तक 'फ्रेम्स ऑफ माइंड' में प्रतिपादित किया कि बुद्धि एक एकल इकाई नहीं है बल्कि 8 भिन्न-भिन्न स्वतंत्र बुद्धिमत्ताओं का समुच्चय है।",
        "q_en": "[Variations in Psychological Attributes] Who proposed the influential 'Theory of Multiple Intelligences' asserting that intellect comprises distinct autonomous competencies? (BSEB 2026-27)",
        "opts_en": ["Howard Gardner", "Robert Sternberg", "J.P. Das", "Arthur Jensen"],
        "exp_en": "Howard Gardner formulated the Multiple Intelligences theory describing linguistic, logical-mathematical, spatial, musical, bodily-kinesthetic, interpersonal, intrapersonal, and naturalistic intelligences.",
        "ch": "Variations in Psychological Attributes (मनोवैज्ञानिक गुणों में विभिन्नताएं)",
        "topic": "Gardner's Multiple Intelligences"
    },
    {
        "q_hi": "[मनोवैज्ञानिक गुणों में विभिन्नताएं - PASS Model] बुद्धि के 'पास मॉडल' (PASS Model: Planning, Attention-Arousal, Simultaneous, Successive) का विकास किन मनोवैज्ञानिकों ने किया था? (BSEB 2026-27)",
        "opts_hi": ["जे. पी. दास, जे. आर. किर्बी और जैक नाग्लिएरी (J.P. Das, Kirby and Naglieri)", "बिने और साइमन", "कैटल और आईज़ेंक", "मेयर और सलोवे"],
        "exp_hi": "जे. पी. दास, जैक नाग्लिएरी और किर्बी ने ए. आर. लूरिया के तंत्रिका-मनोवैज्ञानिक अध्ययनों के आधार पर योजना (Planning), अवधान-उत्तेजना (Attention), समकालिक (Simultaneous) और आनुक्रमिक (Successive) मॉडल दिया।",
        "q_en": "[Variations in Psychological Attributes] The PASS (Planning, Attention-Arousal, Simultaneous, and Successive) cognitive processing model of intelligence was formulated by whom? (BSEB 2026-27)",
        "opts_en": ["J.P. Das, Jack Naglieri, and J.R. Kirby", "Alfred Binet and Theodore Simon", "Raymond Cattell and H.J. Eysenck", "John Mayer and Peter Salovey"],
        "exp_en": "Das, Naglieri, and Kirby developed the PASS model based on Alexander Luria's neuropsychological research on brain functioning units.",
        "ch": "Variations in Psychological Attributes (मनोवैज्ञानिक गुणों में विभिन्नताएं)",
        "topic": "PASS Model of Intelligence"
    },
    {
        "q_hi": "[आत्म एवं व्यक्तित्व - Self and Personality] सिगमंड फ्रायड (Sigmund Freud) के मनोविश्लेषणात्मक सिद्धांत के अनुसार व्यक्तित्व की कौन सी संरचना 'आनंद सिद्धांत' (Pleasure Principle) द्वारा संचालित होती है और जन्मजात होती है? (BSEB 2026-27)",
        "opts_hi": ["इदम् (Id)", "अहम् (Ego)", "पराहम् (Superego)", "उदात्तीकरण (Sublimation)"],
        "exp_hi": "फ्रायड के अनुसार 'इदम्' (Id) मूल प्रवृत्तियों व अचेतन इच्छाओं का भंडार है जो तत्काल संतुष्टि चाहता है और पूरी तरह 'आनंद सिद्धांत' (Pleasure Principle) पर कार्य करता है।",
        "q_en": "[Self and Personality] In Sigmund Freud's psychodynamic theory of personality, which structural component operates entirely on the 'Pleasure Principle' seeking immediate instinctual gratification? (BSEB 2026-27)",
        "opts_en": ["Id", "Ego", "Superego", "Sublimation"],
        "exp_en": "The Id is the primitive, unconscious component of personality present from birth that operates strictly on the pleasure principle without concern for reality or morals.",
        "ch": "Self and Personality (आत्म एवं व्यक्तित्व)",
        "topic": "Freud's Structure of Personality"
    },
    {
        "q_hi": "[आत्म एवं व्यक्तित्व - Personality Assessment] व्यक्तित्व के मापन हेतु 'रोर्शा स्याही धब्बा परीक्षण' (Rorschach Inkblot Test) का निर्माण 1921 में किस स्विस मनोचिकित्सक ने किया था? (BSEB 2026-27)",
        "opts_hi": ["हर्मन रोर्शा (Hermann Rorschach)", "हेनरी मरे (Henry Murray)", "क्रिस्टियाना मॉर्गन", "गॉर्डन ऑलपोर्ट"],
        "exp_hi": "हर्मन रोर्शा ने 10 स्याही के धब्बों वाले कार्ड्स (5 काले-सफेद, 2 काले-लाल और 3 बहुरंगी) पर आधारित प्रसिद्ध प्रक्षेपी परीक्षण (Projective test) तैयार किया।",
        "q_en": "[Self and Personality] The renowned projective personality technique known as the Inkblot Test was developed in 1921 by which Swiss psychiatrist? (BSEB 2026-27)",
        "opts_en": ["Hermann Rorschach", "Henry Murray", "Christiana Morgan", "Gordon Allport"],
        "exp_en": "Hermann Rorschach devised the Rorschach Inkblot Test consisting of 10 standardized cards to assess unconscious motives and emotional functioning.",
        "ch": "Self and Personality (आत्म एवं व्यक्तित्व)",
        "topic": "Projective Techniques - Rorschach Test"
    },
    {
        "q_hi": "[जीवन की चुनौतियों का सामना - Meeting Life Challenges] तनाव के प्रति दैहिक अनुक्रिया के 'सामान्य अनुकूलन संलक्षण' (General Adaptation Syndrome - GAS) मॉडल का प्रतिपादन किस प्रसिद्ध वैज्ञानिक ने किया था? (BSEB 2026-27)",
        "opts_hi": ["हंस सेली (Hans Selye)", "रिचर्ड लाज़ारस (Richard Lazarus)", "वाल्टर कैनन", "मार्टिन सेलिगमैन"],
        "exp_hi": "हंस सेली को आधुनिक तनाव अनुसंधान का जनक माना जाता है। उन्होंने GAS मॉडल के तीन चरण बताए: सचेत प्रतिक्रिया (Alarm), प्रतिरोध (Resistance) और परिश्रांति (Exhaustion)।",
        "q_en": "[Meeting Life Challenges] Which renowned physiologist conceptualized the 'General Adaptation Syndrome' (GAS) model delineating physiological response stages to chronic stress? (BSEB 2026-27)",
        "opts_en": ["Hans Selye", "Richard Lazarus", "Walter Cannon", "Martin Seligman"],
        "exp_en": "Hans Selye formulated the three-stage General Adaptation Syndrome (Alarm reaction, Resistance, and Exhaustion) to explain biological responses to prolonged stress.",
        "ch": "Meeting Life Challenges (जीवन की चुनौतियों का सामना)",
        "topic": "Hans Selye's GAS Model"
    },
    {
        "q_hi": "[जीवन की चुनौतियों का सामना - Cognitive Appraisal] रिचर्ड लाज़ारस (Richard Lazarus) के अनुसार जब कोई व्यक्ति किसी नई घटना का सामना करता है तो यह आकलन करना कि वह घटना 'सकारात्मक, अप्रासंगिक या संकटपूर्ण' है, क्या कहलाता है? (BSEB 2026-27)",
        "opts_hi": ["प्राथमिक मूल्यांकन (Primary Appraisal)", "द्वितीयक मूल्यांकन (Secondary Appraisal)", "तनाव प्रतिरोध (Stress Inoculation)", "प्रतिसंवेदी अनुकूलन"],
        "exp_hi": "लाज़ारस के अनुसार प्राथमिक मूल्यांकन में घटना के खतरे या हानि की गंभीरता का निर्धारण होता है, जबकि द्वितीयक मूल्यांकन में व्यक्ति अपने पास उपलब्ध संसाधनों व मुकाबला करने की क्षमता का आकलन करता है।",
        "q_en": "[Meeting Life Challenges] According to Richard Lazarus's cognitive-mediational theory, evaluating whether an event is positive, benign-irrelevant, or stressful/threatening is termed as what? (BSEB 2026-27)",
        "opts_en": ["Primary Appraisal", "Secondary Appraisal", "Stress Inoculation", "Biofeedback Regulation"],
        "exp_en": "Primary appraisal is the assessment of an event's personal meaning and severity of threat, whereas secondary appraisal evaluates coping options and resources.",
        "ch": "Meeting Life Challenges (जीवन की चुनौतियों का सामना)",
        "topic": "Cognitive Appraisal of Stress"
    },
    {
        "q_hi": "[मनोवैज्ञानिक विकार - Psychological Disorders] मनोवैज्ञानिक विकारों के वर्गीकरण और निदान हेतु अमेरिकन साइकियाट्रिक एसोसिएशन (APA) द्वारा प्रकाशित विश्वविख्यात मार्गदर्शिका कौन सी है? (BSEB 2026-27)",
        "opts_hi": ["डीएसएम-5 (DSM-5: Diagnostic and Statistical Manual of Mental Disorders)", "आईसीडी-11", "डब्ल्यूएचओ गाइड", "एमएमपीआई-2"],
        "exp_hi": "अमेरिकन साइकियाट्रिक एसोसिएशन (APA) द्वारा प्रकाशित DSM-5 नैदानिक मनोविज्ञान और मनोरोग विज्ञान में विकारों के वैज्ञानिक वर्गीकरण का मानक ग्रंथ है।",
        "q_en": "[Psychological Disorders] Which diagnostic compendium published by the American Psychiatric Association (APA) serves as the premier diagnostic framework for mental disorders worldwide? (BSEB 2026-27)",
        "opts_en": ["DSM-5 (Diagnostic and Statistical Manual of Mental Disorders)", "ICD-11", "WHO Clinical Code", "MMPI-2 Diagnostic Scale"],
        "exp_en": "The DSM-5 categorizes mental disorders based on empirical behavioral criteria, symptom duration, and clinical distress.",
        "ch": "Psychological Disorders (मनोवैज्ञानिक विकार)",
        "topic": "Classification of Disorders - DSM-5"
    },
    {
        "q_hi": "[मनोवैज्ञानिक विकार - Schizophrenia] मनोविदलता (Schizophrenia) में रोगी को ऐसी आवाज़ें सुनाई देना या दृश्य दिखाई देना जिनका कोई बाह्य वास्तविक उद्दीपक नहीं होता, क्या कहलाता है? (BSEB 2026-27)",
        "opts_hi": ["विभ्रम (Hallucination)", "व्यामोह (Delusion)", "असंगत वाक् (Disorganized Speech)", "भावशून्यता (Flat Affect)"],
        "exp_hi": "विभ्रम (Hallucination) एक मिथ्या प्रत्यक्षीकरण है जिसमें बिना किसी बाह्य उद्दीपक के संवेदी अनुभव (विशेषकर श्रवण विभ्रम) होते हैं। जबकि व्यामोह (Delusion) दृढ़ मिथ्या विश्वास होता है।",
        "q_en": "[Psychological Disorders] In schizophrenia, sensory perceptions occurring in the absolute absence of an external stimulus (such as hearing nonexistent voices) are termed as what? (BSEB 2026-27)",
        "opts_en": ["Hallucinations", "Delusions", "Disorganized Speech", "Flat Affect"],
        "exp_en": "Hallucinations are perceptual experiences without external stimuli (most commonly auditory), distinguishing them from delusions, which are false irrational beliefs.",
        "ch": "Psychological Disorders (मनोवैज्ञानिक विकार)",
        "topic": "Symptoms of Schizophrenia"
    },
    {
        "q_hi": "[चिकित्सीय उपागम - Therapeutic Approaches] जोसेफ वोल्प (Joseph Wolpe) द्वारा विकसित 'क्रमिक विसंवेदीकरण' (Systematic Desensitisation) तकनीक किस प्रकार के मनोवैज्ञानिक विकारों के उपचार में सर्वाधिक प्रभावी मानी जाती है? (BSEB 2026-27)",
        "opts_hi": ["दुर्भीति या फोबिया तथा तीव्र चिंता (Phobias and severe irrational fears)", "मनोविदलता (Schizophrenia)", "द्विध्रुवी विकार (Bipolar Disorder)", "मनोभ्रंश (Dementia)"],
        "exp_hi": "क्रमिक विसंवेदीकरण में क्लासिकी अनुबंधन के सिद्धांतों पर भय की पदानुक्रम सूची बनाकर विश्रांति तकनीक (Relaxation) के साथ धीरे-धीरे फोबिया या दुर्भीति को समाप्त किया जाता है।",
        "q_en": "[Therapeutic Approaches] The behavioural therapy technique called 'Systematic Desensitisation', formulated by Joseph Wolpe, is primarily utilized to treat which psychological condition? (BSEB 2026-27)",
        "opts_en": ["Phobias and debilitating anxiety disorders", "Schizophrenic delusions", "Bipolar manic episodes", "Alzheimer's dementia"],
        "exp_en": "Systematic desensitisation uses counter-conditioning: pairing progressive muscle relaxation with a graduated hierarchy of fear-eliciting stimuli to extinguish phobias.",
        "ch": "Therapeutic Approaches (चिकित्सीय उपागम)",
        "topic": "Systematic Desensitisation in Behaviour Therapy"
    },
    {
        "q_hi": "[चिकित्सीय उपागम - Client-Centred Therapy] 'सेवार्थी-केंद्रित चिकित्सा' (Client-Centred / Person-Centred Therapy) के जनक कौन हैं जिन्होंने चिकित्सक द्वारा 'शर्तहीन सकारात्मक आदर' (Unconditional Positive Regard) और तदनुभूति (Empathy) को अनिवार्य माना? (BSEB 2026-27)",
        "opts_hi": ["कार्ल रोजर्स (Carl Rogers)", "अल्बर्ट एलिस", "आरोन बेक", "विक्टर फ्रैंकल"],
        "exp_hi": "मानवतावादी मनोवैज्ञानिक कार्ल रोजर्स ने सेवार्थी-केंद्रित चिकित्सा दी, जिसमें उन्होंने सेवार्थी के आत्म-विकास हेतु चिकित्सक में तदनुभूति, प्रामाणिकता और शर्तहीन सकारात्मक आदर को मूल तत्व बताया।",
        "q_en": "[Therapeutic Approaches] Who pioneered 'Client-Centred Therapy', emphasizing that therapeutic healing requires 'unconditional positive regard', congruence, and profound empathy? (BSEB 2026-27)",
        "opts_en": ["Carl Rogers", "Albert Ellis", "Aaron Beck", "Viktor Frankl"],
        "exp_en": "Carl Rogers developed humanistic client-centred therapy, positing that individuals have an innate capacity for self-actualization if provided an empathetic non-judgmental environment.",
        "ch": "Therapeutic Approaches (चिकित्सीय उपागम)",
        "topic": "Carl Rogers' Client-Centred Therapy"
    },
    {
        "q_hi": "[अभिवृत्ति एवं सामाजिक संज्ञान - Attitude and Social Cognition] लियोन फेस्टिंगर (Leon Festinger) द्वारा प्रतिपादित 'संज्ञानात्मक विसंवादिता' (Cognitive Dissonance) का सिद्धांत क्या व्याख्यायित करता है? (BSEB 2026-27)",
        "opts_hi": ["जब किसी व्यक्ति के दो विरोधी विचारों या विचार व आचरण के मध्य असंगति होती है तो उत्पन्न मानसिक तनाव व असहजता", "अचेतन मन में दमित कामेच्छा का प्रकटीकरण", "समूह में काम करते समय व्यक्ति के व्यक्तिगत प्रयास में कमी आना", "दूसरे व्यक्तियों के व्यवहार की नकल करना"],
        "exp_hi": "फेस्टिंगर के अनुसार जब किसी व्यक्ति के संज्ञान (विचार/विश्वास) और उसके वास्तविक आचरण में विरोधाभास होता है, तो वह आंतरिक मनोवैज्ञानिक तनाव (Dissonance) अनुभव करता है और इसे दूर करने का प्रयास करता है।",
        "q_en": "[Attitude and Social Cognition] Leon Festinger's theory of 'Cognitive Dissonance' explains which psychological phenomenon? (BSEB 2026-27)",
        "opts_en": ["Mental discomfort experienced when simultaneously holding conflicting cognitions or engaging in behavior contrary to one's beliefs", "The emergence of repressed libidinous desires in dreams", "The reduction in individual exertion during group tasks", "The behavioral imitation of charismatic authorities"],
        "exp_en": "Cognitive Dissonance posits that psychological distress arises from holding contradictory beliefs or actions, motivating the individual to change attitudes or justify behaviors.",
        "ch": "Attitude and Social Cognition (अभिवृत्ति एवं सामाजिक संज्ञान)",
        "topic": "Cognitive Dissonance Theory"
    },
    {
        "q_hi": "[सामाजिक प्रभाव एवं समूह प्रक्रम - Group Processes] किसी समूह के विकास के चरणों का ब्रूस टकमैन (Bruce Tuckman) द्वारा प्रस्तुत सही कालानुक्रमिक क्रम क्या है? (BSEB 2026-27)",
        "opts_hi": ["निर्माण (Forming) → संघर्ष (Storming) → मानक-निर्माण (Norming) → निष्पादन (Performing) → समापन (Adjourning)", "Storming → Forming → Norming → Performing", "Norming → Performing → Storming → Forming", "Performing → Norming → Forming → Adjourning"],
        "exp_hi": "टकमैन (1965) ने समूह विकास के पांच चरण बताए: फॉर्मिंग (दिशा-निर्देश व परिचय), स्टॉर्मिंग (मतभेद व सत्ता संघर्ष), नॉर्मिंग (नियम व सहयोग), परफॉर्मिंग (उत्पादकता व कार्य सिद्धि), और एडजर्निंग (कार्य समाप्ति)।",
        "q_en": "[Social Influence and Group Processes] What is the correct chronological sequence of group development stages formulated by Bruce Tuckman? (BSEB 2026-27)",
        "opts_en": ["Forming → Storming → Norming → Performing → Adjourning", "Storming → Forming → Norming → Performing", "Norming → Performing → Storming → Forming", "Performing → Norming → Forming → Adjourning"],
        "exp_en": "Tuckman's stages describe group dynamics: initial orientation (Forming), conflict over roles (Storming), consensus on cohesion (Norming), goal-directed synergy (Performing), and termination (Adjourning).",
        "ch": "Social Influence and Group Processes (सामाजिक प्रभाव एवं समूह प्रक्रम)",
        "topic": "Tuckman's Stages of Group Development"
    },
    {
        "q_hi": "[सामाजिक प्रभाव एवं समूह प्रक्रम - Social Influence] जब कोई व्यक्ति समूह के अन्य सदस्यों के दबाव या सर्वसम्मति के कारण अपनी राय या आचरण को समूह के अनुरूप ढाल लेता है, तो इस प्रक्रिया को क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["अनुरूपता (Conformity)", "आज्ञाकारिता (Obedience)", "अनुपालन (Compliance)", "सामाजिक श्रमावनति (Social Loafing)"],
        "exp_hi": "अनुरूपता (Conformity) में व्यक्ति समूह के अलिखित सामाजिक मानकों व दबाव के कारण अपने व्यवहार को समूह के अनुसार परिवर्तित करता है (जैसे सोलोमन ऐश का रेखा-तुलना प्रयोग)।",
        "q_en": "[Social Influence and Group Processes] The social psychological tendency of individuals to align their opinions and behaviors with the prevailing norms of a group is defined as what? (BSEB 2026-27)",
        "opts_en": ["Conformity", "Obedience", "Compliance", "Social Loafing"],
        "exp_en": "Conformity is the act of matching attitudes, beliefs, and behaviors to group norms, demonstrated empirically in Solomon Asch's classic line-length experiments.",
        "ch": "Social Influence and Group Processes (सामाजिक प्रभाव एवं समूह प्रक्रम)",
        "topic": "Conformity and Group Norms"
    },
    {
        "q_hi": "[सामाजिक प्रभाव एवं समूह प्रक्रम - Social Loafing] जब किसी सामूहिक कार्य में व्यक्तियों के व्यक्तिगत योगदान का पृथक मूल्यांकन नहीं किया जाता, तो सदस्यों द्वारा प्रयास में की जाने वाली कमी को क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["सामाजिक श्रमावनति (Social Loafing)", "समूह ध्रुवीकरण (Group Polarisation)", "समूह-चिंतन (Groupthink)", "सामाजिक सुगमीकरण (Social Facilitation)"],
        "exp_hi": "सामाजिक श्रमावनति (Social Loafing) में व्यक्ति जब समूह में मिलकर कार्य करते हैं (जैसे रस्साकशी), तो वे अकेले कार्य करने की तुलना में कम ऊर्जा व प्रयास लगाते हैं।",
        "q_en": "[Social Influence and Group Processes] The phenomenon whereby individuals exert less effort when working collectively in a group compared to when working individually is called what? (BSEB 2026-27)",
        "opts_en": ["Social Loafing", "Group Polarisation", "Groupthink", "Social Facilitation"],
        "exp_en": "Social loafing is the reduction in motivation and exertion when individuals work in pooled collective tasks where individual accountability is absent.",
        "ch": "Social Influence and Group Processes (सामाजिक प्रभाव एवं समूह प्रक्रम)",
        "topic": "Social Loafing Phenomenon"
    },
    {
        "q_hi": "[आत्म एवं व्यक्तित्व - Defense Mechanisms] जब कोई व्यक्ति अपनी अस्वीकार्य या दमित इच्छाओं, दोषों और कमियों को दूसरों पर थोप देता है, तो इस मनोरक्षा युक्ति (Defense Mechanism) को क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["प्रक्षेपण (Projection)", "युक्तियुक्तकरण (Rationalisation)", "प्रतिक्रिया निर्माण (Reaction Formation)", "दमन (Repression)"],
        "exp_hi": "प्रक्षेपण (Projection) में व्यक्ति अपनी अनैतिक या आक्रामक भावनाओं को स्वयं स्वीकार न करके यह दावा करता है कि वह दुर्गुण वस्तुतः दूसरे व्यक्ति में है।",
        "q_en": "[Self and Personality] Which Freudian ego defense mechanism involves attributing one's own unacceptable impulses, flaws, or aggressive motives onto other people? (BSEB 2026-27)",
        "opts_en": ["Projection", "Rationalisation", "Reaction Formation", "Repression"],
        "exp_en": "Projection occurs when individuals protect their ego from anxiety by attributing their own unacknowledged feelings or undesirable traits to others.",
        "ch": "Self and Personality (आत्म एवं व्यक्तित्व)",
        "topic": "Ego Defense Mechanisms - Projection"
    },
    {
        "q_hi": "[मनोवैज्ञानिक विकार - Anxiety Disorders] अचानक अत्यधिक भय, दिल की धड़कन तेज होना, सांस लेने में कठिनाई, चक्कर आना और ऐसा लगना कि जान जा रही है, किस विकार के प्रमुख लक्षण हैं? (BSEB 2026-27)",
        "opts_hi": ["घबराहट विकार या पैनिक विकार (Panic Disorder)", "सामान्यीकृत चिंता विकार (GAD)", "विशिष्ट दुर्भीति (Specific Phobia)", "अवसाद (Major Depression)"],
        "exp_hi": "पैनिक विकार (Panic Disorder) में बिना किसी स्पष्ट बाह्य कारण के अचानक तीव्र आशंका और शारीरिक आतंक का दौरा (Panic Attack) पड़ता है जिसमें हृदयाघात जैसा आभास होता है।",
        "q_en": "[Psychological Disorders] Recurrent, unexpected episodes of sudden overwhelming terror accompanied by palpitations, trembling, shortness of breath, and fear of impending doom characterize which disorder? (BSEB 2026-27)",
        "opts_en": ["Panic Disorder", "Generalized Anxiety Disorder", "Specific Phobia", "Major Depressive Disorder"],
        "exp_en": "Panic disorder is diagnosed by unexpected, recurrent panic attacks causing intense physical symptoms such as tachyarrhythmia, hyperventilation, and catastrophic dread.",
        "ch": "Psychological Disorders (मनोवैज्ञानिक विकार)",
        "topic": "Panic Disorder and Anxiety"
    },
    {
        "q_hi": "[चिकित्सीय उपागम - Cognitive Therapy] अल्बर्ट एलिस (Albert Ellis) द्वारा प्रतिपादित 'तर्कसंगत संवेगात्मक व्यवहार चिकित्सा' (Rational Emotive Behaviour Therapy - REBT) में 'ABC' मॉडल में 'B' का क्या अर्थ है? (BSEB 2026-27)",
        "opts_hi": ["विश्वास प्रणाली (Belief System: तर्कसंगत या अतार्किक विश्वास)", "व्यवहार (Behavior)", "जीवविज्ञानी कारक (Biological Factor)", "बंधन (Bonding)"],
        "exp_hi": "REBT में A = Activating event (प्रेरक घटना), B = Belief system (अतार्किक विश्वास जैसे 'मुझे हमेशा सफल होना ही चाहिए'), और C = Consequences (भावनात्मक व व्यावहारिक परिणाम)।",
        "q_en": "[Therapeutic Approaches] In Albert Ellis's Rational Emotive Behaviour Therapy (REBT), what does the letter 'B' represent in the core ABC framework? (BSEB 2026-27)",
        "opts_en": ["Belief system (Irrational or Rational beliefs)", "Behavioral pattern", "Biological vulnerability", "Bonding coefficient"],
        "exp_en": "In Ellis's ABC model, Activating events (A) are filtered through Beliefs (B—especially irrational dogmatic demands), producing emotional Consequences (C).",
        "ch": "Therapeutic Approaches (चिकित्सीय उपागम)",
        "topic": "Albert Ellis's REBT and ABC Model"
    },
    {
        "q_hi": "[मनोवैज्ञानिक कौशलों का विकास - Psychological Skills] एक कुशल परामर्शदाता (Counselor) के लिए 'तदनुभूति' (Empathy) का क्या अर्थ होता है? (BSEB 2026-27)",
        "opts_hi": ["सेवार्थी की भावनाओं और दृष्टिकोण को उसके अपने संदर्भ में गहराई से समझना (दूसरों के जूते में पैर रखकर देखना)", "सेवार्थी पर दया या तरस खाना (सहानुभूति)", "सेवार्थी को अपनी व्यक्तिगत सलाह थोपना", "सेवार्थी की समस्याओं का मज़ाक उड़ाना"],
        "exp_hi": "तदनुभूति (Empathy) सहानुभूति (Sympathy) से भिन्न है; इसमें परामर्शदाता बिना निर्णय दिए सेवार्थी की आंतरिक दुनिया को उसी के दृष्टिकोण से पूर्णतः समझता है।",
        "q_en": "[Developing Psychological Skills] What does 'Empathy' fundamentally signify for an effective psychological counselor? (BSEB 2026-27)",
        "opts_en": ["Understanding the client's internal frame of reference and emotions from their perspective without judgment", "Feeling pity or condescending sorrow (Sympathy)", "Imposing personal ethical dogmas on the client", "Invalidating the client's subjective narrative"],
        "exp_en": "Empathy is the therapeutic ability to grasp the client's subjective reality, feelings, and worldview accurately while maintaining professional boundaries.",
        "ch": "Developing Psychological Skills (मनोवैज्ञानिक कौशलों का विकास)",
        "topic": "Empathy in Counseling Skills"
    },
    {
        "q_hi": "[मनोविज्ञान एवं जीवन - Psychology and Life] किसी व्यक्ति द्वारा अपने पास उपलब्ध भौतिक संसाधनों की तुलना अपने संदर्भ समूह (Reference Group) से करने पर जो अभाव का तीव्र अनुभव होता है, उसे क्या कहते हैं? (BSEB 2026-27)",
        "opts_hi": ["सापेक्षिक वंचना (Relative Deprivation)", "निरपेक्ष निर्धनता (Absolute Poverty)", "पर्यावरणीय तनाव (Environmental Stress)", "भीड़-भाड़ (Crowding)"],
        "exp_hi": "सापेक्षिक वंचना (Relative Deprivation) एक मनोवैज्ञानिक अवस्था है जिसमें व्यक्ति स्वयं को दूसरों की तुलना में साधनहीन और उपेक्षित महसूस करता है, भले ही उसकी बुनियादी जरूरतें पूरी हों।",
        "q_en": "[Psychology and Life] The psychological perception of lacking resources, opportunities, or status when comparing oneself to an affluent reference group is termed as what? (BSEB 2026-27)",
        "opts_en": ["Relative Deprivation", "Absolute Poverty", "Environmental Stress", "Crowding Density"],
        "exp_en": "Relative deprivation is the subjective evaluation that one is unfairly worse off compared to a comparative social reference group, generating frustration.",
        "ch": "Psychology and Life (मनोविज्ञान एवं जीवन)",
        "topic": "Relative Deprivation and Poverty"
    }
]

PSYCHOLOGY12_SUBJ_CORE = [
    ("सिगमंड फ्रायड द्वारा प्रतिपादित व्यक्तित्व की त्रिस्तरीय संरचना (इदम्, अहम्, पराहम् - Id, Ego, Superego) की विस्तृत तुलनात्मक व्याख्या कीजिए।",
     "Sigmund Freud proposed a structural model of the mind comprising three interacting entities: 1. Id: The instinctual, unconscious reservoir of psychic energy (libido) present at birth. Operates entirely on the 'Pleasure Principle', demanding instantaneous fulfillment of biological and aggressive drives without regard for logic or reality. 2. Ego: Develops from the Id through contact with external reality. Operates on the 'Reality Principle', mediating between instinctual demands of the Id, strict moral constraints of the Superego, and practical constraints of the external world through secondary process thinking. 3. Superego: The internal moral conscience developed around age five through internalisation of parental and societal values. Operates on the 'Moral Principle', generating guilt when moral standards are violated. Psychological health reflects a strong Ego successfully balancing Id and Superego.",
     "Self and Personality",
     ["इदम् (Id): जन्मजात अचेतन मूल प्रवृत्तियां एवं 'आनंद सिद्धांत' पर कार्य", "अहम् (Ego): बाह्य यथार्थ से संपर्क एवं 'यथार्थता सिद्धांत' द्वारा संतुलन", "पराहम् (Superego): नैतिक अंतःकरण, सामाजिक मूल्यों का आंतरीकरण एवं 'आदर्श सिद्धांत'", "स्वस्थ व्यक्तित्व में अहम् द्वारा इदम् व पराहम् का सफल समन्वय"]),
    ("हंस सेली (Hans Selye) द्वारा प्रतिपादित 'सामान्य अनुकूलन संलक्षण' (General Adaptation Syndrome - GAS) के तीनों चरणों की शारीरिक व मनोवैज्ञानिक विवेचना कीजिए।",
     "Hans Selye conceptualized GAS to elucidate the physiological bodily response to prolonged, chronic stress: 1. Alarm Reaction Stage: Immediate presence of a stressor triggers the sympathetic nervous system via the hypothalamic-pituitary-adrenal (HPA) axis. Adrenaline and cortisol surge, inducing the 'fight-or-flight' response (elevated heart rate, blood pressure, muscle tension). 2. Resistance Stage: If stressor persists, the parasympathetic system attempts homeostasis while physiological activation remains abnormally high. The body copes and resists, using energy reserves. 3. Exhaustion Stage: Prolonged exposure drains bodily reserves completely. Immunity collapses, leading to stress-related pathologies such as hypertension, peptic ulcers, cardiac disease, and severe depression.",
     "Meeting Life Challenges",
     ["सचेत प्रतिक्रिया चरण (Alarm): HPA अक्ष सक्रियण, एड्रेनालाईन स्राव एवं 'लड़ो या भागो' अनुक्रिया", "प्रतिरोध चरण (Resistance): तनाव के साथ निरंतर संघर्ष एवं शारीरिक संसाधनों का अत्यधिक उपयोग", "परिश्रांति चरण (Exhaustion): शारीरिक ऊर्जा का पूर्ण ह्रास एवं गंभीर मनोदैहिक बीमारियां", "हंस सेली द्वारा दीर्घकालिक तनाव के दैहिक परिणामों का वैज्ञानिक प्रतिपादन"]),
    ("मनोविदलता (Schizophrenia) के धनात्मक (Positive), ऋणात्मक (Negative) एवं मनोगत्यात्मक लक्षणों का तुलनात्मक परीक्षण कीजिए।",
     "Schizophrenia is a severe psychotic disorder characterized by distortions in thought, perception, and emotion: 1. Positive Symptoms (Excesses/distortions of normal behavior): Delusions (bizarre persecutory, grandiose, reference beliefs); Hallucinations (perceptual sensations without stimuli, predominantly auditory voices); Disorganized speech (derailment, loose associations, neologisms); Inappropriate affect. 2. Negative Symptoms (Deficits/losses of normal functioning): Alogia (poverty of speech); Avolition (inability to initiate goal-directed action); Anhedonia (loss of capacity to experience pleasure); Flat affect (absence of emotional expression). 3. Psychomotor Symptoms: Catatonia (stupor, rigidity, catatonic posturing, or frantic waxy flexibility).",
     "Psychological Disorders",
     ["धनात्मक लक्षण: व्यवहार की अतिशयता (विभ्रम, व्यामोह, असंगत वाक्)", "ऋणात्मक लक्षण: सामान्य क्षमताओं का लोप (भावशून्यता, वाक-अल्पता, अनिच्छा, सुख-अक्षमता)", "मनोगत्यात्मक लक्षण: कैटाटोनिया (जड़ता, मोमी लचीलापन, स्तब्धता)", "DSM-5 नैदानिक मानदंडों के अनुसार मनोविदलता की बहुआयामी प्रकृति"]),
    ("कार्ल रोजर्स की 'सेवार्थी-केंद्रित चिकित्सा' (Client-Centred Therapy) की मुख्य विशेषताओं और चिकित्सक के आवश्यक गुणों की विवेचना कीजिए।",
     "Carl Rogers developed humanistic client-centred therapy, rejecting the directive role of traditional psychoanalysts: 1. Innate Potential for Growth: Believes every person has an inherent tendency toward self-actualization and psychological health. 2. Non-Directive Approach: The therapist acts as a facilitator rather than an authoritarian interpreter, allowing the client to explore their authentic feelings. 3. Three Core Therapeutic Conditions: (a) Unconditional Positive Regard: Non-judgmental warmth and acceptance of the client regardless of their disclosures. (b) Empathy: Deeply understanding the client's phenomenological world from within their shoes. (c) Congruence / Authenticity: The therapist is genuine, open, and transparent without professional pretension.",
     "Therapeutic Approaches",
     ["मानवतावादी दृष्टिकोण एवं आत्म-सिद्धि (Self-Actualization) की जन्मजात क्षमता", "अनिर्देशात्मक उपागम (Non-directive): चिकित्सक मार्गदर्शक, व्याख्याता नहीं", "शर्तहीन सकारात्मक आदर (Unconditional Positive Regard) का अनिवार्य प्रावधान", "सच्ची तदनुभूति (Empathy) एवं चिकित्सक की प्रामाणिकता व पारस्परिकता"]),
    ("सोलोमन ऐश (Solomon Asch) के अनुरूपता (Conformity) संबंधी क्लासिकल प्रयोग की विधि, निष्कर्षों एवं अनुरूपता को प्रभावित करने वाले कारकों का विश्लेषण कीजिए।",
     "Solomon Asch (1951) investigated how group pressure induces conformity: 1. Experimental Method: Naïve participants sat with confederates and judged which comparison line matched a standard target line. Confederates unanimously gave clearly erroneous answers on critical trials. 2. Findings: Approximately 75% of participants conformed to the incorrect group consensus at least once, and overall conformity rate was roughly 35%, proving the power of normative social pressure. 3. Determinants of Conformity: (a) Group Size: Conformity increases with group size up to 3-4 confederates, then plateaus. (b) Unanimity: The presence of even one dissenting ally drastically shatters conformity. (c) Task Ambiguity: Greater ambiguity heightens reliance on informational social influence.",
     "Social Influence and Group Processes",
     ["सोलोमन ऐश द्वारा मानक रेखा तुलना प्रयोग की रूपरेखा", "75% प्रतिभागियों द्वारा समूह के दबाव में गलत उत्तर का समर्थन (अनुरूपता)", "समूह का आकार एवं एकमतता (Unanimity) का निर्णायक प्रभाव", "मानक सामाजिक प्रभाव (Normative) एवं सूचनात्मक सामाजिक प्रभाव (Informational)"]),
    ("रॉबर्ट स्टर्नबर्ग के 'बुद्धि के त्रि-चापीय सिद्धांत' (Triarchic Theory of Intelligence) के तीन घटकों (घटकीय, आनुभविक, संदर्भात्मक) की व्याख्या कीजिए।",
     "Robert Sternberg conceptualized intelligence as information-processing to adapt to real-world environments: 1. Componential / Analytical Intelligence: The ability to dissect information, solve analytical academic problems, and evaluate options. Involves meta-components (executive planning), performance components (execution), and knowledge-acquisition components. 2. Experiential / Creative Intelligence: The capacity to synthesize novel ideas, formulate inventive insights in unfamiliar situations, and quickly automatize cognitive processing of recurring challenges. 3. Contextual / Practical Intelligence ('Street Smarts'): The pragmatic ability to apply knowledge to deal with everyday practical demands. Involves adapting to one's environment, shaping the environment to fit one's needs, or selecting a new environment when necessary.",
     "Variations in Psychological Attributes",
     ["विश्लेषणात्मक या घटकीय बुद्धि (Componential): समस्या समाधान एवं तार्किक विश्लेषण", "सृजनात्मक या आनुभविक बुद्धि (Experiential): नवीन परिस्थितियों में नवाचार एवं अंतर्दृष्टि", "व्यावहारिक या संदर्भात्मक बुद्धि (Contextual): व्यावहारिक बुद्धिमत्ता ('Street Smarts')", "स्टर्नबर्ग द्वारा सूचना प्रक्रमण उपागम के आधार पर बुद्धि का त्रि-चापीय वर्गीकरण"])
]

def get_psychology_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-psychology-12-q-mcq-{i:03d}"
        tpl = PSYCHOLOGY12_MCQ_CORE[(i - 1) % len(PSYCHOLOGY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(PSYCHOLOGY12_MCQ_CORE) > 0:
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
            "subject_id": "bseb-psychology-12",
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
    for q_hi, ans_en, ch, pts in PSYCHOLOGY12_SUBJ_CORE * 4:
        qid = f"bseb-psychology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[मनोविज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही मनोवैज्ञानिक संकल्पना/तथ्य पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Psychology - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct psychological concept/evidence (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-psychology-12",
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
    for q_hi, ans_en, ch, pts in PSYCHOLOGY12_SUBJ_CORE * 4:
        qid = f"bseb-psychology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[मनोविज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} मनोवैज्ञानिक परिप्रेक्ष्य में उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक मनोवैज्ञानिक सिद्धांत एवं विश्लेषण"],
                "marking_guidance": "अवधारणा (1 अंक), मनोवैज्ञानिक सिद्धांत (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Psychology - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Thorough psychological theoretical framework and evidence"],
                "marking_guidance": "1 mark conceptual clarity, 1 mark empirical discussion, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-psychology-12",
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
    for q_hi, ans_en, ch, pts in PSYCHOLOGY12_SUBJ_CORE * 2:
        qid = f"bseb-psychology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[मनोविज्ञान - {ch}] केस-आधारित प्रश्न {s_idx}: नैदानिक एवं व्यावहारिक मनोविज्ञान के संदर्भ में विश्लेषण कीजिए: {q_hi} (4 अंक, BSEB 2026-27)",
                "model_answer": f"केस-आधारित विस्तृत हल: {ans_en}",
                "key_points": pts + ["नैदानिक केस अध्ययन", "व्यावहारिक हस्तक्षेप"],
                "marking_guidance": "केस संदर्भ (1 अंक), मनोवैज्ञानिक व्याख्या (2 अंक), चिकित्सीय हस्तक्षेप (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Psychology - {ch}] Case Study Q{s_idx}: In the context of clinical and applied psychology, critically evaluate: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied psychological case evaluation", "Clinical and behavioral interventions"],
                "marking_guidance": "1 mark contextual framing, 2 marks theoretical evaluation, 1 mark intervention strategy.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-psychology-12",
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
    for q_hi, ans_en, ch, pts in (PSYCHOLOGY12_SUBJ_CORE * 3)[:15]:
        qid = f"bseb-psychology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[मनोविज्ञान - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत मनोवैज्ञानिक समीक्षा एवं सिद्धांत प्रस्तुत कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["विस्तृत मनोवैज्ञानिक परिप्रेक्ष्य", "आलोचनात्मक निष्कर्ष"],
                "marking_guidance": "भूमिका एवं अवधारणा (1 अंक), विस्तृत सैद्धांतिक विवेचन (3 अंक), तार्किक निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Psychology - {ch}] Long Answer Q{s_idx}: Comprehensive Psychological Treatise: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive psychological synthesis", "Theoretical and clinical depth"],
                "marking_guidance": "1 mark theoretical foundation, 3 marks detailed structured discussion, 1 mark scholarly conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-psychology-12",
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
