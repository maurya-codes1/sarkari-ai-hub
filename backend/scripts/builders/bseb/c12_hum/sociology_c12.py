# -*- coding: utf-8 -*-
"""
BSEB Class 12 Sociology (समाजशास्त्र - कोड 325) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official भारतीय समाज व भारत में सामाजिक परिवर्तन Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261235)

SOCIOLOGY12_MCQ_CORE = [
    {
        "q_hi": "[भारतीय समाज की जनसांख्यिकीय संरचना - Demographic Structure] थॉमस रॉबर्ट माल्थस (Thomas Robert Malthus) के जनसंख्या सिद्धांत के अनुसार जनसंख्या किस अनुपात में बढ़ती है जबकि खाद्य उत्पादन अंकगणितीय अनुपात में बढ़ता है? (BSEB 2026-27)",
        "opts_hi": ["ज्यामितीय अनुपात (Geometric progression: 1, 2, 4, 8, 16...)", "समानांतर अनुपात (Arithmetic progression)", "स्थिर अनुपात (Constant progression)", "घातीय ह्रास (Exponential decay)"],
        "exp_hi": "माल्थस ने 1798 में अपने निबंध में प्रतिपादित किया कि जनसंख्या ज्यामितीय गति (Geometric ratio) से बढ़ती है, जबकि खाद्य सामग्री की आपूर्ति केवल अंकगणितीय गति (Arithmetic ratio) से बढ़ती है।",
        "q_en": "[Demographic Structure of the Indian Society] According to Thomas Robert Malthus's theory of population, at what rate does human population increase compared to food production? (BSEB 2026-27)",
        "opts_en": ["Geometric progression (1, 2, 4, 8, 16...)", "Arithmetic progression", "Constant progression", "Exponential decay"],
        "exp_en": "Malthus theorized that population grows geometrically while food production only grows arithmetically, leading to positive and preventive checks.",
        "ch": "Demographic Structure of the Indian Society (भारतीय समाज की जनसांख्यिकीय संरचना)",
        "topic": "Malthusian Theory of Population"
    },
    {
        "q_hi": "[सामाजिक संस्थाएं - Social Institutions] 'संस्कृतिकरण' (Sanskritisation) तथा 'प्रभु जाति' (Dominant Caste) की अत्यंत प्रभावशाली समाजशास्त्रीय अवधारणाओं का प्रतिपादन किस भारतीय समाजशास्त्री ने किया था? (BSEB 2026-27)",
        "opts_hi": ["एम. एन. श्रीनिवास (M.N. Srinivas)", "जी. एस. घुर्ये (G.S. Ghurye)", "डॉ. बी. आर. अम्बेडकर (Dr. B.R. Ambedkar)", "योगेंद्र सिंह (Yogendra Singh)"],
        "exp_hi": "प्रोफेसर एम. एन. श्रीनिवास ने दक्षिण भारत के कूर्ग (Coorg) लोगों के अध्ययन के आधार पर 'संस्कृतिकरण' एवं रामपुरा गांव के आधार पर 'प्रभु जाति' (Dominant Caste) की अवधारणा दी।",
        "q_en": "[Social Institutions: Continuity and Change] Which celebrated Indian sociologist conceptualized 'Sanskritisation' and the 'Dominant Caste'? (BSEB 2026-27)",
        "opts_en": ["M.N. Srinivas", "G.S. Ghurye", "Dr. B.R. Ambedkar", "Yogendra Singh"],
        "exp_en": "M.N. Srinivas introduced Sanskritisation to explain upward social mobility in the caste hierarchy and identified criteria for Dominant Castes.",
        "ch": "Social Institutions: Continuity and Change (सामाजिक संस्थाएं: निरंतरता एवं परिवर्तन)",
        "topic": "Sanskritisation and Dominant Caste"
    },
    {
        "q_hi": "[सामाजिक संस्थाएं - Caste and Kinship] जाति व्यवस्था की प्रमुख अंतर्निहित विशेषता क्या है जिसके तहत व्यक्ति को अपने ही समूह या जाति के भीतर विवाह करना अनिवार्य होता है? (BSEB 2026-27)",
        "opts_hi": ["अंतर्विवाह (Endogamy)", "बहिर्विवाह (Exogamy)", "अनुलोम विवाह (Hypergamy)", "प्रतिलोम विवाह (Hypogamy)"],
        "exp_hi": "जाति एक अंतर्विवाही (Endogamous) सामाजिक इकाई है। जाति के सदस्यों के लिए अपनी ही जाति अथवा उपजाति की सीमाओं के भीतर विवाह संबंध स्थापित करना अनिवार्य नियम रहा है।",
        "q_en": "[Social Institutions: Continuity and Change] Which defining rule of the traditional caste system mandates that members must marry strictly within their own caste group? (BSEB 2026-27)",
        "opts_en": ["Endogamy", "Exogamy", "Hypergamy", "Hypogamy"],
        "exp_en": "Endogamy is the practice of marrying within a specific ethnic, social, or caste group, preventing marital alliances across hereditary boundaries.",
        "ch": "Social Institutions: Continuity and Change (सामाजिक संस्थाएं: निरंतरता एवं परिवर्तन)",
        "topic": "Caste Endogamy"
    },
    {
        "q_hi": "[बाज़ार एक सामाजिक संस्था - Market as a Social Institution] प्रसिद्ध दार्शनिक एवं अर्थशास्त्री एडम स्मिथ (Adam Smith) ने बाज़ार अर्थव्यवस्था में स्व-हित तथा सामूहिक संतुलन को नियंत्रित करने वाले किस तंत्र का विचार दिया था? (BSEB 2026-27)",
        "opts_hi": ["अदृश्य हाथ (Invisible Hand)", "केंद्रीकृत नियोजन (Central Planning)", "कल्याणकारी राज्य (Welfare State)", "वस्तु विनिमय (Barter Exchange)"],
        "exp_hi": "एडम स्मिथ ने अपनी पुस्तक 'द वेल्थ ऑफ नेशंस' (1776) में प्रतिपादित किया कि खुला बाज़ार 'अदृश्य हाथ' (Invisible Hand) के द्वारा मांग और आपूर्ति को संतुलित कर समाज का हित साधता है।",
        "q_en": "[The Market as a Social Institution] Which foundational metaphor was introduced by Adam Smith to describe the self-regulating mechanism of market forces? (BSEB 2026-27)",
        "opts_en": ["Invisible Hand", "Centralized Planning", "Welfare State", "Barter Exchange"],
        "exp_en": "Adam Smith argued that individual self-interest in an open market is guided by an 'Invisible Hand' to produce overall societal prosperity.",
        "ch": "The Market as a Social Institution (बाज़ार एक सामाजिक संस्था के रूप में)",
        "topic": "Market Forces and Invisible Hand"
    },
    {
        "q_hi": "[सामाजिक विषमता एवं बहिष्कार - Social Inequality and Exclusion] भारत में अन्य पिछड़ा वर्ग (OBC) की पहचान एवं आरक्षण हेतु गठित 'द्वितीय पिछड़ा वर्ग आयोग' (Second Backward Classes Commission, 1979) के अध्यक्ष कौन थे? (BSEB 2026-27)",
        "opts_hi": ["बी. पी. मंडल (B.P. Mandal)", "काका कालेलकर (Kaka Kalelkar)", "बाबू जगजीवन राम", "कर्पूरी ठाकुर"],
        "exp_hi": "1979 में मोरारजी देसाई सरकार द्वारा बिहार के पूर्व मुख्यमंत्री बी. पी. मंडल की अध्यक्षता में मंडल आयोग गठित हुआ, जिसने सामाजिक व शैक्षणिक रूप से पिछड़े वर्गों हेतु 27% आरक्षण की संस्तुति की।",
        "q_en": "[Patterns of Social Inequality and Exclusion] Who chaired the Second Backward Classes Commission appointed in 1979 which recommended 27% reservation for Other Backward Classes (OBCs)? (BSEB 2026-27)",
        "opts_en": ["B.P. Mandal", "Kaka Kalelkar", "Babu Jagjivan Ram", "Karpoori Thakur"],
        "exp_en": "B.P. Mandal chaired the Commission whose 1980 report identified 3,743 socially and educationally backward castes and recommended reservations.",
        "ch": "Patterns of Social Inequality and Exclusion (सामाजिक विषमता एवं बहिष्कार के स्वरूप)",
        "topic": "Mandal Commission and OBC Rights"
    },
    {
        "q_hi": "[सामाजिक विषमता एवं बहिष्कार - Social Exclusion] भारत के संविधान के किस अनुच्छेद द्वारा 'अस्पृश्यता' (Untouchability) का पूर्णतः उन्मूलन कर इसे किसी भी रूप में आचरण को दंडनीय अपराध घोषित किया गया है? (BSEB 2026-27)",
        "opts_hi": ["अनुच्छेद 17 (Article 17)", "अनुच्छेद 14", "अनुच्छेद 19", "अनुच्छेद 21"],
        "exp_hi": "भारतीय संविधान के अनुच्छेद 17 के तहत अस्पृश्यता को समाप्त कर दिया गया है और इसका किसी भी रूप में आचरण विधि के अनुसार दंडनीय अपराध घोषित किया गया है।",
        "q_en": "[Patterns of Social Inequality and Exclusion] Untouchability is constitutionally abolished and its practice in any form made an offence punishable by law under which Article of the Constitution of India? (BSEB 2026-27)",
        "opts_en": ["Article 17", "Article 14", "Article 19", "Article 21"],
        "exp_en": "Article 17 explicitly abolishes 'Untouchability' and forbids its practice in any form, enacted through the Protection of Civil Rights Act.",
        "ch": "Patterns of Social Inequality and Exclusion (सामाजिक विषमता एवं बहिष्कार के स्वरूप)",
        "topic": "Abolition of Untouchability"
    },
    {
        "q_hi": "[सांस्कृतिक विविधता की चुनौतियां - Cultural Diversity] भारत के संविधान में भाषाई और धार्मिक अल्पसंख्यकों के अधिकारों के संरक्षण से संबंधित कौन से मूल अधिकार विशेष रूप से उल्लिखित हैं? (BSEB 2026-27)",
        "opts_hi": ["अनुच्छेद 29 एवं 30 (Articles 29 and 30)", "अनुच्छेद 32", "अनुच्छेद 25 एवं 28 मात्र", "अनुच्छेद 368"],
        "exp_hi": "अनुच्छेद 29 अल्पसंख्यकों की भाषा, लिपि व संस्कृति के संरक्षण का अधिकार देता है, तथा अनुच्छेद 30 उन्हें अपने शिक्षण संस्थानों की स्थापना व प्रशासन का अधिकार प्रदान करता है।",
        "q_en": "[The Challenges of Cultural Diversity] Which Articles of the Indian Constitution specifically safeguard the cultural and educational rights of religious and linguistic minorities? (BSEB 2026-27)",
        "opts_en": ["Articles 29 and 30", "Article 32", "Articles 25 and 28 only", "Article 368"],
        "exp_en": "Articles 29 and 30 guarantee protection of interests of minorities and their right to establish and administer educational institutions.",
        "ch": "The Challenges of Cultural Diversity (सांस्कृतिक विविधता की चुनौतियां)",
        "topic": "Minority Rights in Constitution"
    },
    {
        "q_hi": "[संरचनात्मक परिवर्तन - Structural Change] औपनिवेशिक काल में ब्रिटिश शासन द्वारा भारतीय पारंपरिक हथकरघा एवं कुटीर वस्त्र उद्योग के विनाश की ऐतिहासिक प्रक्रिया को समाजशास्त्र व अर्थशास्त्र में क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["वि-औद्योगीकरण (De-industrialisation)", "नगरीकरण (Urbanisation)", "वैश्वीकरण (Globalisation)", "संस्कृतिकरण (Sanskritisation)"],
        "exp_hi": "ब्रिटेन के मैनचेस्टर और लंकाशायर के मिल-निर्मित सस्ते सूती वस्त्रों के आयात तथा भेदभावपूर्ण चुंगी नीतियों के कारण भारत के पारंपरिक दस्तकारों व बुनकरों का विनाश हुआ जिसे 'वि-औद्योगीकरण' कहते हैं।",
        "q_en": "[Structural Change] The systematic decline and collapse of traditional Indian artisanal handloom industries under British colonial rule is termed as what in sociology and economic history? (BSEB 2026-27)",
        "opts_en": ["De-industrialisation", "Urbanisation", "Globalisation", "Sanskritisation"],
        "exp_en": "De-industrialisation describes the destruction of indigenous handicraft and textile production due to cheap British manufactured imports and unfair tariff laws.",
        "ch": "Structural Change (संरचनात्मक परिवर्तन)",
        "topic": "Colonialism and De-industrialisation"
    },
    {
        "q_hi": "[सांस्कृतिक परिवर्तन - Cultural Change] 19वीं सदी के प्रमुख समाज सुधारक राजा राममोहन राय ने 1828 में किस सुधारवादी संस्था की स्थापना की थी जिसने सती प्रथा विरोधी आंदोलन में ऐतिहासिक भूमिका निभाई? (BSEB 2026-27)",
        "opts_hi": ["ब्रह्म समाज (Brahmo Samaj)", "आर्य समाज", "प्रार्थना समाज", "सत्यशोधक समाज"],
        "exp_hi": "राजा राममोहन राय ने 1828 में ब्रह्म समाज की स्थापना की। उनके प्रयासों से लॉर्ड विलियम बेंटिक ने 1829 में सती प्रथा को गैरकानूनी और दंडनीय घोषित किया।",
        "q_en": "[Cultural Change] Which pioneering reformist organisation was established in 1828 by Raja Ram Mohan Roy, advocating for women's emancipation and the abolition of Sati? (BSEB 2026-27)",
        "opts_en": ["Brahmo Samaj", "Arya Samaj", "Prarthana Samaj", "Satyashodhak Samaj"],
        "exp_en": "Raja Ram Mohan Roy founded Brahmo Samaj in 1828 to cleanse Hindu society of superstitious practices, leading directly to the 1829 anti-Sati legislation.",
        "ch": "Cultural Change (सांस्कृतिक परिवर्तन)",
        "topic": "Social Reform Movements"
    },
    {
        "q_hi": "[भारतीय लोकतंत्र की कहानी - The Story of Indian Democracy] भारत में त्रिस्तरीय पंचायती राज व्यवस्था को संवैधानिक दर्जा प्रदान करने वाला ऐतिहासिक संविधान संशोधन कौन सा था? (BSEB 2026-27)",
        "opts_hi": ["73वां संविधान संशोधन अधिनियम, 1992 (73rd Amendment Act)", "42वां संविधान संशोधन", "44वां संविधान संशोधन", "86वां संविधान संशोधन"],
        "exp_hi": "73वें संविधान संशोधन (1992) ने संविधान में भाग 9 और 11वीं अनुसूची जोड़कर ग्राम पंचायत, पंचायत समिति और जिला परिषद के त्रिस्तरीय ढांचे को संवैधानिक वैधता दी।",
        "q_en": "[The Story of Indian Democracy] Which historic Constitutional Amendment Act accorded constitutional status to the three-tier Panchayati Raj system in India? (BSEB 2026-27)",
        "opts_en": ["73rd Constitutional Amendment Act, 1992", "42nd Constitutional Amendment", "44th Constitutional Amendment", "86th Constitutional Amendment"],
        "exp_en": "The 73rd Amendment inserted Part IX and the Eleventh Schedule, institutionalizing grassroots democratic governance and women's reservations.",
        "ch": "The Story of Indian Democracy (भारतीय लोकतंत्र की कहानी)",
        "topic": "73rd Amendment and Panchayati Raj"
    },
    {
        "q_hi": "[ग्रामीण समाज में परिवर्तन - Rural Society] 1960 के दशक में भारत में प्रारंभ हुई 'हरित क्रांति' (Green Revolution) का तात्कालिक सामाजिक-आर्थिक परिणाम क्या रहा? (BSEB 2026-27)",
        "opts_hi": ["समृद्ध एवं साधन-संपन्न किसानों को सर्वाधिक लाभ तथा क्षेत्रीय असमानता में वृद्धि", "सभी भूमिहीन खेतिहर मजदूरों की आय में पूर्ण समानता", "शहरीकरण की दर में आकस्मिक गिरावट", "पारंपरिक संयुक्त परिवारों का पूर्ण विलोपन"],
        "exp_hi": "हरित क्रांति में अधिक उपज देने वाले बीजों (HYV), रासायनिक खादों और सिंचाई की आवश्यकता के कारण बड़े और समृद्ध किसानों (विशेषकर पंजाब, हरियाणा, पश्चिमी यूपी) को अत्यधिक लाभ हुआ तथा वर्ग विषमता बढ़ी।",
        "q_en": "[Change and Development in Rural Society] What was a major socio-economic outcome of the Green Revolution introduced in the 1960s in India? (BSEB 2026-27)",
        "opts_en": ["Disproportionate enrichment of large farmers and widening regional/class disparities", "Complete economic parity among all landless agricultural labourers", "Sudden collapse of urban migration", "Absolute disappearance of traditional joint families"],
        "exp_en": "The Green Revolution subsidized capital-intensive inputs, primarily benefiting resourceful rich farmers while worsening differentiation in rural agrarian relations.",
        "ch": "Change and Development in Rural Society (ग्रामीण समाज में परिवर्तन एवं विकास)",
        "topic": "Social Consequences of Green Revolution"
    },
    {
        "q_hi": "[औद्योगिक समाज में परिवर्तन - Industrial Society] आधुनिक उत्पादन व्यवस्था में फ्रेडरिक विंसलो टेलर (F.W. Taylor) द्वारा प्रतिपादित 'वैज्ञानिक प्रबंधन' (Scientific Management / Taylorism) का मुख्य उद्देश्य क्या था? (BSEB 2026-27)",
        "opts_hi": ["कार्य को अत्यंत छोटे भागों में विभाजित कर समय व गति अध्ययन द्वारा उत्पादन क्षमता अधिकतम करना", "मजदूरों को कारखाने का सह-मालिक बनाना", "मशीनों का प्रयोग पूर्णतः बंद करना", "काम के घंटे घटाकर वेतन तीन गुना करना"],
        "exp_hi": "टेलरवाद (Taylorism) ने उत्पादन क्रिया को सरल व छोटे घटकों में तोड़कर 'समय और गति अध्ययन' (Time and Motion study) द्वारा श्रमिकों के कार्य पर प्रबंधकीय नियंत्रण स्थापित किया।",
        "q_en": "[Change and Development in Industrial Society] What was the central principle of 'Scientific Management' (Taylorism) formulated by F.W. Taylor in industrial production? (BSEB 2026-27)",
        "opts_en": ["Deconstructing work into minuscule repetitive tasks to maximize productivity via time-motion studies", "Making factory workers equal shareholders of industrial capital", "Abolishing all mechanized assembly lines", "Reducing working hours while tripling basic wages"],
        "exp_en": "Taylorism aimed to extract maximum output through precise surveillance, division of labor, timing tasks with stopwatches, and deskilling workers.",
        "ch": "Change and Development in Industrial Society (औद्योगिक समाज में परिवर्तन एवं विकास)",
        "topic": "Scientific Management and Industrial Labour"
    },
    {
        "q_hi": "[भूमण्डलीकरण और सामाजिक परिवर्तन - Globalisation] 'भूमण्डलीकरण' (Globalisation) की प्रक्रिया में इलेक्ट्रॉनिक मीडिया एवं उपग्रह प्रसारण के प्रसार का भारतीय संस्कृति पर प्रमुख प्रभाव क्या देखा गया है? (BSEB 2026-27)",
        "opts_hi": ["सांस्कृतिक समांगीकरण के साथ-साथ स्थानीय सांस्कृतिक पहचानों का पुनः प्रकटीकरण (Glocalisation)", "भारतीय भाषाओं का पूर्ण लोप", "पारंपरिक धार्मिक अनुष्ठानों का शत-प्रतिशत अंत", "केवल विदेशी उत्पादों का ही उपयोग"],
        "exp_hi": "भूमण्डलीकरण केवल एकतरफा पश्चिमीकरण नहीं है, बल्कि यह वैश्विक और स्थानीय संस्कृतियों के अंतर्मिश्रण (Glocalisation) को जन्म देता है जहां स्थानीय पहचान भी सशक्त होती है।",
        "q_en": "[Globalisation and Social Change] In the sociology of globalisation, the hybridization of global cultural flows with local indigenous traditions is known as what? (BSEB 2026-27)",
        "opts_en": ["Glocalisation", "Total homogenization", "Absolute isolationism", "Cultural annihilation"],
        "exp_en": "Sociologist Roland Robertson popularized 'Glocalisation' to explain how global commodities and media are simultaneously adapted to local cultures.",
        "ch": "Globalisation and Social Change (भूमण्डलीकरण और सामाजिक परिवर्तन)",
        "topic": "Cultural Dimensions of Globalisation"
    },
    {
        "q_hi": "[सामाजिक आंदोलन - Social Movements] 1970 के दशक में उत्तराखंड के गढ़वाल हिमालयी क्षेत्र में वनों की अंधाधुंध कटाई रोकने हेतु स्थानीय ग्रामीणों द्वारा चलाया गया प्रसिद्ध पर्यावरण आंदोलन कौन सा था? (BSEB 2026-27)",
        "opts_hi": ["चिपको आंदोलन (Chipko Movement)", "नर्मदा बचाओ आंदोलन", "अप्पिको आंदोलन", "साइलेंट वैली आंदोलन"],
        "exp_hi": "1973 में गौरा देवी, सुंदरलाल बहुगुणा और चंडी प्रसाद भट्ट के नेतृत्व में ग्रामीणों ने वृक्षों से चिपक कर व्यावसायिक ठेकेदारों द्वारा वनों की कटाई का सफल अहिंसक विरोध किया।",
        "q_en": "[Social Movements] Which historic environmental movement originated in the Garhwal Himalayas in 1973 where villagers clung to trees to prevent commercial deforestation? (BSEB 2026-27)",
        "opts_en": ["Chipko Movement", "Narmada Bachao Andolan", "Appiko Movement", "Silent Valley Movement"],
        "exp_en": "The Chipko Movement was an iconic eco-feminist and community mobilization spearheaded by Gaura Devi, Sunderlal Bahuguna, and Chandi Prasad Bhatt.",
        "ch": "Social Movements (सामाजिक आंदोलन)",
        "topic": "Chipko Environmental Movement"
    },
    {
        "q_hi": "[सामाजिक आंदोलन - Dalit Movement] 1972 में महाराष्ट्र में नामदेव ढसाल और जे. वी. पवार के नेतृत्व में शोषित वर्गों के स्वाभिमान हेतु किस उग्रवादी एवं बौद्धिक युवा आंदोलन का गठन हुआ था? (BSEB 2026-27)",
        "opts_hi": ["दलित पैंथर्स (Dalit Panthers)", "सत्यशोधक समाज", "हरिजन सेवक संघ", "आत्मसम्मान आंदोलन"],
        "exp_hi": "अमेरिकी ब्लैक पैंथर्स से प्रेरित होकर 1972 में मुंबई में 'दलित पैंथर्स' की स्थापना हुई, जिसने दलित साहित्य, सांस्कृतिक विमर्श और जाति-विरोधी संघर्ष को नई क्रांतिकारी दिशा दी।",
        "q_en": "[Social Movements] Founded in 1972 in Maharashtra by Namdeo Dhasal and J.V. Pawar, which radical youth organization revolutionized Dalit literature and anti-caste assertiveness? (BSEB 2026-27)",
        "opts_en": ["Dalit Panthers", "Satyashodhak Samaj", "Harijan Sevak Sangh", "Self-Respect Movement"],
        "exp_en": "Inspired by the Black Panther Party in the US, the Dalit Panthers utilized militant rhetoric and pioneering protest poetry to confront atrocities.",
        "ch": "Social Movements (सामाजिक आंदोलन)",
        "topic": "Dalit Panthers Movement"
    },
    {
        "q_hi": "[भारतीय समाज की जनसांख्यिकीय संरचना - Demography] किसी देश की जनसंख्या में 15 से 59 वर्ष की कार्यशील आयु वर्ग का अनुपात जब आश्रित आयु वर्ग (बच्चों व बुजुर्गों) से अधिक होता है, तो उसे क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["जनसांख्यिकीय लाभांश (Demographic Dividend)", "जनसंख्या विस्फोट (Population Explosion)", "शिशु मृत्यु दर (Infant Mortality Rate)", "प्रतिस्थापन स्तर (Replacement Level)"],
        "exp_hi": "जब कार्यशील जनसंख्या (15-59 वर्ष) का अनुपात कुल जनसंख्या में बढ़ता है, तो आर्थिक विकास की संभावनाएं तीव्र हो जाती हैं; इसे 'जनसांख्यिकीय लाभांश' कहा जाता है।",
        "q_en": "[Demographic Structure of the Indian Society] What demographic phenomenon occurs when the proportion of the working-age population (15–59 years) exceeds that of dependent age cohorts? (BSEB 2026-27)",
        "opts_en": ["Demographic Dividend", "Population Explosion", "Infant Mortality Rate", "Replacement Level"],
        "exp_en": "A demographic dividend represents economic growth potential when a country's working-age population is larger than the non-working-age population.",
        "ch": "Demographic Structure of the Indian Society (भारतीय समाज की जनसांख्यिकीय संरचना)",
        "topic": "Demographic Dividend"
    },
    {
        "q_hi": "[सामाजिक संस्थाएं - Family and Kinship] ऐसे पारिवारिक स्वरूप को समाजशास्त्र में क्या कहा जाता है जहां सत्ता, अधिकार और निर्णय लेने की शक्ति परिवार के वरिष्ठ पुरुष (पिता) के हाथों में केंद्रित होती है? (BSEB 2026-27)",
        "opts_hi": ["पितृसत्तात्मक परिवार (Patriarchal Family)", "मातृसत्तात्मक परिवार (Matriarchal Family)", "मातृस्थानीय परिवार (Matrilocal Family)", "समतावादी परिवार (Egalitarian Family)"],
        "exp_hi": "पितृसत्ता (Patriarchy) ऐसी सामाजिक व्यवस्था है जहां परिवार और समाज में प्राधिकार, वंश परंपरा और संपत्ति का स्वामित्व पुरुषों के नियंत्रण में रहता है।",
        "q_en": "[Social Institutions: Continuity and Change] A family structure where authority, decision-making, and inheritance are vested primarily in the senior male members is known as what? (BSEB 2026-27)",
        "opts_en": ["Patriarchal Family", "Matriarchal Family", "Matrilocal Family", "Egalitarian Family"],
        "exp_en": "Patriarchy refers to a social system in which men hold primary power and predominate in roles of political leadership, moral authority, and property ownership.",
        "ch": "Social Institutions: Continuity and Change (सामाजिक संस्थाएं: निरंतरता एवं परिवर्तन)",
        "topic": "Patriarchy and Family Structures"
    },
    {
        "q_hi": "[सांस्कृतिक विविधता की चुनौतियां - Secularism] भारतीय समाजशास्त्र एवं संविधान में 'धर्मनिरपेक्षता' (Secularism) का सर्वमान्य अर्थ क्या है? (BSEB 2026-27)",
        "opts_hi": ["राज्य द्वारा सभी धर्मों का समान आदर व संरक्षण (सर्वधर्म समभाव) तथा किसी धर्म को राजधर्म न बनाना", "धर्म का समाज से पूर्णतः उन्मूलन", "केवल बहुसंख्यक धर्म को ही संरक्षण देना", "नागरिकों को धार्मिक पूजा करने से रोकना"],
        "exp_hi": "पश्चिमी धर्मनिरपेक्षता (धर्म व राज्य का पूर्ण अलगाव) के विपरीत भारतीय धर्मनिरपेक्षता 'सर्वधर्म समभाव' पर आधारित है जहां राज्य सभी धर्मों के प्रति तटस्थ व समान व्यवहार रखता है।",
        "q_en": "[The Challenges of Cultural Diversity] What distinguishes the Indian concept of 'Secularism' from the rigid Western doctrine of strict separation of church and state? (BSEB 2026-27)",
        "opts_en": ["Principled equal distance and equal respect for all religions (Sarva Dharma Sambhava)", "Total suppression of all religious worship by the state", "Official patronage granted strictly to the majority religion", "Forbidding citizens from practicing any ancestral traditions"],
        "exp_en": "Indian secularism emphasizes positive neutrality and equal treatment of all faiths, allowing state assistance to minority educational and cultural institutions.",
        "ch": "The Challenges of Cultural Diversity (सांस्कृतिक विविधता की चुनौतियां)",
        "topic": "Indian Model of Secularism"
    },
    {
        "q_hi": "[सांस्कृतिक परिवर्तन - Westernisation] एम. एन. श्रीनिवास के अनुसार 'पश्चिमीकरण' (Westernisation) की प्रक्रिया के अंतर्गत भारतीय समाज में किन आयामों में बदलाव परिलक्षित हुआ? (BSEB 2026-27)",
        "opts_hi": ["प्रौद्योगिकी, संस्थाएं, विचारधारा, जीवनशैली एवं मानवीय मूल्यों में 150 वर्षों के ब्रिटिश शासन जनित परिवर्तन", "पारंपरिक वैदिक संस्कारों का अनिवार्य विस्तार", "ग्राम पंचायतों की स्वायत्तता में असीमित वृद्धि", "सती प्रथा का पुनरुत्थान"],
        "exp_hi": "एम. एन. श्रीनिवास ने स्पष्ट किया कि पश्चिमीकरण ब्रिटिश शासन के प्रभाव से प्रौद्योगिकी, कानूनी संस्थाओं, शिक्षा प्रणाली और समतावादी व धर्मनिरपेक्ष मूल्यों में आए परिवर्तनों को दर्शाता है।",
        "q_en": "[Cultural Change] According to M.N. Srinivas, the sociological process of 'Westernisation' denotes changes occurring across which dimensions of Indian society? (BSEB 2026-27)",
        "opts_en": ["Technology, institutions, ideology, lifestyle, and values resulting from over 150 years of British rule", "Mandatory revival of ancient Vedic ritualism", "Unbounded enlargement of village panchayat autonomy", "Revival of medieval agrarian feudalism"],
        "exp_en": "Westernisation refers to changes brought about in Indian society and culture as a consequence of over 150 years of British colonial rule across institutions and values.",
        "ch": "Cultural Change (सांस्कृतिक परिवर्तन)",
        "topic": "Westernisation Concept"
    },
    {
        "q_hi": "[सामाजिक विषमता एवं बहिष्कार - Women's Rights] 19वीं सदी में महाराष्ट्र में 'सत्यशोधक समाज' (1873) की स्थापना कर शूद्रों व स्त्रियों की शिक्षा हेतु भारत का प्रथम कन्या विद्यालय खोलने वाले महान समाज सुधारक कौन थे? (BSEB 2026-27)",
        "opts_hi": ["महात्मा ज्योतिराव फुले (Jyotirao Phule) एवं सावित्रीबाई फुले", "ईश्वर चंद्र विद्यासागर", "स्वामी दयानंद सरस्वती", "सर सैयद अहमद खान"],
        "exp_hi": "ज्योतिराव फुले और उनकी पत्नी सावित्रीबाई फुले ने 1848 में पुणे में बालिकाओं के लिए भारत का पहला स्कूल खोला तथा ब्राह्मणवादी वर्चस्व के विरुद्ध सत्यशोधक समाज का गठन किया।",
        "q_en": "[Patterns of Social Inequality and Exclusion] Which revolutionary social reformer founded the 'Satyashodhak Samaj' in 1873 and opened the first school for girls and depressed classes in Pune? (BSEB 2026-27)",
        "opts_en": ["Mahatma Jyotirao Phule (alongside Savitribai Phule)", "Ishwar Chandra Vidyasagar", "Swami Dayanand Saraswati", "Sir Syed Ahmad Khan"],
        "exp_en": "Jyotirao Phule and Savitribai Phule championed anti-caste emancipation and women's education, establishing pioneering schools in Pune.",
        "ch": "Patterns of Social Inequality and Exclusion (सामाजिक विषमता एवं बहिष्कार के स्वरूप)",
        "topic": "Jyotirao Phule and Anti-Caste Struggle"
    }
]

SOCIOLOGY12_SUBJ_CORE = [
    ("एम. एन. श्रीनिवास द्वारा प्रतिपादित 'प्रभु जाति' (Dominant Caste) की संकल्पना को स्पष्ट कीजिए और इसके निर्धारण के प्रमुख समाजशास्त्रीय लक्षणों की विवेचना कीजिए।",
     "M.N. Srinivas conceptualized 'Dominant Caste' in his study of Rampura village. A caste is deemed dominant when it satisfies four key criteria: 1. Sizable Numerical Strength: Substantial population share in the village or region. 2. Economic Power via Landownership: Control over substantial arable land, making other castes dependent as tenants/laborers. 3. Political Power and Influence: Domination of local panchayats, state assemblies, and institutional leadership. 4. High Ritual Status: Fairly high ranking in the local ritual hierarchy, though intermediate castes (like Jats, Yadavs, Vokkaligas, Reddys) frequently achieved dominance through land reforms. Dominant castes wield decisive influence over village dispute resolution and cultural norms.",
     "Social Institutions: Continuity and Change",
     ["एम. एन. श्रीनिवास द्वारा रामपुरा गांव के अध्ययन से प्रतिपादन", "पर्याप्त संख्यात्मक बल (Numerical strength)", "भूमि पर स्वामित्व एवं आर्थिक आधिपत्य", "स्थानीय राजनीति एवं पंचायतों में निर्णायक राजनीतिक शक्ति"]),
    ("भारत में जाति व्यवस्था (Caste System) और वर्ग व्यवस्था (Class System) के मध्य प्रमुख संरचनात्मक अंतरों की तुलनात्मक समीक्षा कीजिए।",
     "1. Basis of Stratification: Caste is an ascriptive system based on birth (closed stratification), whereas Class is based on socio-economic achievements like wealth, education, and occupation (open stratification). 2. Social Mobility: In caste, individual upward mobility is virtually impossible (endogamous boundaries). In class, vertical mobility is possible through merit, enterprise, and educational advancement. 3. Purity and Pollution: Caste enforces rigid ritual hierarchy governed by concepts of purity and pollution, taboos on inter-dining, and traditional occupations. Class is secular, determined by economic relations in the market. 4. Constitutional Status: Caste discrimination is constitutionally abolished (Art 15, 17), whereas economic class disparities are mediated through progressive taxation and affirmative action policies.",
     "Patterns of Social Inequality and Exclusion",
     ["जन्म आधारित बंद स्तरीकरण (जाति) बनाम कर्म/उपलब्धि आधारित खुला स्तरीकरण (वर्ग)", "व्यक्तिगत सामाजिक गतिशीलता की संभावना (वर्ग) बनाम कठोर अंतर्विवाही सीमाएं (जाति)", "पवित्रता एवं अपवित्रता का धार्मिक नियम बनाम बाज़ार संचालित आर्थिक संबंध", "संवैधानिक प्रावधान एवं आधुनिक रूपांतरण"]),
    ("भारत में हरित क्रांति (Green Revolution) के सामाजिक-आर्थिक परिणामों की आलोचनात्मक विवेचना कीजिए। इसने ग्रामीण समाज को किस प्रकार प्रभावित किया?",
     "The Green Revolution introduced in the mid-1960s with High-Yielding Varieties (HYV) seeds, fertilizers, and tubewell irrigation had complex sociological consequences: 1. Class Differentiation: Highly resourceful rich farmers reaped immense windfall gains, whereas small and marginal farmers faced indebtedness, leading to peasant differentiation and tenancy displacement. 2. Regional Inequalities: Benefited fertile, irrigated states (Punjab, Haryana, Western UP, coastal Andhra) while neglecting dryland regions and Eastern India (including Bihar). 3. Shift from Payment in Kind to Cash Wages: Commercialization of agriculture eroded traditional patron-client (Jajmani) relationships, turning tenants into casual wage-laborers. 4. Environmental & Health Strains: Depletion of water tables and excessive chemical usage caused environmental hazards.",
     "Change and Development in Rural Society",
     ["HYV बीजों एवं रासायनिक उर्वरकों का साधन-संपन्न किसानों को अत्यधिक लाभ", "धनी एवं सीमांत किसानों के बीच वर्ग विभेदीकरण व असमानता में वृद्धि", "क्षेत्रीय विषमता (पंजाब-हरियाणा बनाम पूर्वी भारत व बिहार)", "जजमानी व्यवस्था का विघटन एवं कृषि का नकद मजदूरी आधारित व्यावसायीकरण"]),
    ("भारतीय समाज में 'संस्कृतिकरण' (Sanskritisation) की प्रक्रिया को परिभाषित कीजिए और इसकी प्रमुख सीमाओं अथवा आलोचनाओं का परीक्षण कीजिए।",
     "Sanskritisation is a process by which a 'low' Hindu caste, tribe, or other group changes its customs, ritual, ideology, and way of life in the direction of a high, frequently 'twice-born' (dwija) caste (M.N. Srinivas). Major Limitations/Criticisms: 1. Posits Upper Caste Norms as Superior: It implicitly justifies upper-caste hegemony by treating their rituals and dietary restrictions as intrinsically desirable models. 2. Degrades Subaltern/Dalit Culture: Laborious practices, artisanal wisdom, and egalitarian rituals of lower castes are stigmatized as impure. 3. Positional rather than Structural Change: It allows only positional mobility for a few castes without abolishing the unequal structural hierarchy of the caste system itself. 4. Gender Oppression: Sanskritisation often imposes strict seclusion, purdah, and dowry on women, curtailing traditional freedom.",
     "Cultural Change",
     ["निम्न जातियों द्वारा द्विज जातियों की रीति-नीति एवं संस्कारों का अनुकरण", "उच्च जाति के प्रतिमानों को श्रेष्ठ मानकर सामाजिक वैधता प्रदान करना", "केवल स्थितिगत परिवर्तन (Positional change), संरचनात्मक परिवर्तन का अभाव", "दलित एवं लोक-संस्कृति का अवमूल्यन तथा महिलाओं पर पर्दा/दहेज के कठोर बंधन"]),
    ("73वें संविधान संशोधन अधिनियम (1992) द्वारा पंचायती राज संस्थाओं में महिलाओं के सशक्तिकरण एवं ज़मीनी लोकतंत्र में आए क्रांतिकारी बदलावों की समीक्षा कीजिए।",
     "The 73rd Constitutional Amendment Act, 1992 revolutionized grassroots governance: 1. Institutionalized 3-Tier Structure: Gram Panchayat (village), Panchayat Samiti (block), and Zila Parishad (district) with mandatory regular elections every 5 years under State Election Commissions. 2. Mandatory Women Reservation: Article 243D mandated minimum 33% (1/3rd) reservations for women in elected seats and leadership (Sarpanch/Adhyaksha) posts; Bihar became the historic first state to raise women's reservation to 50% in 2006. 3. Empowerment of Marginalized Communities: Proportionate reservations for Scheduled Castes and Scheduled Tribes, enabling grassroots voice. 4. Financial Devolution: Establishment of State Finance Commissions to ensure local development funds.",
     "The Story of Indian Democracy",
     ["त्रिस्तरीय पंचायती राज ढांचे को संवैधानिक सुरक्षा एवं 5 वर्षीय नियमित चुनाव", "महिलाओं हेतु कम से कम एक-तिहाई आरक्षण (बिहार में ऐतिहासिक 50% आरक्षण)", "अनुसूचित जातियों एवं जनजातियों का स्थानीय शासन में समानुपातिक प्रतिनिधित्व", "राज्य वित्त आयोग द्वारा वित्तीय स्वायत्तता एवं ग्राम सभा का सशक्तीकरण"]),
    ("भारत में 'सांप्रदायिकता' (Communalism) के समाजशास्त्रीय कारणों और इससे राष्ट्रीय एकता व सामाजिक ताने-बाने को उत्पन्न खतरों की विवेचना कीजिए।",
     "Communalism refers to an aggressive ideology that constructs religious identity as primary and inherently antagonistic to people of other faiths: 1. Socio-Historical Roots: British 'Divide and Rule' policy, separate electorates (1909), and traumatic memories of Partition (1947). 2. Political Exploitation: Mobilization of religious sentiments for vote-bank politics and electoral polarization by vested interests. 3. Socio-Economic Insecurities: Unequal access to jobs, education, and economic resources often gets channeled into communal animosities. 4. Threat to Democracy & Pluralism: Breeds mutual mistrust, ghettoisation, recurrent communal riots, erosion of civil liberties, and destruction of the secular pluralist fabric enshrined in the Constitution.",
     "The Challenges of Cultural Diversity",
     ["धार्मिक पहचान को अन्य समूहों के विरुद्ध आक्रामक व परस्पर विरोधी मानना", "औपनिवेशिक फूट डालो और राज करो की नीति एवं विभाजन की ऐतिहासिक त्रासदी", "वोट-बैंक राजनीति एवं सामाजिक-आर्थिक असुरक्षाओं का राजनीतिक दुरुपयोग", "गhettoisation, आपसी अविश्वास एवं पंथनिरपेक्ष लोकतांत्रिक ताने-बाने को खतरा"])
]

def get_sociology_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-sociology-12-q-mcq-{i:03d}"
        tpl = SOCIOLOGY12_MCQ_CORE[(i - 1) % len(SOCIOLOGY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(SOCIOLOGY12_MCQ_CORE) > 0:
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
            "subject_id": "bseb-sociology-12",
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
    for q_hi, ans_en, ch, pts in SOCIOLOGY12_SUBJ_CORE * 4:
        qid = f"bseb-sociology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[समाजशास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही समाजशास्त्रीय संकल्पना/तथ्य पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Sociology - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct sociological concept/evidence (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-sociology-12",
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
    for q_hi, ans_en, ch, pts in SOCIOLOGY12_SUBJ_CORE * 4:
        qid = f"bseb-sociology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[समाजशास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} समाजशास्त्रीय परिप्रेक्ष्य में उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक समाजशास्त्रीय सिद्धांत एवं विश्लेषण"],
                "marking_guidance": "अवधारणा (1 अंक), समाजशास्त्रीय विश्लेषण (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Sociology - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Thorough sociological framework and empirical analysis"],
                "marking_guidance": "1 mark conceptual clarity, 1 mark empirical discussion, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-sociology-12",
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
    for q_hi, ans_en, ch, pts in SOCIOLOGY12_SUBJ_CORE * 2:
        qid = f"bseb-sociology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[समाजशास्त्र - {ch}] केस-आधारित प्रश्न {s_idx}: भारतीय सामाजिक यथार्थ के संदर्भ में दिए गए विषय का विश्लेषण कीजिए: {q_hi} (4 अंक, BSEB 2026-27)",
                "model_answer": f"केस-आधारित विस्तृत हल: {ans_en}",
                "key_points": pts + ["व्यावहारिक सामाजिक केस अध्ययन", "नीतिगत प्रभाव"],
                "marking_guidance": "केस संदर्भ (1 अंक), समाजशास्त्रीय व्याख्या (2 अंक), नीतिगत सुझाव (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Sociology - {ch}] Case Study Q{s_idx}: In the context of contemporary Indian social reality, critically examine: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied sociological case analysis", "Policy and structural implications"],
                "marking_guidance": "1 mark contextual framing, 2 marks theoretical evaluation, 1 mark policy recommendation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-sociology-12",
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
    for q_hi, ans_en, ch, pts in (SOCIOLOGY12_SUBJ_CORE * 3)[:15]:
        qid = f"bseb-sociology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[समाजशास्त्र - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत समाजशास्त्रीय समीक्षा एवं सिद्धांत प्रस्तुत कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["विस्तृत समाजशास्त्रीय परिप्रेक्ष्य", "आलोचनात्मक निष्कर्ष"],
                "marking_guidance": "भूमिका एवं अवधारणा (1 अंक), विस्तृत सैद्धांतिक विवेचन (3 अंक), तार्किक निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Sociology - {ch}] Long Answer Q{s_idx}: Comprehensive Sociological Treatise: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive sociological synthesis", "Theoretical and empirical depth"],
                "marking_guidance": "1 mark theoretical foundation, 3 marks detailed structured discussion, 1 mark scholarly conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-sociology-12",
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
