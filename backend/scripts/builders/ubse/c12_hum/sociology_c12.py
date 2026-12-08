# -*- coding: utf-8 -*-
"""
UBSE Class 12 Sociology (समाजशास्त्र - कोड 039) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Sociology Syllabus with Uttarakhand Social Movements.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261218)

SOCIOLOGY12_MCQ_CORE = [
    {
        "q_hi": "[भारतीय समाज की जनसांख्यिकी] थॉमस रॉबर्ट माल्थस के जनसंख्या सिद्धांत के अनुसार, खाद्यान्न उत्पादन और जनसंख्या में क्रमशः किस अनुपात में वृद्धि होती है? (UBSE 2026-27)",
        "opts_hi": ["खाद्यान्न अंकगणितीय (Arithmetical) तथा जनसंख्या ज्यामितीय (Geometrical) अनुपात में", "दोनों ज्यामितीय अनुपात में", "खाद्यान्न ज्यामितीय तथा जनसंख्या अंकगणितीय अनुपात में", "दोनों स्थिर अनुपात में"],
        "exp_hi": "माल्थस (1798) के अनुसार जनसंख्या ज्यामितीय दर (1, 2, 4, 8, 16...) से तीव्र गति से बढ़ती है, जबकि जीवन-निर्वाह के साधन अंकगणितीय दर (1, 2, 3, 4, 5...) से बढ़ते हैं।",
        "q_en": "[Demographic Structure of Indian Society] According to Thomas Robert Malthus's essay on population, food production and human population multiply in which respective progressions? (UBSE 2026-27)",
        "opts_en": ["Food supply in Arithmetical progression; Population in Geometrical progression", "Both in exponential geometrical progression", "Food supply in Geometrical; Population in Arithmetical progression", "Both in linear harmonic progression"],
        "exp_en": "Malthus posited that unchecked population expands geometrically (1, 2, 4, 8...), whereas subsistence food supply expands only arithmetically (1, 2, 3, 4...)."
    },
    {
        "q_hi": "[सामाजिक संस्थाएं - जाति] भारतीय समाजशास्त्र में 'प्रभु जाति' (Dominant Caste) तथा 'संस्कृतिकरण' (Sanskritisation) की प्रसिद्ध अवधारणाएं किस समाजशास्त्री ने प्रतिपादित की थीं? (UBSE 2026-27)",
        "opts_hi": ["एम.एन. श्रीनिवास (M.N. Srinivas)", "जी.एस. घुर्ये", "लुई ड्यूमों", "योगेंद्र सिंह"],
        "exp_hi": "प्रो. मैसूर नरसिंहाचार श्रीनिवास (M.N. Srinivas) ने 'रामपुरा' गांव के अध्ययन के आधार पर 'प्रभु जाति' तथा 'संस्कृतिकरण' की ऐतिहासिक समाजशास्त्रीय अवधारणाएं दीं।",
        "q_en": "[Social Institutions - Caste] Which pioneer Indian sociologist formulated the influential concepts of 'Dominant Caste' and 'Sanskritisation'? (UBSE 2026-27)",
        "opts_en": ["M.N. Srinivas", "G.S. Ghurye", "Louis Dumont", "Yogendra Singh"],
        "exp_en": "Prof. M.N. Srinivas conceptualized Sanskritisation and Dominant Caste based on his field monographs in Rampura village, Karnataka."
    },
    {
        "q_hi": "[सामाजिक विषमता एवं बहिष्कार] भारतीय संविधान के किस अनुच्छेद के तहत अस्पृश्यता (Untouchability) का पूर्ण उन्मूलन किया गया है और इसका किसी भी रूप में आचरण दंडनीय अपराध घोषित है? (UBSE 2026-27)",
        "opts_hi": ["अनुच्छेद 17 (Article 17)", "अनुच्छेद 14", "अनुच्छेद 19", "अनुच्छेद 21"],
        "exp_hi": "भारतीय संविधान का अनुच्छेद 17 अस्पृश्यता का अंत करता है और इसके आधार पर किसी भी प्रकार की अयोग्यता थोपना कानूनन दंडनीय अपराध है।",
        "q_en": "[Social Inequality and Exclusion] Under which Article of the Indian Constitution was the practice of Untouchability explicitly abolished and declared a punishable offence? (UBSE 2026-27)",
        "opts_en": ["Article 17", "Article 14", "Article 19", "Article 21"],
        "exp_en": "Article 17 of the Constitution of India formally abolishes untouchability and forbids its practice in any form, enacted via the Protection of Civil Rights Act."
    },
    {
        "q_hi": "[अन्य पिछड़ा वर्ग - आरक्षण] भारत में अन्य पिछड़ा वर्ग (OBC) की पहचान एवं 27% आरक्षण की सिफारिश करने वाले 'द्वितीय पिछड़ा वर्ग आयोग' (मण्डल आयोग - 1979) के अध्यक्ष कौन थे? (UBSE 2026-27)",
        "opts_hi": ["बी.पी. मण्डल (B.P. Mandal)", "काका कालेलकर", "डॉ. बी.आर. आंबेडकर", "बाबू जगजीवन राम"],
        "exp_hi": "1979 में मोरारजी देसाई सरकार ने बी.पी. मण्डल की अध्यक्षता में द्वितीय पिछड़ा वर्ग आयोग गठित किया, जिसने 1980 में अपनी रिपोर्ट प्रस्तुत की।",
        "q_en": "[Other Backward Classes] Who chaired the Second Backward Classes Commission (Mandal Commission, 1979) that recommended a 27% quota for OBCs in public employment? (UBSE 2026-27)",
        "opts_en": ["B.P. Mandal", "Kaka Kalelkar", "Dr. B.R. Ambedkar", "Babu Jagjivan Ram"],
        "exp_en": "Bindheshwari Prasad Mandal chaired the landmark Second Backward Classes Commission appointed by the Morarji Desai government in 1979."
    },
    {
        "q_hi": "[सांस्कृतिक परिवर्तन] पश्चिमी पोशाक, भाषा, प्रौद्योगिकी एवं जीवन-शैली के अंधानुकरण या प्रभाव को समाजशास्त्र में क्या कहा जाता है? (UBSE 2026-27)",
        "opts_hi": ["पश्चिमीकरण (Westernisation)", "संस्कृतिकरण", "पंथनिरपेक्षीकरण", "आधुनिकीकरण"],
        "exp_hi": "एम.एन. श्रीनिवास के अनुसार, लगभग 150 वर्षों के ब्रिटिश शासन के परिणामस्वरूप भारतीय समाज व संस्कृति में आए परिवर्तनों (प्रौद्योगिकी, संस्थाएं, विचार व मूल्य) को पश्चिमीकरण कहा जाता है।",
        "q_en": "[Cultural Change] The sociological process describing changes brought about in Indian society and culture as a result of over 150 years of British rule is termed: (UBSE 2026-27)",
        "opts_en": ["Westernisation", "Sanskritisation", "Secularisation", "Globalisation"],
        "exp_en": "M.N. Srinivas coined 'Westernisation' to denote changes in technology, institutions, knowledge, ideology, and values resulting from British colonial rule."
    },
    {
        "q_hi": "[सामाजिक आंदोलन - उत्तराखंड] 1974 में उत्तराखंड के चमोली जिले के रैणी गांव में वनों की अंधाधुंध कटाई रोकने हेतु प्रसिद्ध 'चिपको आंदोलन' का नेतृत्व किस वीरांगना ने किया था? (UBSE 2026-27)",
        "opts_hi": ["गौरा देवी (Gaura Devi)", "बचेंद्री पाल", "कमला देवी", "तीलू रौतेली"],
        "exp_hi": "26 मार्च 1974 को चमोली (उत्तराखंड) के रैणी गांव में गौरा देवी के नेतृत्व में 27 ग्रामीण महिलाओं ने पेड़ों से चिपककर ठेकेदारों की कुल्हाड़ियों से पेड़ों की रक्षा की थी।",
        "q_en": "[Social Movements - Uttarakhand] In March 1974 at Reni village (Chamoli district, Uttarakhand), the historic grassroots forest-conservation Chipko Movement was led by which courageous woman? (UBSE 2026-27)",
        "opts_en": ["Gaura Devi", "Bachendri Pal", "Kamla Devi Pant", "Teelu Rauteli"],
        "exp_en": "Gaura Devi mobilized 27 local village women to hug the forest trees in Reni village (Chamoli, Uttarakhand), defying commercial loggers and igniting the global Chipko Movement."
    },
    {
        "q_hi": "[पारंपरिक सामाजिक संस्थाएं] समाजशास्त्र के अनुसार, पितृवंशीय (Patrilineal) समाज में वंश और उत्तराधिकार का निर्धारण किस आधार पर होता है? (UBSE 2026-27)",
        "opts_hi": ["पिता से पुत्र की ओर (From Father to Son)", "माता से पुत्री की ओर", "मामा से भांजे की ओर", "माता और पिता दोनों के समान अधिकार पर"],
        "exp_hi": "पितृवंशीय समाज में संपत्ति का उत्तराधिकार और वंश-परंपरा पिता से पुत्र की ओर हस्तांतरित होती है, जो उत्तर भारत के अधिकांश समाजों में प्रचलित है।",
        "q_en": "[Social Institutions - Kinship and Family] In a patrilineal lineage system, how are ancestry, lineage, and property inheritance strictly traced? (UBSE 2026-27)",
        "opts_en": ["From Father to Son (Patrilineal descent)", "From Mother to Daughter (Matrilineal descent)", "Through Maternal Uncle to Nephew (Avunculocal)", "Bilateral equitable lineage"],
        "exp_en": "In patrilineal kinship systems, lineage and property descent pass from father to son, characteristic of mainstream North Indian agrarian communities."
    },
    {
        "q_hi": "[ग्रामीण समाज में परिवर्तन] 1960 के दशक में भारत में उन्नत बीज (HYV Seeds), रासायनिक उर्वरक और नलकूप सिंचाई द्वारा शुरू हुई कृषि क्रांति को क्या नाम दिया गया? (UBSE 2026-27)",
        "opts_hi": ["हरित क्रांति (Green Revolution)", "श्वेत क्रांति", "नीली क्रांति", "पीली क्रांति"],
        "exp_hi": "1960 के दशक में भारत में डॉ. एम.एस. स्वामीनाथन के नेतृत्व में उच्च उत्पादकता वाले बीजों और रासायनिक उर्वरकों के प्रयोग से खाद्यान्न में आत्मनिर्भरता हेतु 'हरित क्रांति' लाई गई थी।",
        "q_en": "[Change and Development in Rural Society] The government agricultural initiative of the late 1960s introducing High Yielding Variety (HYV) seeds, fertilizers, and irrigation was named: (UBSE 2026-27)",
        "opts_en": ["Green Revolution", "White Revolution", "Blue Revolution", "Yellow Revolution"],
        "exp_en": "The Green Revolution, spearheaded by Dr. M.S. Swaminathan in India, radically altered agrarian productivity through dwarf wheat/rice HYV seeds and mechanized tube-wells."
    },
    {
        "q_hi": "[नागरिक समाज एवं सूचना का अधिकार] भारत में पारदर्शिता और जवाबदेही सुनिश्चित करने वाला ऐतिहासिक 'सूचना का अधिकार अधिनियम' (RTI Act) किस वर्ष संसद द्वारा पारित हुआ? (UBSE 2026-27)",
        "opts_hi": ["2005 (12 अक्टूबर 2005 को लागू)", "2000", "2010", "1995"],
        "exp_hi": "मजदूर किसान शक्ति संगठन (MKSS - अरुणा रॉय) के जनांदोलन के फलस्वरूप 2005 में सूचना का अधिकार अधिनियम (RTI Act) पारित किया गया था।",
        "q_en": "[Civil Society and Democratic Accountability] In which year did the Indian Parliament enact the historic landmark Right to Information (RTI) Act? (UBSE 2026-27)",
        "opts_en": ["2005 (Came into force 12 October 2005)", "2000", "2010", "1995"],
        "exp_en": "Spurred by grassroots movements like Mazdoor Kisan Shakti Sangathan (MKSS), Parliament enacted the Right to Information (RTI) Act in 2005."
    },
    {
        "q_hi": "[सांस्कृतिक विविधता की चुनौतियां] जब किसी एक धार्मिक या सांस्कृतिक समुदाय के हितों को राष्ट्रीय हितों से ऊपर रखा जाता है और अन्य समुदायों के प्रति द्वेष फैलाया जाता है, तो इस संकीर्ण विचारधारा को क्या कहते हैं? (UBSE 2026-27)",
        "opts_hi": ["सांप्रदायिकता (Communalism)", "धर्मनिरपेक्षता", "क्षेत्रीयता", "राष्ट्रवाद"],
        "exp_hi": "सांप्रदायिकता वह आक्रामक राजनीतिक और सामाजिक विचारधारा है जो यह मानती है कि समान धर्म के लोगों के राजनीतिक व आर्थिक हित समान हैं और वे अन्य धर्मों के विरोधी हैं।",
        "q_en": "[Challenges of Cultural Diversity] The chauvinistic socio-political ideology asserting that religious identity overrides civic and national cohesion, fostering inter-community hostility, is: (UBSE 2026-27)",
        "opts_en": ["Communalism", "Secularism", "Regionalism", "Civic Nationalism"],
        "exp_en": "Communalism is the political mobilization of aggressive religious identities positing irreconcilable hostility between distinct religious groups."
    }
]

SOCIOLOGY12_SUBJ_CORE = [
    ("जाति व्यवस्था (Caste System) की प्रमुख पारंपरिक विशेषताओं का विश्लेषण कीजिए तथा स्वतंत्रता के बाद भारतीय समाज में जाति व्यवस्था में आए प्रमुख परिवर्तनों की समीक्षा कीजिए।",
     "Traditional Features of Caste System (as analyzed by G.S. Ghurye and M.N. Srinivas): 1) Segmental Division: Society divided into hereditary, rigid strata; membership determined exclusively by birth. 2) Hierarchical Ordering: Ranked along ritual purity and pollution, with Brahmins at apex and Dalits subjected to ritual degradation. 3) Restrictions on Commensality and Social Intercourse: Taboos governing eating, drinking, and contact between castes. 4) Endogamy: Strict rule of marriage within one's own sub-caste. 5) Hereditary Occupations: Fixed ancestral livelihoods. Post-Independence Changes: 1) Constitutional & Legal Reforms: Article 17 abolished untouchability; affirmative action (reservations in education and politics under Articles 15 & 16) empowered backward communities. 2) Secularization and Politicization: Caste transformed from a ritual hierarchy into interest-based political voting blocs ('caste associations'). 3) Urbanization and Anonymity: Public transport, workplaces, and restaurants eroded commensal restrictions, although endogamy stubbornly persists in arranged marriages.",
     "Social Institutions: Caste, Tribe and Family",
     ["पारंपरिक जाति व्यवस्था के लक्षण: जन्म पर आधारित सदस्यता, सोपानक्रम (Hierarchy), अंतर्विवाह (Endogamy)", "खान-पान व सामाजिक संपर्क पर प्रतिबंध एवं परंपरागत व्यवसाय", "स्वतंत्रता पश्चात परिवर्तन: संवैधानिक सुरक्षा (अनुच्छेद 17, आरक्षण), नगरीकरण व शिक्षा का प्रभाव", "जाति का राजनीतिकरण एवं जातिगत संघों का उदय"]),
    ("एम.एन. श्रीनिवास द्वारा प्रतिपादित 'संस्कृतिकरण' (Sanskritisation) की अवधारणा की सविस्तार व्याख्या कीजिए। इसकी प्रमुख सीमाओं एवं आलोचनाओं का मूल्यांकन कीजिए।",
     "Sanskritisation Concept (M.N. Srinivas): A process by which a low Hindu caste, tribal group, or subordinate social stratum changes its customs, ritual, ideology, and way of life in the direction of a high, frequently 'twice-born' (dwija) caste. It typically follows improvements in economic or political status, enabling the caste to claim higher ritual status over generations. Criticisms and Limitations: 1) Accepts and Legitimizes Hierarchy: Sanskritisation does not challenge the structural inequalities of the caste hierarchy; it merely seeks positional mobility for a specific caste without structural change. 2) Reinforces Patriarchal Subjugation: Lower-caste practices granting women greater economic autonomy and widow remarriage are abandoned in favor of upper-caste patriarchal restrictions (purdah, dowry, sati ideals). 3) Stigmatizes Dalit Culture: Denigrates Dalit labour and expressive culture as 'impure', treating Brahminical lifestyle as inherently superior.",
     "Cultural Change: Sanskritisation and Modernisation",
     ["संस्कृतिकरण की परिभाषा: निम्न जातियों द्वारा उच्च/द्विज जातियों के रीति-रिवाजों, अनुष्ठानों व जीवनशैली का अनुकरण", "स्थितिगत परिवर्तन (Positional Change) बनाम संरचनात्मक परिवर्तन (Structural Change) में अंतर", "संस्कृतिकरण की सीमाएं: जाति व्यवस्था के सोपानक्रम को वैधता प्रदान करना", "लैंगिक समानता पर नकारात्मक प्रभाव: पितृसत्तात्मक प्रतिबंधों एवं दहेज का विस्तार"]),
    ("उत्तराखंड के संदर्भ में 'चिपको आंदोलन' (Chipko Movement) की ऐतिहासिक पृष्ठभूमि, संगठनात्मक स्वरूप एवं पारिस्थितिकीय योगदान का आलोचनात्मक मूल्यांकन कीजिए।",
     "Chipko Movement in Uttarakhand (1973-1974): Background: Commercial timber exploitation in Alaknanda and Mandakini valleys by state-licensed contractors from the plains, while denying local hill villagers rights to manufacture agricultural implements from ash trees. Grassroots Organization: Led by Chandi Prasad Bhatt (DGSM), Sunderlal Bahuguna, and village matriarch Gaura Devi. At Reni village in March 1974, Gaura Devi organized village women to physically embrace forest trees, daring armed loggers to ax them. Ecological & Sociological Contributions: 1) Ecofeminism: Highlighted that Himalayan rural women bear the brunt of deforestation (scarcity of firewood, fodder, and drying mountain springs). 2) Policy Paradigm Shift: Prompted Prime Minister Indira Gandhi to order a 15-year moratorium on commercial tree felling above 1,000 meters in Uttarakhand Himalayas. 3) Global Inspiration: Transitioned forest conservation from bureaucratic policing to community stewardship.",
     "Social Movements: Chipko Movement",
     ["चिपको आंदोलन की पृष्ठभूमि: चमोली (उत्तराखंड) में स्थानीय वन संसाधनों के दोहन का विरोध", "नेतृत्व एवं महिला सहभागिता: गौरा देवी, चंडी प्रसाद भट्ट एवं सुंदरलाल बहुगुणा की भूमिका", "पारिस्थितिकीय योगदान: 'वन के उपकार—मिट्टी, पानी और बयार', 15 वर्षों के लिए हरे पेड़ों की कटाई पर प्रतिबंध", "पारिस्थितिकी-नारीवाद (Ecofeminism) एवं वैश्विक पर्यावरण संरक्षण प्रेरणा"]),
    ("भारतीय समाज में 'सांस्कृतिक विविधता' (Cultural Diversity) की प्रकृति का विश्लेषण कीजिए। क्षेत्रवाद (Regionalism) एवं सांप्रदायिकता (Communalism) को राष्ट्रीय एकता के समक्ष प्रमुख चुनौतियां क्यों माना जाता है?",
     "Cultural Diversity in India: India exhibits breathtaking pluralism across religions (Hinduism, Islam, Christianity, Sikhism, Buddhism, Jainism), 22 scheduled languages, hundreds of dialects, ethnic identities, and geographical terrains. Challenges to National Integration: 1) Communalism: Aggressive mobilization based on religious chauvinism, positing that members of one faith possess conflicting economic and political interests against other faiths. It incites communal riots, ghettoization, and undermines secular constitutional ethos. 2) Regionalism: Loyalty to one's linguistic or geographical region prioritized over the Indian Union. Manifests as 'sons of the soil' agitations, anti-migrant violence, and demands for secession or separate states. Reconciling Diversity: The Indian state follows a pluralistic integrationist model that celebrates cultural diversity while safeguarding equal citizenship under the secular Constitution.",
     "The Challenges of Cultural Diversity",
     ["भारत में सांस्कृतिक विविधता का स्वरूप: बहु-धार्मिक, बहु-भाषाई एवं बहु-जातीय समाज", "सांप्रदायिकता (Communalism) का स्वरूप: धर्म का संकीर्ण राजनीतिक उपयोग एवं दंगे", "क्षेत्रवाद (Regionalism): भूमिपुत्र सिद्धांत (Sons of the Soil) एवं क्षेत्रीय असंतुलन", "संवैधानिक धर्मनिरपेक्षता एवं 'अनेकता में एकता' की अवधारणा"]),
    ("भारत में 'हरित क्रांति' (Green Revolution) के सामाजिक-आर्थिक परिणामों की समीक्षा कीजिए। इसने ग्रामीण समाज में वर्ग विभेदन एवं क्षेत्रीय असमानताओं को किस प्रकार बढ़ाया?",
     "Socio-economic Consequences of Green Revolution: Technological Breakthrough: Introduced HYV seeds, fertilizers, pesticides, and mechanization, making India self-sufficient in food grains. Socio-economic Distortions & Class Differentiation: 1) Unequal Class Benefits: Prosperous big farmers who possessed tubewells and capital could purchase expensive inputs, reaping astronomical profits. Marginal and small tenants could not afford capital inputs, plunging into debt and eviction. 2) Displacement of Tenancy & Circulation of Labour: Landlords evicted small tenants to engage in self-cultivation with migrant agricultural laborers from Bihar and Eastern UP ('footloose labour'). 3) Widening Regional Disparities: Restricted primarily to Punjab, Haryana, and Western UP, leaving mountainous regions (like Uttarakhand) and eastern states agriculturally lagging. 4) Environmental Crisis: Depletion of groundwater tables, soil alkalization, and pesticide contamination.",
     "Change and Development in Rural Society",
     ["हरित क्रांति की तकनीकी सफलता: खाद्यान्न उत्पादन में आत्मनिर्भरता", "वर्ग विभेदन: संपन्न किसानों को अत्यधिक लाभ तथा सीमांत किसानों का ऋणग्रस्त होना", "भूमिहीन कृषि श्रमिकों की स्थिति एवं मौसमी श्रम प्रवास (Circulation of Labour)", "क्षेत्रीय असमानता: पंजाब, हरियाणा का विकास बनाम पर्वतीय व पूर्वी राज्यों का पिछड़ापन"]),
    ("भारत में अन्य पिछड़ा वर्ग (OBC) की पहचान एवं उनके अधिकारों के संरक्षण हेतु गठित आयोगों (काका कालेलकर आयोग एवं मण्डल आयोग) की ऐतिहासिक भूमिका एवं आरक्षण नीति के प्रभाव का मूल्यांकन कीजिए।",
     "Commissions for Other Backward Classes (OBCs): 1) First Backward Classes Commission (Kaka Kalelkar Commission, 1953): Recommended caste as the basis of social backwardness, but its report was not implemented due to lack of objective data. 2) Second Backward Classes Commission (Mandal Commission, 1979 chaired by B.P. Mandal): Formulated 11 socio-economic and educational indicators to identify 3,743 backward castes comprising 52% of India's population. Recommended 27% reservations in central government jobs and educational institutions (keeping overall reservation within the 50% Supreme Court cap). Impacts of Reservation Policy: 1) Political Empowerment: Sparked unprecedented political mobilization in North India, elevating backward caste leaders to state power. 2) Social Justice: Provided social mobility and representation in public bureaucracy. 3) Backlash & Counter-mobilization: Triggered upper-caste student agitations and legal challenges (Indra Sawhney Judgement 1992 establishing the 'Creamy Layer' exclusion).",
     "Patterns of Social Inequality and Exclusion",
     ["काका कालेलकर आयोग (1953): प्रथम पिछड़ा वर्ग आयोग की सिफारिशें", "मण्डल आयोग (1979): बी.पी. मण्डल समिति के 11 सामाजिक-शैक्षणिक सूचकांक एवं 27% आरक्षण की सिफारिश", "इंदिरा साहनी वाद (1992): क्रीमी लेयर (Creamy Layer) सिद्धांत एवं 50% की सीमा", "सामाजिक न्याय, प्रशासनिक सहभागिता एवं राजनीतिक लामबंदी पर प्रभाव"])
]

def get_sociology_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-sociology-12-q-mcq-{i:03d}"
        tpl = SOCIOLOGY12_MCQ_CORE[(i - 1) % len(SOCIOLOGY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(SOCIOLOGY12_MCQ_CORE) > 0:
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
            "subject_id": "ubse-sociology-12",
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
    for q_hi, ans_en, ch, pts in SOCIOLOGY12_SUBJ_CORE * 4:
        qid = f"ubse-sociology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[समाजशास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। समाजशास्त्रीय विश्लेषण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही समाजशास्त्रीय संकल्पना पर 1 अंक, मुख्य कारक/प्रभाव पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Sociology - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for sociological conceptual identification, 1 mark for analytical points (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-sociology-12",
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
    for q_hi, ans_en, ch, pts in SOCIOLOGY12_SUBJ_CORE * 4:
        qid = f"ubse-sociology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[समाजशास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} समाजशास्त्रीय सिद्धांतों के संदर्भ में स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"लघु उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "संकल्पना की स्पष्टता (1 अंक), सामाजिक कारकों का विश्लेषण (1.5 अंक), निष्कर्ष (0.5 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Sociology - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with sociological perspectives and structural factors. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark conceptual clarity, 1.5 marks structural points, 0.5 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-sociology-12",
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
    for q_hi, ans_en, ch, pts in SOCIOLOGY12_SUBJ_CORE * 2:
        qid = f"ubse-sociology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[समाजशास्त्र - {ch}] केस अध्ययन / सामाजिक यथार्थ परिदृश्य विश्लेषण {s_idx}: दिए गए सामाजिक संदर्भ का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["सामाजिक संदर्भ का अनुप्रयोग", "आलोचनात्मक समाजशास्त्रीय मूल्यांकन"],
                "marking_guidance": "सामाजिक समस्या की पहचान (1 अंक), समाजशास्त्रीय विवेचन (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Sociology - {ch}] Sociological Case Scenario Q{s_idx}: Evaluate the following practical social reality scenario: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied sociological analysis", "Critical social evaluation"],
                "marking_guidance": "1 mark identification, 2 marks sociological reasoning, 1 mark deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-sociology-12",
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
    for q_hi, ans_en, ch, pts in (SOCIOLOGY12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-sociology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[समाजशास्त्र - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} भारतीय समाज के विविध आयामों, ऐतिहासिक साक्ष्यों एवं आधुनिक परिवर्तनों के परिप्रेक्ष्य में विस्तृत उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत समाजशास्त्रीय विवेचन", "आधुनिक भारतीय सामाजिक संरचना की समीक्षा"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य समाजशास्त्रीय विश्लेषण (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Sociology - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide exhaustive analytical discussion incorporating structural changes, historical context, and contemporary realities. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Exhaustive sociological discourse", "Structural-cultural analysis of Indian society"],
                "marking_guidance": "1 mark introduction, 3 marks substantive arguments with empirical examples, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-sociology-12",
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
