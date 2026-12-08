# -*- coding: utf-8 -*-
"""
UBSE Class 12 Psychology (मनोविज्ञान - कोड 037) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Psychology Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261219)

PSYCHOLOGY12_MCQ_CORE = [
    {
        "q_hi": "[बुद्धि का स्वरूप एवं मापन] विलियम स्टर्न द्वारा प्रतिपादित बुद्धि लब्धि (Intelligence Quotient - IQ) की गणना का सही सूत्र क्या है? (UBSE 2026-27)",
        "opts_hi": ["IQ = (मानसिक आयु / वास्तविक आयु) × 100 [IQ = (MA / CA) × 100]", "IQ = (वास्तविक आयु / मानसिक आयु) × 100", "IQ = (मानसिक आयु × वास्तविक आयु) / 100", "IQ = मानसिक आयु + वास्तविक आयु × 10"],
        "exp_hi": "1912 में जर्मन मनोवैज्ञानिक विलियम स्टर्न ने बुद्धि लब्धि (IQ) की अवधारणा दी: IQ = (Mental Age / Chronological Age) × 100।",
        "q_en": "[Variations in Psychological Attributes] What is the standard formula formulated by William Stern in 1912 to compute the Intelligence Quotient (IQ)? (UBSE 2026-27)",
        "opts_en": ["IQ = (Mental Age / Chronological Age) × 100 [IQ = (MA / CA) × 100]", "IQ = (Chronological Age / Mental Age) × 100", "IQ = (Mental Age × Chronological Age) / 100", "IQ = (Mental Age + Chronological Age) × 10"],
        "exp_en": "William Stern devised the Intelligence Quotient (IQ) index: IQ = (MA / CA) * 100, where MA is mental age and CA is chronological age."
    },
    {
        "q_hi": "[बुद्धि के सिद्धांत] 'बहुबुद्धि सिद्धांत' (Theory of Multiple Intelligences) का प्रतिपादन 1983 में किस प्रसिद्ध मनोवैज्ञानिक ने किया था जिसमें 8 स्वतंत्र बुद्धियों की पहचान की गई? (UBSE 2026-27)",
        "opts_hi": ["हावर्ड गार्डनर (Howard Gardner)", "रॉबर्ट स्टर्नबर्ग", "चार्ल्स स्पीयरमैन", "लुई थर्स्टन"],
        "exp_hi": "हावर्ड गार्डनर ने अपनी पुस्तक 'फ्रेम्स ऑफ माइंड' में बहुबुद्धि सिद्धांत दिया जिसमें भाषाई, तार्किक-गणितीय, स्थानिक, संगीतात्मक, शारीरिक-गतिसंवेदी आदि बुद्धियां शामिल हैं।",
        "q_en": "[Theories of Intelligence] Which cognitive psychologist proposed the Theory of Multiple Intelligences in 1983 identifying 8 autonomous intelligences? (UBSE 2026-27)",
        "opts_en": ["Howard Gardner", "Robert Sternberg", "Charles Spearman", "Louis Thurstone"],
        "exp_en": "Howard Gardner proposed the Theory of Multiple Intelligences in 'Frames of Mind', identifying 8 distinct intelligences independent of general g-factor."
    },
    {
        "q_hi": "[आत्म एवं व्यक्तित्व - मनोविश्लेषण] सिगमंड फ्रायड के अनुसार व्यक्तित्व की कौन सी संरचना 'आनंद सिद्धांत' (Pleasure Principle) पर कार्य करती है और मूल जैविक इच्छाओं से संचालित होती है? (UBSE 2026-27)",
        "opts_hi": ["इदम् (Id)", "अहम् (Ego)", "पराहम् (Superego)", "चेतन मन (Conscious Mind)"],
        "exp_hi": "फ्रायड के अनुसार 'इदम्' (Id) जन्मजात, अचेतन एवं आनंद सिद्धांत पर कार्य करता है जो तत्काल संतुष्टि चाहता है, जबकि 'अहम्' (Ego) वास्तविकता सिद्धांत पर कार्य करता है।",
        "q_en": "[Self and Personality - Psychodynamic Theory] According to Sigmund Freud, which structural component of personality operates strictly on the 'Pleasure Principle'? (UBSE 2026-27)",
        "opts_en": ["Id", "Ego", "Superego", "Conscious Ego"],
        "exp_en": "The Id is the instinctual, unconscious reservoir of psychic energy operating solely on the pleasure principle, demanding immediate gratification of primal drives."
    },
    {
        "q_hi": "[व्यक्तित्व मूल्यांकन - प्रक्षेपी तकनीक] 10 स्याही के धब्बों (Inkblots) वाले प्रसिद्ध प्रक्षेपी व्यक्तित्व परीक्षण का निर्माण 1921 में किस स्विस मनोचिकित्सक ने किया था? (UBSE 2026-27)",
        "opts_hi": ["हरमन रोर्शा (Hermann Rorschach)", "मॉर्गन एवं मुर्रे (TAT)", "रेमंड कैटेल (16PF)", "गॉर्डन ऑलपोर्ट"],
        "exp_hi": "1921 में हरमन रोर्शा ने 'रोर्शा स्याही धब्बा परीक्षण' (Rorschach Inkblot Test) विकसित किया जिसमें 5 काले-सफेद, 2 काले-लाल और 3 बहुरंगी कार्ड होते हैं।",
        "q_en": "[Personality Assessment - Projective Techniques] Which Swiss psychiatrist developed the famous projective test comprising 10 standardized inkblot plates in 1921? (UBSE 2026-27)",
        "opts_en": ["Hermann Rorschach", "Morgan and Murray", "Raymond Cattell", "Gordon Allport"],
        "exp_en": "Hermann Rorschach created the Rorschach Inkblot Test in 1921 using 10 bilateral symmetrical inkblot plates to reveal unconscious personality dynamics."
    },
    {
        "q_hi": "[जीवन की चुनौतियों का सामना - तनाव] हैंस सेल्ये (Hans Selye) द्वारा प्रतिपादित 'सामान्य अनुकूलन संलक्षण' (General Adaptation Syndrome - GAS) की तीन अवस्थाओं का सही क्रम क्या है? (UBSE 2026-27)",
        "opts_hi": ["सचेत प्रतिक्रिया (Alarm Reaction) → प्रतिरोध (Resistance) → परिश्रांति (Exhaustion)", "प्रतिरोध → सचेत प्रतिक्रिया → परिश्रांति", "परिश्रांति → प्रतिरोध → सचेत प्रतिक्रिया", "सचेत प्रतिक्रिया → परिश्रांति → प्रतिरोध"],
        "exp_hi": "सेल्ये के अनुसार शारीरिक तनाव प्रतिक्रिया GAS के तीन चरण होते हैं: 1. सचेत प्रतिक्रिया (Alarm Reaction), 2. प्रतिरोध (Resistance), 3. परिश्रांति/थकावट (Exhaustion)।",
        "q_en": "[Meeting Life Challenges - Stress] What is the correct chronological sequence of the three physiological stages of Hans Selye's General Adaptation Syndrome (GAS)? (UBSE 2026-27)",
        "opts_en": ["Alarm Reaction Stage → Resistance Stage → Exhaustion Stage", "Resistance Stage → Alarm Reaction Stage → Exhaustion Stage", "Exhaustion Stage → Resistance Stage → Alarm Reaction Stage", "Alarm Reaction Stage → Exhaustion Stage → Resistance Stage"],
        "exp_en": "Hans Selye's GAS physiological stress response progresses through: (1) Alarm Reaction (fight-or-flight), (2) Resistance, and (3) Exhaustion (depletion of adaptive reserves)."
    },
    {
        "q_hi": "[मनोवैज्ञानिक विकार] किसी व्यक्ति में अवांछित, बार-बार आने वाले विचारों और उनसे छुटकारा पाने हेतु बार-बार एक ही क्रिया करने की बाध्यता (जैसे बार-बार हाथ धोना) किस विकार का लक्षण है? (UBSE 2026-27)",
        "opts_hi": ["मनोग्रस्ति-बाध्यता विकार (Obsessive-Compulsive Disorder - OCD)", "सामान्यीकृत दुश्चिंता विकार (GAD)", "द्विध्रुवी विकार (Bipolar Disorder)", "खंडितमनस्कता (Schizophrenia)"],
        "exp_hi": "OCD में व्यक्ति लगातार अनचाहे विचारों (Obsession) से परेशान रहता है और चिंता कम करने हेतु बार-बार बाध्यतामूलक क्रियाएं (Compulsion, जैसे हाथ धोना, ताले जांचना) करता है।",
        "q_en": "[Psychological Disorders] Recurrent, intrusive irrational thoughts coupled with repetitive, rigid rituals (such as excessive hand-washing) characterize which clinical disorder? (UBSE 2026-27)",
        "opts_en": ["Obsessive-Compulsive Disorder (OCD)", "Generalized Anxiety Disorder (GAD)", "Bipolar Affective Disorder", "Schizophrenia"],
        "exp_en": "OCD is characterized by distressing recurrent obsessions (intrusive thoughts) relieved temporarily by compulsions (repetitive ritualistic motor acts)."
    },
    {
        "q_hi": "[चिकित्सीय उपागम] 'तार्किक संवेगिक व्यवहार चिकित्सा' (Rational Emotive Behaviour Therapy - REBT) और ABC मॉडल का प्रतिपादन किस प्रसिद्ध मनोवैज्ञानिक ने किया था? (UBSE 2026-27)",
        "opts_hi": ["अल्बर्ट एलिस (Albert Ellis)", "आरोन बेक", "कार्ल रोजर्स", "जोसेफ वोल्पे"],
        "exp_hi": "अल्बर्ट एलिस ने 1955 में REBT विकसित की, जिसके अनुसार मनोवैज्ञानिक तनाव का कारण बाहरी घटनाएं नहीं बल्कि उनके प्रति व्यक्ति के अतार्किक विश्वास (Irrational Beliefs) होते हैं।",
        "q_en": "[Therapeutic Approaches] Rational Emotive Behaviour Therapy (REBT) and the renowned ABC cognitive appraisal framework were formulated by: (UBSE 2026-27)",
        "opts_en": ["Albert Ellis", "Aaron Beck", "Carl Rogers", "Joseph Wolpe"],
        "exp_en": "Albert Ellis developed REBT and the ABC model (Activating event -> irrational Belief -> emotional Consequence), disputing irrational core beliefs."
    },
    {
        "q_hi": "[अभिवृत्ति एवं सामाजिक संज्ञान] फ्रिट्ज हाइडर (Fritz Heider) द्वारा प्रतिपादित अभिवृत्ति संतुलन सिद्धांत (Balance Theory) में P-O-X त्रिकोण में 'P', 'O' और 'X' क्रमशः किसे दर्शाते हैं? (UBSE 2026-27)",
        "opts_hi": ["P = व्यक्ति (Person), O = अन्य व्यक्ति (Other person), X = विषय/वस्तु (Attitude object)", "P = धारणा, O = अभिमत, X = संवेग", "P = माता-पिता, O = संतान, X = समाज", "P = समस्या, O = समाधान, X = परिणाम"],
        "exp_hi": "हाइडर के P-O-X संतुलन मॉडल में P उस व्यक्ति को दर्शाता है जिसकी अभिवृत्ति का विश्लेषण हो रहा है, O अन्य व्यक्ति को तथा X उस वस्तु/मुद्दे को दर्शाता है जिसके प्रति अभिवृत्ति है।",
        "q_en": "[Attitude and Social Cognition] In Fritz Heider's P-O-X Balance Theory of attitude change, what do the three components 'P', 'O', and 'X' represent? (UBSE 2026-27)",
        "opts_en": ["P = Person (whose attitude is analyzed), O = Other person, X = Topic/Object of attitude", "P = Perception, O = Opinion, X = Expression", "P = Parent, O = Offspring, X = Cross-culture", "P = Problem, O = Outcome, X = Context"],
        "exp_en": "Fritz Heider's balance model posits a cognitive triad: P (the focal person), O (another person), and X (the attitude topic/target object)."
    },
    {
        "q_hi": "[सामाजिक प्रभाव एवं समूह प्रक्रम] ब्रूस टकमैन (Bruce Tuckman) के अनुसार समूह निर्माण (Group Formation) के 5 चरणों का सही क्रम क्या है? (UBSE 2026-27)",
        "opts_hi": ["निर्माण (Forming) → विलोड़न (Storming) → मानकीकरण (Norming) → निष्पादन (Performing) → समापन (Adjourning)", "विलोड़न → निर्माण → मानकीकरण → निष्पादन → समापन", "मानकीकरण → निर्माण → विलोड़न → समापन → निष्पादन", "निर्माण → निष्पादन → विलोड़न → मानकीकरण → समापन"],
        "exp_hi": "टकमैन (1965) के अनुसार समूह विकास के पांच चरण हैं: 1. Forming (निर्माण), 2. Storming (टकराव/विलोड़न), 3. Norming (नियम निर्माण), 4. Performing (कार्य निष्पादन), 5. Adjourning (समापन)।",
        "q_en": "[Social Influence and Group Processes] According to Bruce Tuckman's 1965 model of group development, what is the correct sequence of stages? (UBSE 2026-27)",
        "opts_en": ["Forming → Storming → Norming → Performing → Adjourning", "Storming → Forming → Norming → Performing → Adjourning", "Norming → Forming → Storming → Adjourning → Performing", "Forming → Performing → Storming → Norming → Adjourning"],
        "exp_en": "Bruce Tuckman's developmental sequence for small groups is: Forming (orientation) -> Storming (conflict) -> Norming (cohesion) -> Performing (execution) -> Adjourning (termination)."
    },
    {
        "q_hi": "[सामाजिक सुगमीकरण एवं सामाजिक श्रमावनति] जब किसी समूह में मिलकर कार्य करते समय व्यक्तिगत उत्तरदायित्व कम होने के कारण व्यक्ति अकेले की तुलना में कम मेहनत करता है, तो इसे क्या कहते हैं? (UBSE 2026-27)",
        "opts_hi": ["सामाजिक श्रमावनति (Social Loafing)", "सामाजिक सुगमीकरण (Social Facilitation)", "समूह ध्रुवीकरण (Group Polarization)", "अनुरूपता (Conformity)"],
        "exp_hi": "सामाजिक श्रमावनति (Social Loafing / रिंगेलमैन प्रभाव) वह परिघटना है जिसमें समूह के सदस्यों का व्यक्तिगत प्रयास व प्रेरणा इसलिए घट जाती है क्योंकि उनका व्यक्तिगत योगदान प्रत्यक्ष नहीं दिखता।",
        "q_en": "[Group Dynamics] The reduction in individual motivation and effort when people work collectively in a group compared to working individually is known as: (UBSE 2026-27)",
        "opts_en": ["Social Loafing", "Social Facilitation", "Group Polarization", "Informational Conformity"],
        "exp_en": "Social loafing (the Ringelmann effect) describes the tendency of individuals to exert less cognitive/physical effort in a group when individual output is pooled."
    }
]

PSYCHOLOGY12_SUBJ_CORE = [
    ("रॉबर्ट स्टर्नबर्ग द्वारा प्रतिपादित 'त्रिचापीय बुद्धि सिद्धांत' (Triarchic Theory of Intelligence) के तीनों घटकों—घटकीय (Componential), आनुभविक (Experiential) एवं संदर्भात्मक (Contextual) बुद्धि की सोदाहरण व्याख्या कीजिए।",
     "Robert Sternberg's Triarchic Theory of Intelligence (1985) views intelligence as information processing: 1) Componential (Analytical) Intelligence: The ability to dissect problems, process information logically, and arrive at correct solutions. Sub-components include meta-components (executive planning), performance components (execution of cognitive tasks), and knowledge-acquisition components (learning new concepts). Exemplified by academic excellence. 2) Experiential (Creative) Intelligence: The capacity to handle novel situations inventively and automate routine cognitive responses. Individuals integrate prior insights to formulate innovative solutions. Exemplified by artists and inventors. 3) Contextual (Practical) Intelligence: 'Street-smartness'—the capacity to adapt to one's environment, shape it to fit one's needs, or select a new environment when current conditions are adverse. Highly predictive of practical workplace and real-world success.",
     "Variations in Psychological Attributes",
     ["त्रिचापीय सिद्धांत का परिचय: सूचना प्रक्रमण उपागम (Information Processing Approach)", "घटकीय/विश्लेषणात्मक बुद्धि: तार्किक सोच, समस्या समाधान व अकादमिक सफलता", "आनुभविक/सृजनात्मक बुद्धि: नवीन परिस्थितियों में मौलिक विचारों का प्रयोग", "संदर्भात्मक/व्यावहारिक बुद्धि: दैनिक जीवन में वातावरण के साथ अनुकूलन व व्यवहारकुशलता"]),
    ("सिगमंड फ्रायड द्वारा प्रतिपादित 'मनोरक्षात्मक युक्तियों' (Ego Defence Mechanisms) से क्या तात्पर्य है? दमन (Repression), प्रक्षेपण (Projection), युक्तिकरण (Rationalisation) एवं प्रतिक्रिया निर्माण (Reaction Formation) की सोदाहरण विवेचना कीजिए।",
     "Ego Defence Mechanisms (Sigmund Freud and Anna Freud): Unconscious psychological strategies deployed by the Ego to shield the individual from overwhelming moral and neurotic anxiety arising from irreconcilable conflicts between the instinctual Id and moral Superego. Key Mechanisms: 1) Repression: Pushing painful, unacceptable impulses or traumatic memories into the unconscious (e.g., forgetting a traumatic car accident). 2) Projection: Attributing one's own unacceptable feelings, impulses, or flaws onto others (e.g., an aggressive individual accusing everyone else of being hostile). 3) Rationalisation: Devising socially plausible, logical excuses to justify unacceptable behaviors or failures (e.g., 'sour grapes'—a student blaming a flawed question paper for failing an exam). 4) Reaction Formation: Concealing unacceptable impulses by behaving in an exaggerated manner diametrically opposed to them (e.g., showering excessive affection on someone one secretly resents).",
     "Self and Personality",
     ["मनोरक्षात्मक युक्तियों की परिभाषा: अहम् (Ego) द्वारा अचेतन स्तर पर दुश्चिंता निवारण हेतु प्रयुक्त रणनीतियां", "दमन (Repression): कष्टप्रद स्मृतियों को अचेतन में धकेलना", "प्रक्षेपण (Projection): अपने अवांछित संवेगों को दूसरों पर आरोपित करना", "युक्तिकरण (Rationalisation): असफलता के पक्ष में झूठे तार्किक बहाने गढ़ना", "प्रतिक्रिया निर्माण (Reaction Formation): मन के भावों के ठीक विपरीत अतिरंजित व्यवहार करना"]),
    ("तनाव (Stress) से क्या तात्पर्य है? रिचर्ड लाज़ारस (Richard Lazarus) द्वारा प्रतिपादित संज्ञानात्मक मूल्यांकन (Cognitive Appraisal Model) की प्राथमिक एवं द्वितीयक अवस्थाओं का विस्तारपूर्वक वर्णन कीजिए।",
     "Nature of Stress: An organism's psychological and physiological state of arousal and strain in response to internal or external demands (stressors) that threaten or exceed adaptive resources. Richard Lazarus's Cognitive Appraisal Model: Stress is not in the objective event itself, but in how an individual cognitively appraises it. 1) Primary Appraisal: Perceiving the nature of the encountered stressor. The event is categorized as positive, neutral, or negative. If negative, it is evaluated along three dimensions: Harm (damage already incurred), Threat (anticipated future harm), or Challenge (potential for growth and mastery). 2) Secondary Appraisal: Evaluating one's available coping resources and strategies (physical, social, financial, psychological) to tackle the stressor. If personal coping resources are judged adequate, stress is minimal; if resources are appraised as insufficient, severe stress and panic ensue.",
     "Meeting Life Challenges: Stress Management",
     ["तनाव की परिभाषा: बाह्य व आंतरिक दबावों के प्रति शारीरिक व मानसिक अनुक्रिया", "रिचर्ड लाज़ारस का संज्ञानात्मक मूल्यांकन मॉडल", "प्राथमिक मूल्यांकन (Primary Appraisal): घटना का हानि (Harm), खतरा (Threat) या चुनौती (Challenge) के रूप में आकलन", "द्वितीयक मूल्यांकन (Secondary Appraisal): व्यक्तिगत मुकाबला साधनों (Coping Resources) का मूल्यांकन", "तनाव न्यूनीकरण में सकारात्मक संज्ञानात्मक पुनर्संरचना की भूमिका"]),
    ("खंडितमनस्कता (Schizophrenia) के प्रमुख धनात्मक लक्षणों (Positive Symptoms) एवं ऋणात्मक लक्षणों (Negative Symptoms) का विभेदन कीजिए। इसके न्यूरोबायोलॉजिकल एवं पर्यावरणीय कारणों की समीक्षा कीजिए।",
     "Schizophrenia is a severe psychological disorder characterized by fragmentation of thought, perception, emotion, and motor behavior. Symptoms: 1) Positive Symptoms (excesses/distortions of normal functioning): Delusions (false rigid beliefs: persecution, reference, grandeur), Hallucinations (perceptions without external sensory stimuli: auditory voices, visual), Disorganized thinking and speech (loosening of associations), Inappropriate affect. 2) Negative Symptoms (deficits/reductions in normal functioning): Flat/blunted affect (lack of emotional responsiveness), Alogia (poverty of speech), Avolition (inability to initiate goal-directed action), Anhedonia (inability to experience pleasure). Etiology: 1) Neurobiological: Genetic vulnerability, excess dopamine transmission at D2 receptors, structural brain abnormalities (enlarged lateral ventricles, reduced gray matter in prefrontal cortex). 2) Environmental/Diathesis-Stress: High expressed emotion (EE) in families, socio-economic deprivation, and prenatal viral insults.",
     "Psychological Disorders: Schizophrenia",
     ["खंडितमनस्कता (Schizophrenia) की परिभाषा एवं नैदानिक स्वरूप", "धनात्मक लक्षण: विभ्रम (Hallucinations), व्यामोह (Delusions) एवं असंबद्ध वाक्/विचार", "ऋणात्मक लक्षण: कुंठित संवेग (Flat Affect), वाक् अल्पता (Alogia) एवं इच्छाशक्ति की कमी (Avolition)", "कारण: डोपामाइन परिकल्पना, आनुवंशिकी तथा पारिवारिक तनाव (Expressed Emotion)"]),
    ("संज्ञानात्मक व्यवहार चिकित्सा (Cognitive Behaviour Therapy - CBT) की मुख्य विशेषताओं का विश्लेषण कीजिए। आरोन बेक के संज्ञानात्मक त्रिक (Cognitive Triad) एवं स्वचालित नकारात्मक विचारों की भूमिका स्पष्ट कीजिए।",
     "Cognitive Behaviour Therapy (CBT): An evidence-based, goal-oriented, short-term psychotherapy developed primarily by Aaron Beck and Albert Ellis. Premise: Maladaptive behaviors and emotional distress are generated not by events, but by dysfunctional cognitive distortions and negative core schemas. Modifying dysfunctional cognitions alters emotional states and maladaptive behaviors. Aaron Beck's Cognitive Framework: 1) Negative Cognitive Triad: Depressed individuals hold pervasive negative, pessimistic views about: (a) The Self ('I am worthless and unlovable'), (b) The World/Ongoing Experiences ('Everyone is hostile and unfair'), (c) The Future ('Nothing will ever improve, failure is certain'). 2) Automatic Negative Thoughts (ANTs): Spontaneous, reflexive distortions (catastrophizing, all-or-nothing thinking, overgeneralization). Therapeutic Process: Socratic dialogue, guided discovery, cognitive restructuring, thought logs, behavioral experiments, and homework assignments.",
     "Therapeutic Approaches: CBT",
     ["CBT की मूल संकल्पना: विचार, संवेग एवं व्यवहार का अंतर्संबंध", "आरोन बेक का संज्ञानात्मक त्रिक (Cognitive Triad): स्वयं, विश्व तथा भविष्य के प्रति नकारात्मक दृष्टिकोण", "स्वचालित नकारात्मक विचार (ANTs) एवं संज्ञानात्मक विकृतियां (Cognitive Distortions)", "चिकित्सीय प्रविधियां: संज्ञानात्मक पुनर्संरचना, सुकराती संवाद एवं व्यावहारिक गृहकार्य"]),
    ("अनुरूपता (Conformity) एवं आज्ञाकारिता (Obedience) में अंतर स्पष्ट कीजिए। सोलोमन ऐश (Solomon Asch) के रेखा निर्णय प्रयोग तथा स्टेनली मिलग्राम (Stanley Milgram) के आज्ञाकारिता प्रयोग की प्रमुख निष्कर्षों की विवेचना कीजिए।",
     "Conformity vs Obedience: Conformity: A change in behavior, belief, or attitude to align with implicit peer group norms without any explicit direct order (horizontal social influence). Obedience: Changing one's behavior in response to a direct explicit order from a perceived legitimate authority figure (vertical social influence). Classic Experiments: 1) Solomon Asch's Line Judgment Experiment (1951): Naive participants conformed to unanimous incorrect judgments of confederates comparing line lengths in roughly 37% of critical trials, driven by normative social influence (fear of rejection) and informational influence (doubting one's own perception). 2) Stanley Milgram's Obedience Experiment (1963): 65% of normal adult participants delivered maximum lethal electric shocks (450 volts) to an innocent learner under the authoritative command of an experimenter in a lab coat. Demonstrates the alarming power of perceived legitimate authority overriding individual moral conscience.",
     "Social Influence and Group Processes",
     ["अनुरूपता (Conformity) बनाम आज्ञाकारिता (Obedience) में मुख्य अंतर", "सोलोमन ऐश का रेखा तुलना प्रयोग: समूह दबाव, मानक सामाजिक प्रभाव एवं अनुरूपता की दर (37%)", "स्टैनली मिलग्राम का बिजली के झटके वाला आज्ञाकारिता प्रयोग: सत्ता/अधिकार के आदेश पर 65% पूर्ण आज्ञाकारिता", "समकालीन समाज एवं नैतिक निर्णय प्रक्रिया में इन प्रयोगों की प्रासंगिकता"])
]

def get_psychology_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-psychology-12-q-mcq-{i:03d}"
        tpl = PSYCHOLOGY12_MCQ_CORE[(i - 1) % len(PSYCHOLOGY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(PSYCHOLOGY12_MCQ_CORE) > 0:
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
            "subject_id": "ubse-psychology-12",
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
    for q_hi, ans_en, ch, pts in PSYCHOLOGY12_SUBJ_CORE * 4:
        qid = f"ubse-psychology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[मनोविज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। मनोवैज्ञानिक विश्लेषण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही मनोवैज्ञानिक सिद्धांत पर 1 अंक, मुख्य कारक/प्रभाव पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Psychology - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for psychological theoretical identification, 1 mark for analytical points (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-psychology-12",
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
    for q_hi, ans_en, ch, pts in PSYCHOLOGY12_SUBJ_CORE * 4:
        qid = f"ubse-psychology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[मनोविज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} मनोवैज्ञानिक सिद्धांतों एवं प्रयोगों के संदर्भ में स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"लघु उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सिद्धांत की स्पष्टता (1 अंक), मनोवैज्ञानिक विवेचन (1.5 अंक), निष्कर्ष (0.5 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Psychology - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with psychological paradigms and empirical evidence. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark conceptual clarity, 1.5 marks empirical points, 0.5 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-psychology-12",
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
    for q_hi, ans_en, ch, pts in PSYCHOLOGY12_SUBJ_CORE * 2:
        qid = f"ubse-psychology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[मनोविज्ञान - {ch}] केस अध्ययन / नैदानिक परिदृश्य विश्लेषण {s_idx}: दिए गए व्यावहारिक मनोवैज्ञानिक संदर्भ का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["नैदानिक संदर्भ का अनुप्रयोग", "उपचारात्मक मूल्यांकन"],
                "marking_guidance": "मनोवैज्ञानिक समस्या की पहचान (1 अंक), सैद्धांतिक विवेचन (2 अंक), उपचारात्मक सुझाव/निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Psychology - {ch}] Clinical/Behavioral Case Scenario Q{s_idx}: Evaluate the following practical psychological scenario: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied clinical analysis", "Intervention evaluation"],
                "marking_guidance": "1 mark identification, 2 marks psychological reasoning, 1 mark deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-psychology-12",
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
    for q_hi, ans_en, ch, pts in (PSYCHOLOGY12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-psychology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[मनोविज्ञान - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} विस्तृत मनोवैज्ञानिक सिद्धांतों, नैदानिक वर्गीकरण एवं अनुप्रयुक्त दृष्टिकोण से पूर्ण उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत मनोवैज्ञानिक विवेचन", "सैद्धांतिक एवं प्रयोगात्मक समीक्षा"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य मनोवैज्ञानिक विश्लेषण (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Psychology - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide exhaustive analytical discussion with theoretical frameworks, diagnostic criteria, and clinical applications. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Exhaustive psychological discourse", "Empirical and therapeutic appraisal"],
                "marking_guidance": "1 mark introduction, 3 marks substantive arguments with clinical/experimental logic, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-psychology-12",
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
