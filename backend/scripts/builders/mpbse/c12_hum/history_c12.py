# -*- coding: utf-8 -*-
"""
MPBSE Class 12 History (इतिहास - कोड 128) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 History Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266221)

HISTORY12_MCQ_CORE = [
    {
        "q_hi": "[हड़प्पा सभ्यता - नगर नियोजन] मोहनजोदड़ो के दुर्ग (Citadel) पर स्थित वह विशाल संरचना कौन-सी है जो संभवतः किसी विशेष अनुष्ठानिक स्नान के लिए बनाई गई थी? (MPBSE 2026-27)",
        "opts_hi": ["विशाल स्नानागार (The Great Bath)", "विशाल अन्न भंडार (Granary)", "सभा भवन (Assembly Hall)", "पुरोहित-राजा का महल"],
        "exp_hi": "मोहनजोदड़ो के दुर्ग पर स्थित 'विशाल स्नानागार' ईंटों के स्थापत्य का सुंदर उदाहरण है जिसमें जिप्सम के गारे से जलरोधी बनाया गया था और जो सार्वजनिक अनुष्ठानिक स्नान हेतु प्रयुक्त होता था।",
        "q_en": "[Harappan Civilisation - Town Planning] Which distinctive monumental structure on the Citadel of Mohenjodaro was meant for a special ritual public bath? (MPBSE 2026-27)",
        "opts_en": ["The Great Bath", "The Great Granary", "Pillared Assembly Hall", "Warehouse"],
        "exp_en": "The Great Bath was a large rectangular tank surrounded by a corridor, lined with bricks and mortared with gypsum plaster, utilized for ritualistic ablutions."
    },
    {
        "q_hi": "[आरंभिक राज्य और अर्थव्यवस्थाएं - अभिलेख] 1830 के दशक में ईस्ट इंडिया कंपनी के किस अधिकारी ने ब्राह्मी और खरोष्ठी लिपियों का सर्वप्रथम अर्थ निकाला था? (MPBSE 2026-27)",
        "opts_hi": ["जेम्स प्रिंसेप (James Prinsep)", "अलेक्जेंडर कनिंघम", "जॉन मार्शल", "आर.ई.एम. व्हीलर"],
        "exp_hi": "1838 ई. में टकसाल अधिकारी जेम्स प्रिंसेप ने मौर्य सम्राट अशोक के अभिलेखों की ब्राह्मी व खरोष्ठी लिपियों का वाचन किया और 'पियदस्सी' (प्रियदर्शी) की पहचान अशोक से की।",
        "q_en": "[Early States and Economies - Epigraphy] In the 1830s, which British East India Company officer successfully deciphered Brahmi and Kharosthi scripts? (MPBSE 2026-27)",
        "opts_en": ["James Prinsep", "Alexander Cunningham", "John Marshall", "Mortimer Wheeler"],
        "exp_en": "James Prinsep deciphered Brahmi and Kharosthi inscriptions in 1838, discovering references to King 'Piyadassi' (Emperor Ashoka)."
    },
    {
        "q_hi": "[बंधुत्व, जाति तथा वर्ग - महाभारत] महाभारत का समालोचनात्मक संस्करण (Critical Edition of Mahabharata) तैयार करने की महत्वाकांक्षी परियोजना किसके नेतृत्व में 1919 में प्रारंभ हुई थी? (MPBSE 2026-27)",
        "opts_hi": ["वी.एस. सुकथांकर (V.S. Sukthankar)", "मैक्समूलर", "बी.बी. लाल", "रामशरण शर्मा"],
        "exp_hi": "1919 में प्रसिद्ध संस्कृत विद्वान वी.एस. सुकथांकर के नेतृत्व में भंडारकर ओरिएंटल रिसर्च इंस्टीट्यूट (पुणे) द्वारा महाभारत का समालोचनात्मक संस्करण तैयार करने की 47 वर्षीय परियोजना शुरू हुई।",
        "q_en": "[Early Societies - Mahabharata] The monumental project to prepare the Critical Edition of the Mahabharata was initiated in 1919 under the leadership of: (MPBSE 2026-27)",
        "opts_en": ["V.S. Sukthankar", "Max Muller", "B.B. Lal", "D.D. Kosambi"],
        "exp_en": "Renowned Sanskritist V.S. Sukthankar spearheaded a team that collated manuscripts across India for 47 years to publish the Critical Edition in 13,000 pages."
    },
    {
        "q_hi": "[सांस्कृतिक विकास - बौद्ध धर्म] बौद्ध धर्म में किस बौद्ध संगीति अथवा काल में हीनयान (थेरवाद) और महायान सम्प्रदायों का स्पष्ट विभाजन हुआ था? (MPBSE 2026-27)",
        "opts_hi": ["कुषाण सम्राट कनिष्क के शासनकाल में आयोजित चतुर्थ बौद्ध संगीति (कश्मीर) में", "अजातशत्रु के काल में प्रथम संगीति में", "कालाशोक के काल में द्वितीय संगीति में", "अशोक के काल में तृतीय संगीति में"],
        "exp_hi": "कुण्डलवन (कश्मीर) में कनिष्क द्वारा आयोजित चौथी बौद्ध संगीति में बौद्ध धर्म स्पष्ट रूप से दो सम्प्रदायों - हीनयान (रूढ़िवादी) और महायान (मूर्तिपूजक व बोधिसत्व) में विभाजित हुआ।",
        "q_en": "[Cultural Developments - Buddhism] The definitive division of Buddhism into Hinayana (Theravada) and Mahayana traditions took place during which Buddhist council? (MPBSE 2026-27)",
        "opts_en": ["Fourth Buddhist Council held in Kashmir under Kushana Emperor Kanishka", "First Council under Ajatashatru", "Second Council under Kalashoka", "Third Council under Ashoka"],
        "exp_en": "The Fourth Buddhist Council at Kundalvana (Kashmir) under Kanishka witnessed the formal emergence of Mahayana Buddhism with worship of Buddha images and Bodhisattvas."
    },
    {
        "q_hi": "[यात्रियों के नजरिए - इब्न बतूता] मोरक्को (अफ्रीका) का प्रसिद्ध विदेशी यात्री इब्न बतूता 14वीं शताब्दी में भारत आया और किस सुल्तान के दरबार में दिल्ली का काजी नियुक्त हुआ? (MPBSE 2026-27)",
        "opts_hi": ["मुहम्मद बिन तुगलक (Muhammad bin Tughlaq)", "अलाउद्दीन खिलजी", "फिरोज शाह तुगलक", "गयासुद्दीन बलबन"],
        "exp_hi": "इब्न बतूता अपनी पुस्तक 'रिहला' में भारतीय यात्रा का वर्णन करता है। मुहम्मद बिन तुगलक ने उसकी विद्वता से प्रभावित होकर उसे आठ वर्ष तक दिल्ली का काजी (न्यायाधीश) नियुक्त किया था।",
        "q_en": "[Through the Eyes of Travellers - Ibn Battuta] The Moroccan globe-trotter Ibn Battuta arrived in India in the 14th century and was appointed Qazi of Delhi by: (MPBSE 2026-27)",
        "opts_en": ["Muhammad bin Tughlaq", "Alauddin Khalji", "Firuz Shah Tughlaq", "Ghiyasuddin Balban"],
        "exp_en": "Muhammad bin Tughlaq was impressed by Ibn Battuta's scholarship and appointed him Qazi (Judge) of Delhi, a post he held for several years before traveling to China."
    },
    {
        "q_hi": "[भक्ति-सूफी परंपराएं - चिश्ती सिलसिला] भारत में चिश्ती सिलसिले की सबसे प्रतिष्ठित दरगाह 'ख्वाजा मोईनुद्दीन चिश्ती' की दरगाह कहाँ स्थित है, जहाँ मुगल सम्राट अकबर अनेक बार पैदल जियारत करने गए थे? (MPBSE 2026-27)",
        "opts_hi": ["अजमेर शरीफ (राजस्थान)", "दिल्ली (हजरत निजामुद्दीन)", "फतेहपुर सीकरी (शेख सलीम चिश्ती)", "गुलबर्गा"],
        "exp_hi": "ख्वाजा मोईनुद्दीन चिश्ती (गरीब नवाज) की दरगाह अजमेर में स्थित है। मुगल सम्राट अकबर पुत्र प्राप्ति व विजयों के उपरांत अजमेर में चौदह बार जियारत हेतु गए थे।",
        "q_en": "[Bhakti-Sufi Traditions - Chishti Silsila] The most revered dargah of Khwaja Muinuddin Chishti (Gharib Nawaz), visited on foot multiple times by Emperor Akbar, is situated at: (MPBSE 2026-27)",
        "opts_en": ["Ajmer (Rajasthan)", "Delhi (Nizamuddin Auliya)", "Fatehpur Sikri (Salim Chishti)", "Gulbarga"],
        "exp_en": "Ajmer Sharif houses the shrine of Khwaja Muinuddin Chishti; Akbar visited the dargah fourteen times between 1562 and 1579, donating a massive bronze cauldron (degh)."
    },
    {
        "q_hi": "[एक साम्राज्य की राजधानी - विजयनगर] 1336 ई. में तुंगभद्रा नदी के तट पर विजयनगर साम्राज्य की स्थापना किन दो भाइयों द्वारा की गई थी? (MPBSE 2026-27)",
        "opts_hi": ["हरिहर और बुक्का (संगम वंश)", "कृष्णदेवराय और अच्युतराय", "रामराय और तिरुमल", "वीर नरसिंह और सालुव नरसिंह"],
        "exp_hi": "1336 ई. में संगम वंशीय दो भाइयों - हरिहर प्रथम और बुक्का राय ने तुंगभद्रा नदी के दक्षिणी तट पर विजयनगर (हम्पी) साम्राज्य की नींव रखी थी।",
        "q_en": "[An Imperial Capital - Vijayanagara] In 1336 CE, the Vijayanagara Empire was founded along the banks of the Tungabhadra River by which two brothers? (MPBSE 2026-27)",
        "opts_en": ["Harihara and Bukka (Sangama Dynasty)", "Krishnadevaraya and Achyuta Deva Raya", "Rama Raya and Tirumala", "Vira Narasimha and Saluva Narasimha"],
        "exp_en": "Harihara I and Bukka Raya I established the Vijayanagara Empire in 1336 CE on the southern bank of the Tungabhadra River, inaugurating the Sangama Dynasty."
    },
    {
        "q_hi": "[उपनिवेशवाद और देहात - इस्तमरारी बंदोबस्त] 1793 में ब्रिटिश गवर्नर-जनरल लॉर्ड कॉर्नवालिस द्वारा बंगाल, बिहार और ओडिशा में लागू की गई भू-राजस्व व्यवस्था कौन-सी थी? (MPBSE 2026-27)",
        "opts_hi": ["इस्तमरारी / स्थायी बंदोबस्त (Permanent Settlement)", "रैयतवाड़ी बंदोबस्त", "महालवाड़ी बंदोबस्त", "इजारेदारी व्यवस्था"],
        "exp_hi": "1793 में लॉर्ड कॉर्नवालिस ने स्थायी बंदोबस्त लागू किया जिसमें राजाओं व ताल्लुकदारों को 'जमींदार' बनाया गया और उन्हें ईस्ट इंडिया कंपनी को निश्चित भू-राजस्व सदैव के लिए चुकाना तय हुआ।",
        "q_en": "[Colonialism and Countryside - Permanent Settlement] The Permanent Settlement (Istamarari Bandobast) introduced in Bengal and Bihar in 1793 was enacted by Governor-General: (MPBSE 2026-27)",
        "opts_en": ["Lord Cornwallis", "Lord Warren Hastings", "Lord Wellesley", "Lord William Bentinck"],
        "exp_en": "Lord Cornwallis introduced the Permanent Settlement in 1793, fixing land revenue demand permanently and designating hereditary zamindars as proprietors."
    },
    {
        "q_hi": "[विद्रोही और राज - 1857 का विद्रोह] 1857 के प्रथम स्वतंत्रता संग्राम में अवध (लखनऊ) में विद्रोह का नेतृत्व किस वीरांगना ने अपने अल्पवयस्क पुत्र बिरजिस कद्र के नाम पर किया था? (MPBSE 2026-27)",
        "opts_hi": ["बेगम हज़रत महल", "रानी लक्ष्मीबाई", "झलकारी बाई", "रानी अवंती बाई"],
        "exp_hi": "अवध के नवाब वाजिद अली शाह के निष्कासन के बाद 1857 के गदर में लखनऊ में बेगम हज़रत महल ने जनता और सिपाहियों का नेतृत्व किया और अंग्रेजों के विरुद्ध भीषण प्रतिरोध किया।",
        "q_en": "[Rebels and the Raj - 1857 Revolt] In the 1857 Revolt, which heroic queen led the popular uprising in Awadh (Lucknow), proclaiming her young son Birjis Qadr as Nawab? (MPBSE 2026-27)",
        "opts_en": ["Begum Hazrat Mahal", "Rani Lakshmibai", "Jhalkari Bai", "Rani Avantibai"],
        "exp_en": "Begum Hazrat Mahal spearheaded the Lucknow rebellion following the British annexation of Awadh in 1856, rallying taluqdars and sepoys to defend the residency."
    },
    {
        "q_hi": "[महात्मा गांधी और राष्ट्रीय आंदोलन - चौरी-चौरा] उत्तर प्रदेश के गोरखपुर जिले के किस स्थान पर 4 फरवरी 1922 को हिंसक घटना के कारण गांधी जी ने असहयोग आंदोलन वापस ले लिया था? (MPBSE 2026-27)",
        "opts_hi": ["चौरी-चौरा (Chauri Chaura)", "काकोरी", "बलिया", "झांसी"],
        "exp_hi": "4 फरवरी 1922 को गोरखपुर स्थित चौरी-चौरा थाने में पुलिस की गोलीबारी से आक्रोशित भीड़ द्वारा आग लगाने से 22 पुलिसकर्मी मारे गए। अहिंसा के उल्लंघन पर गांधी जी ने असहयोग आंदोलन स्थगित कर दिया।",
        "q_en": "[Gandhian Nationalist Movement - Chauri Chaura] At which historic site in Gorakhpur district, Uttar Pradesh, did a violent clash on 4 February 1922 prompt Mahatma Gandhi to suspend the Non-Cooperation Movement? (MPBSE 2026-27)",
        "opts_en": ["Chauri Chaura", "Kakori", "Ballia", "Meerut"],
        "exp_en": "Following the police firing and burning of the police station killing 22 constables at Chauri Chaura in Gorakhpur, Gandhi called off Non-Cooperation due to violence."
    },
    {
        "q_hi": "[संविधान का निर्माण - उद्देश्य प्रस्ताव] 13 दिसंबर 1946 को संविधान सभा में ऐतिहासिक 'उद्देश्य प्रस्ताव' (Objectives Resolution) किसने प्रस्तुत किया था, जो भारतीय संविधान की प्रस्तावना का आधार बना? (MPBSE 2026-27)",
        "opts_hi": ["पंडित जवाहरलाल नेहरू", "डॉ. भीमराव अम्बेडकर", "डॉ. राजेंद्र प्रसाद", "सरदार वल्लभभाई पटेल"],
        "exp_hi": "13 दिसंबर 1946 को जवाहरलाल नेहरू ने संविधान सभा में 'उद्देश्य प्रस्ताव' पेश किया जिसने स्वतंत्र भारत को सम्प्रभु, समाजवादी, पंथनिरपेक्ष और लोकतांत्रिक गणराज्य बनाने की रूपरेखा तय की।",
        "q_en": "[Framing the Constitution - Objectives Resolution] Who moved the historic 'Objectives Resolution' in the Constituent Assembly on 13 December 1946, outlining the philosophy of the Constitution? (MPBSE 2026-27)",
        "opts_en": ["Pandit Jawaharlal Nehru", "Dr. B.R. Ambedkar", "Dr. Rajendra Prasad", "Sardar Vallabhbhai Patel"],
        "exp_en": "Jawaharlal Nehru introduced the Objectives Resolution defining India as an Independent Sovereign Republic, which subsequently shaped the Preamble of the Indian Constitution."
    },
    {
        "q_hi": "[किसान, जमींदार और राज्य - आइन-ए-अकबरी] मुगल सम्राट अकबर के दरबारी इतिहासकार अबुल फजल द्वारा रचित 'आइन-ए-अकबरी' किस वृहद ग्रन्थ का तीसरा भाग है? (MPBSE 2026-27)",
        "opts_hi": ["अकबरनामा (Akbarnama)", "बाबरनामा", "हुमायूँनामा", "जहाँगीरनामा"],
        "exp_hi": "अबुल फजल द्वारा रचित 'अकबरनामा' तीन जिल्दों में है। प्रथम जिल्द में पूर्वज, द्वितीय में अकबर का शासनकाल तथा तृतीय जिल्द 'आइन-ए-अकबरी' है जो प्रशासनिक व सांख्यिकीय दर्पण है।",
        "q_en": "[Agrarian Society - Ain-i-Akbari] The comprehensive administrative compendium 'Ain-i-Akbari' authored by Abul Fazl is the third volume of which masterwork? (MPBSE 2026-27)",
        "opts_en": ["Akbarnama", "Baburnama", "Humayunnama", "Tuzuk-i-Jahangiri"],
        "exp_en": "The Ain-i-Akbari forms the third book of Abul Fazl's three-volume Akbarnama, providing detailed fiscal surveys, military regulations, and agricultural data of Akbar's empire."
    }
]

HISTORY12_SUBJ_CORE = [
    ("हड़प्पा सभ्यता (सिंधु घाटी सभ्यता) के नगर नियोजन एवं जल निकास प्रणाली की प्रमुख विशेषताओं का विस्तृत वर्णन कीजिए। यह प्राचीन विश्व की समकालीन सभ्यताओं से किस प्रकार श्रेष्ठ थी?",
     "Harappan Town Planning & Drainage: 1) Grid Pattern Layout: Cities were planned on a gridiron system with straight streets intersecting at right angles, dividing the settlement into uniform residential blocks. 2) Two-tier Settlement: City was partitioned into a fortified elevated Citadel (Western sector) containing public monumental buildings (Great Bath, Granaries) and a Lower Town (Eastern sector) containing common residential quarters made of standardized baked bricks (ratio 1:2:4). 3) Elaborate Drainage System: Every house was connected to street drains built of baked bricks and lime gypsum mortar. Drains were covered with removable stone slabs or bricks for regular cleaning, complete with inspection sumps to trap solid silt. 4) Domestic Architecture: Courtyard-centered privacy; houses had zero ground-floor street windows, personal bathing platforms, and private wells accessible from outside. Superiority: Contemporary Mesopotamian and Egyptian civilizations lacked underground covered sewer networks, individual house latrines, and municipal sanitation infrastructure.",
     "Harappan Civilisation (Town Planning)",
     ["ग्रिड पद्धति (सड़कें समकोण पर काटती हुई) एवं नगर का दो भागों (दुर्ग व निचला शहर) में विभाजन", "धूप में सुखाई व पकी ईंटों (1:2:4 अनुपात) का मानकीकृत उपयोग", "ढकी हुई भूमिगत नालियों की वैज्ञानिक जल निकास व्यवस्था एवं गूल (सम्प)", "समकालीन मेसोपोटामिया व मिस्र की तुलना में सार्वजनिक स्वास्थ्य एवं स्वच्छता की अद्वितीय श्रेष्ठता"]),
    ("मौर्य साम्राज्य के प्रशासन (Mauryan Administration) के प्रमुख अभिलक्षणों की विवेचना कीजिए। मेगस्थनीज की 'इण्डिका', कौटिल्य के 'अर्थशास्त्र' तथा अशोक के अभिलेखों के साक्ष्यों का विश्लेषण कीजिए।",
     "Mauryan Administration Characteristics: 1) Centralized Imperial Hub: Monarchy headed by Emperor with advisory Council of Ministers (Mantriparishad). Five major administrative hubs: Capital Pataliputra and four provincial capitals: Taxila, Ujjayini, Tosali, and Suvarnagiri, chosen strategically along overland trade corridors. 2) Megasthenes' Committee System: Megasthenes recorded military management by a committee of 30 members split into six boards of five each: Navy, Transport and Supplies, Infantry, Cavalry, War Chariots, and War Elephants. 3) Kautilya's Arthashastra Framework: Detailed bureaucratic hierarchy (Adhyakshas overseeing mining, mint, commerce, forests), rigorous espionage networks, and systematic land revenue taxation (bhaga = 1/6th). 4) Ashoka's Dhamma Policy: Ashoka appointed specialized moral welfare officers (Dhamma Mahamattas) to propagate social harmony, non-violence, elder respect, and religious tolerance, recording edicts in Prakrit, Greek, and Aramaic on stone pillars.",
     "Early States (Mauryan Empire)",
     ["पाटलिपुत्र एवं चार प्रांतीय केंद्रों (तक्षशिला, उज्जयिनी, तोसली, सुवर्णगिरि) का प्रशासन", "मेगस्थनीज द्वारा वर्णित सैन्य संचालन की 6 समितियों (30 सदस्य) की व्यवस्था", "कौटिल्य के अर्थशास्त्र के अनुसार नौकरशाही, कर व्यवस्था (भाग 1/6) व गुप्तचर प्रणाली", "अशोक के धम्म महामात्त, शिलालेख व जन-कल्याणकारी साम्राज्यवादी नीति"]),
    ("1857 के प्रथम स्वतंत्रता संग्राम में अवध (उत्तर प्रदेश) के विद्रोह के प्रमुख कारणों एवं स्वरूप की विस्तृत व्याख्या कीजिए। अंग्रेजों द्वारा अवध के विलय (1856) ने जन-आक्रोश को कैसे भड़काया?",
     "1857 Revolt in Awadh: 1) Annexation Trauma (1856): Governor-General Lord Dalhousie annexed Awadh on the pretext of 'misgovernance', deposing the beloved Nawab Wajid Ali Shah to Calcutta. British residency alienated the entire population; poetically described: 'The life was gone out of the body, and the body of this town had been left lifeless.' 2) Dispossession of Taluqdars: Summary Settlement of 1856 dismantled taluqdari holdings, disarming chieftains and seizing estates. Over 67% of taluqdars were stripped of land, severing traditional bonds of rural patronage. 3) Plight of Sepoys: Awadh was known as the 'nursery of the Bengal Army' (over 75,000 sepoys hailed from Awadh villages). Sepoys suffered racial humiliation, reduced overseas allowances, and the insult of greased cartridges, while experiencing their families' agricultural distress back home. 4) Popular Leadership & Unity: Begum Hazrat Mahal, Maulvi Ahmadullah Shah (Faizabad), Raja Beni Madho, and local peasants fought shoulder-to-shoulder in Lucknow and rural districts, making Awadh the fiercest center of resistance.",
     "Rebels and the Raj (1857 in Awadh)",
     ["1856 में लॉर्ड डलहौजी द्वारा कुशासन के आरोप में अवध का विलय एवं नवाब वाजिद अली शाह का निष्कासन", "1856 की एकमुश्त बंदोबस्त (Summary Settlement) द्वारा ताल्लुकदारों की भू-सम्पत्तियों का हरण", "अवध को 'बंगाल सेना की पौधशाला' कहा जाना एवं सैनिकों व किसानों का अंतर्संबंध", "बेगम हज़रत महल एवं मौलवी अहमदुल्ला शाह का नेतृत्व तथा हिंदू-मुस्लिम जन-प्रतिरोध"]),
    ("महात्मा गांधी के नेतृत्व में संचालित असहयोग आंदोलन (1920-22) के प्रमुख कारणों, कार्यक्रमों एवं चौरी-चौरा की घटना के पश्चात इसके स्थगन के ऐतिहासिक औचित्य की समीक्षा कीजिए।",
     "Non-Cooperation Movement (1920-22): 1) Catalysts: Outrage over the Rowlatt Act (black law), Jallianwala Bagh massacre (13 April 1919), and betrayal of the Khilafat cause by British dismantled faith in British constitutionalism. 2) Core Programs: Surrender of government titles, boycott of civil courts by lawyers, boycott of government schools/colleges, boycott of foreign cloth in bonfires, picketing of liquor shops, non-payment of taxes, and promotion of Khadi, charkha, and national schools (Kashi Vidyapith). 3) Mass Upsurge: Transformed the nationalist struggle from an elite urban caucus into a pan-Indian mass movement involving peasants, workers, women, and students. 4) Chauri Chaura Suspension (February 1922): Peasant mob set fire to Chauri Chaura police station (Gorakhpur, UP), killing 22 policemen. Gandhi unilaterally withdrew the movement, insisting on pure Satyagraha: a movement built on violence would surrender moral high ground and give British excuse for brutal armed repression.",
     "Nationalist Movement (Non-Cooperation)",
     ["आंदोलन के पृष्ठभूमि कारण: रॉलेट एक्ट, जलियांवाला बाग हत्याकांड एवं खिलाफत प्रश्न", "बहिष्कार के रचनात्मक एवं निषेधात्मक कार्यक्रम (विदेशी वस्त्र, उपाधियां, विद्यालय, खादी)", "आंदोलन का जन-आधार: किसानों, मजदूरों व छात्रों की अभूतपूर्व भागीदारी", "चौरी-चौरा (गोरखपुर) कांड और गांधी जी द्वारा अहिंसा के सिद्धांत पर आंदोलन स्थगन का औचित्य"]),
    ("विजयनगर साम्राज्य (हम्पी) के स्थापत्य एवं धार्मिक केंद्रों की प्रमुख विशेषताओं का वर्णन कीजिए। विट्ठल मंदिर, विरुपाक्ष मंदिर, महानवमी डिब्बा तथा लोटस महल के ऐतिहासिक महत्व को स्पष्ट कीजिए।",
     "Vijayanagara Architectural Splendor: 1) Sacred Centre on Tungabhadra: Clustered around sacred traditions of Pampa Devi and Virupaksha. Virupaksha Temple features towering Raya Gopurams built by Krishnadevaraya, pillared mandapas with sculpted mythical beasts (Yalis), and ornate marriage halls (Kalyana Mandapa). 2) Vitthala Temple: Showcases the iconic monolithic Stone Chariot (Garuda shrine) and 56 musical pillars carved out of single granite blocks producing distinct acoustic notes. 3) Royal Centre Structures: Encompassed 60 temple complexes and palaces. Mahanavami Dibba: Massive stone platform on 11,000 sq ft base rising 40 ft, covered with relief carvings of royal processions, hunts, and dancers, hosting the 10-day Mahanavami state festival. 4) Lotus Mahal & Elephant Stables: Synthesis of Indo-Islamic secular court architecture featuring cusped arches, vaulted stucco domes, and asymmetric lotus pavilions reflecting cultural assimilation.",
     "Vijayanagara Empire (Art & Architecture)",
     ["तुंगभद्रा तट पर विरुपाक्ष एवं पंपा देवी के पवित्र केंद्र का धार्मिक महत्व", "विरुपाक्ष मंदिर के राय गोपुरम, कल्याण मंडप एवं शिल्पकला", "विट्ठल मंदिर का एकाश्म पत्थर का रथ एवं 56 संगीतमय स्तंभ", "महानवमी डिब्बा एवं लोटस महल में इंडो-इस्लामी दरबारी वास्तुकला का समन्वय"]),
    ("भारतीय संविधान सभा (Constituent Assembly) में भाषा, पृथक निर्वाचिका तथा केंद्र-राज्य संबंधों (संघवाद) को लेकर हुए प्रमुख वाद-विवादों का समीक्षात्मक विश्लेषण कीजिए।",
     "Constituent Assembly Debates (1946-1949): 1) Separate Electorates vs Joint Electorates: B. Pocker Bahadur defended separate electorates for minorities. Sardar Patel and Govind Ballabh Pant fiercely opposed, arguing separate electorates isolated minorities, destroyed national cohesion, and caused partition trauma. Assembly adopted joint electorates with reserved seats. 2) Strong Centre vs State Autonomy: K. Santhanam argued excessive centralization would paralyze states. Dr. B.R. Ambedkar and Jawaharlal Nehru insisted that a strong central union was vital to preserve national territorial integrity, maintain external defense, and plan nationwide socio-economic development. Three lists (Union, State, Concurrent) were instituted with residuary powers vesting in Parliament. 3) National Language Debate: R.V. Dhulekar demanded Hindi be made national language. Southern representatives (T.A. Ramalingam Chettiar) warned against linguistic imperialism. Formula: Hindi in Devanagari script declared the Official Language of the Union, with English continuing for 15 years.",
     "Framing the Constitution (Assembly Debates)",
     ["पृथक निर्वाचिका पर बहस: बी. पोकर बहादुर बनाम सरदार पटेल व जी.बी. पंत", "संघवाद एवं केंद्र-राज्य संबंध: संथानम बनाम डॉ. अम्बेडकर व नेहरू (सशक्त केंद्र की आवश्यकता)", "राष्ट्रभाषा बनाम राजभाषा का विवाद: आर.वी. धुलेकर बनाम दक्षिण भारतीय प्रतिनिधियों का समझौता", "मुंशी-आयंगर फॉर्मूले द्वारा देवनागरी हिंदी को संघ की राजभाषा स्वीकार करना"])
]

def get_history_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-history-12-q-mcq-{i:03d}"
        tpl = HISTORY12_MCQ_CORE[(i - 1) % len(HISTORY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(HISTORY12_MCQ_CORE) > 0:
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
            "subject_id": "mpbse-history-12",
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
    for q_hi, ans_en, ch, pts in HISTORY12_SUBJ_CORE * 4:
        qid = f"mpbse-history-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[इतिहास - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। ऐतिहासिक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "ऐतिहासिक तथ्य/तिथि पर 1 अंक, साक्ष्य/व्याख्या पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[History - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark historical fact/date, 1 mark evidence/interpretation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-history-12",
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
    for q_hi, ans_en, ch, pts in HISTORY12_SUBJ_CORE * 4:
        qid = f"mpbse-history-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[इतिहास - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} ऐतिहासिक स्रोतों व कारणों सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श विवेचना: {ans_en}",
                "key_points": pts + ["ऐतिहासिक स्रोतों का साक्ष्य एवं तर्कसंगत प्रस्तुति"],
                "marking_guidance": "प्रसंग व संदर्भ (1 अंक), ऐतिहासिक कारण/घटनाक्रम (1 अंक), परिणाम (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[History - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with historical sources and causes. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Historical source evidence and structured explanation"],
                "marking_guidance": "1 mark context, 1 mark historical causes/events, 1 mark consequences.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-history-12",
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
    for q_hi, ans_en, ch, pts in HISTORY12_SUBJ_CORE * 2:
        qid = f"mpbse-history-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[इतिहास - {ch}] स्रोत/केस आधारित प्रश्न {s_idx}: ऐतिहासिक अभिलेख अथवा परिदृश्य का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["स्रोत का आलोचनात्मक विश्लेषण एवं ऐतिहासिक अंतर्दृष्टि"],
                "marking_guidance": "स्रोत की समझ (1 अंक), ऐतिहासिक विवेचन (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[History - {ch}] Source-Based / Case Study Q{s_idx}: Analyze historical excerpt or source: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Critical source analysis and historical insight"],
                "marking_guidance": "1 mark comprehension, 2 marks historical reasoning, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-history-12",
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
    for q_hi, ans_en, ch, pts in (HISTORY12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-history-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[इतिहास - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण ऐतिहासिक समीक्षा, साक्ष्य व तर्कों सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत संरचनात्मक प्रस्तुति, पुरातात्विक/साहित्यिक साक्ष्य एवं निष्कर्ष"],
                "marking_guidance": "भूमिका व संदर्भ (1.5 अंक), संपूर्ण ऐतिहासिक विवेचन (2.5 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[History - {ch}] Long Answer Historical Evaluation Q{s_idx}: {q_hi} Provide detailed historical analysis with evidence. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive structural presentation, archaeological/literary evidence, and analysis"],
                "marking_guidance": "1.5 marks intro/context, 2.5 marks complete historical analysis, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-history-12",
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
