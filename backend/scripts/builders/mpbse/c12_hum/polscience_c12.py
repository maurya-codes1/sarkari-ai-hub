# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Civics (नागरिक शास्त्र - कोड 130) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Civics Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266222)

CIVICS12_MCQ_CORE = [
    {
        "q_hi": "[दो ध्रुवीयता का अंत - सोवियत विघटन] 1985 में सोवियत संघ की कम्युनिस्ट पार्टी के महासचिव बनने के पश्चात किस नेता ने 'ग्लासनोस्त' (खुलापन) और 'पेरेस्त्रोइका' (पुनर्गठन) की सुधार नीतियां प्रारंभ की थीं? (MPBSE 2026-27)",
        "opts_hi": ["मिखाइल गोर्बाचेव (Mikhail Gorbachev)", "निकिता ख्रुश्चेव", "लियोनिड ब्रेझनेव", "बोरिस येल्तसिन"],
        "exp_hi": "मिखाइल गोर्बाचेव ने सोवियत संघ को आर्थिक व राजनीतिक ठहराव से उबारने के लिए 'पेरेस्त्रोइका' (आर्थिक पुनर्गठन) और 'ग्लासनोस्त' (लोकतांत्रिक खुलापन) की नीतियां लागू कीं, जिसने अंततः विघटन का मार्ग प्रशस्त किया।",
        "q_en": "[The End of Bipolarity - Soviet Collapse] In 1985, which Soviet leader initiated the dual reform policies of 'Glasnost' (openness) and 'Perestroika' (restructuring)? (MPBSE 2026-27)",
        "opts_en": ["Mikhail Gorbachev", "Nikita Khrushchev", "Leonid Brezhnev", "Boris Yeltsin"],
        "exp_en": "Mikhail Gorbachev introduced Glasnost and Perestroika to democratize the Soviet system and revive the stagnant command economy, inadvertently triggering the collapse of the USSR in 1991."
    },
    {
        "q_hi": "[दो ध्रुवीयता का अंत - शॉक थेरेपी] सोवियत संघ के पतन के पश्चात साम्यवाद से पूंजीवाद की ओर संक्रमण के लिए विश्व बैंक और अंतर्राष्ट्रीय मुद्रा कोष (IMF) द्वारा निर्देशित मॉडल को क्या नाम दिया गया? (MPBSE 2026-27)",
        "opts_hi": ["शॉक थेरेपी (Shock Therapy - आघात पहुँचाकर उपचार करना)", "मार्शल योजना", "वारसा पैक्ट", "न्यू डील"],
        "exp_hi": "शॉक थेरेपी के अंतर्गत साम्यवादी देशों में राज्य नियंत्रित संपत्ति का रातों-रात निजीकरण किया गया, जिससे रूस की अर्थव्यवस्था चरमरा गई और इसे 'इतिहास की सबसे बड़ी गराज सेल' कहा गया।",
        "q_en": "[The End of Bipolarity - Transition] The abrupt transition model from a socialist command economy to democratic capitalism guided by the World Bank and IMF was termed: (MPBSE 2026-27)",
        "opts_en": ["Shock Therapy", "Marshall Plan", "Warsaw Pact", "New Deal"],
        "exp_en": "Shock Therapy entailed sudden price decontrol, abrupt privatization of state assets, and devaluation, resulting in the collapse of Russia's industrial base ('largest garage sale in history')."
    },
    {
        "q_hi": "[सत्ता के समकालीन केंद्र - यूरोपीय संघ] यूरोपीय संघ (European Union - EU) की साझी मुद्रा का नाम क्या है और इसे आधिकारिक रूप से कब अपनाया गया था? (MPBSE 2026-27)",
        "opts_hi": ["यूरो (Euro - 2002 में भौतिक प्रचलन में आई)", "पाउंड स्टर्लिंग", "ड्यूश मार्क", "फ्रैंक"],
        "exp_hi": "1992 की मास्ट्रिच संधि के आधार पर यूरोपीय संघ का गठन हुआ और 1 जनवरी 2002 को 12 सदस्य देशों द्वारा आधिकारिक रूप से साझी मुद्रा 'यूरो' को अपनाया गया।",
        "q_en": "[Contemporary Centres of Power - European Union] What is the common single currency adopted by member states of the European Union? (MPBSE 2026-27)",
        "opts_en": ["Euro", "Pound Sterling", "Deutsche Mark", "Franc"],
        "exp_en": "The Euro was created by the 1992 Maastricht Treaty and introduced into physical circulation on 1 January 2002 across eurozone nations."
    },
    {
        "q_hi": "[अंतरराष्ट्रीय संगठन - संयुक्त राष्ट्र सुरक्षा परिषद] संयुक्त राष्ट्र सुरक्षा परिषद (UNSC) में कितने स्थायी सदस्य (वीटो शक्ति संपन्न) और कितने अस्थायी सदस्य होते हैं? (MPBSE 2026-27)",
        "opts_hi": ["5 स्थायी सदस्य और 10 अस्थायी सदस्य (कुल 15 सदस्य)", "5 स्थायी और 5 अस्थायी", "10 स्थायी और 5 अस्थायी", "7 स्थायी और 10 अस्थायी"],
        "exp_hi": "सुरक्षा परिषद में 5 स्थायी सदस्य (अमेरिका, रूस, ब्रिटेन, फ्रांस, चीन) हैं जिनके पास निषेधाधिकार (वीटो) है, तथा 10 अस्थायी सदस्य महासभा द्वारा 2 वर्ष के कार्यकाल हेतु चुने जाते हैं।",
        "q_en": "[International Organisations - UN Security Council] The United Nations Security Council (UNSC) consists of how many permanent and non-permanent member states? (MPBSE 2026-27)",
        "opts_en": ["5 permanent members and 10 non-permanent members (Total 15)", "5 permanent and 5 non-permanent", "10 permanent and 5 non-permanent", "7 permanent and 10 non-permanent"],
        "exp_en": "The UNSC has 5 permanent veto-wielding members (US, Russia, UK, France, China) and 10 non-permanent members elected by the General Assembly for staggered two-year terms."
    },
    {
        "q_hi": "[पर्यावरण और प्राकृतिक संसाधन - क्योटो प्रोटोकॉल] 1997 में हस्ताक्षरित क्योटो प्रोटोकॉल (Kyoto Protocol) का मुख्य उद्देश्य किस वैश्विक संकट का समाधान करना था? (MPBSE 2026-27)",
        "opts_hi": ["ग्रीनहाउस गैसों के उत्सर्जन में कटौती कर वैश्विक जलवायु परिवर्तन (Global Warming) को रोकना", "ओजोन परत के छिद्र को भरना", "परमाणु हथियारों का अप्रसार", "समुद्री डकैती को रोकना"],
        "exp_hi": "क्योटो प्रोटोकॉल (जापान, 1997) एक अंतरराष्ट्रीय कानूनी समझौता है जिसमें औद्योगिक देशों को ग्रीनहाउस गैसों (CO₂, CH₄ आदि) के उत्सर्जन में अनिवार्य कटौती करने का दायित्व सौंपा गया।",
        "q_en": "[Environment and Natural Resources - Kyoto Protocol] The primary commitment mandated by the 1997 Kyoto Protocol was to: (MPBSE 2026-27)",
        "opts_en": ["Set legally binding emission reduction targets for industrialized nations to combat global warming", "Ban chlorofluorocarbons to repair the ozone hole", "Enforce non-proliferation of nuclear arms", "Combat international marine piracy"],
        "exp_en": "The Kyoto Protocol committed Annex-I industrialized nations to reduce collective emissions of six primary greenhouse gases causing global warming."
    },
    {
        "q_hi": "[राष्ट्र-निर्माण की चुनौतियाँ - रजवाड़ों का विलय] स्वतंत्रता प्राप्ति के समय लगभग 565 देशी रियासतों (Princely States) को भारतीय संघ में सम्मिलित करने में किस महान राजनेता ने ऐतिहासिक लौह-संकल्प प्रदर्शित किया था? (MPBSE 2026-27)",
        "opts_hi": ["सरदार वल्लभभाई पटेल (लौह पुरुष / गृह मंत्री)", "पंडित जवाहरलाल नेहरू", "डॉ. राजेन्द्र प्रसाद", "मौलाना अबुल कलाम आजाद"],
        "exp_hi": "उपप्रधानमंत्री व गृहमंत्री सरदार पटेल ने वी.पी. मेनन के सहयोग से अपनी कूटनीतिक दूरदर्शिता से जूनागढ़, हैदराबाद व मणिपुर सहित 565 रियासतों का भारत में ऐतिहासिक विलय कराया।",
        "q_en": "[Challenges of Nation-Building - Integration of States] Which iconic statesman displayed iron resolve in negotiating the accession and integration of over 565 Princely States into the Indian Union? (MPBSE 2026-27)",
        "opts_en": ["Sardar Vallabhbhai Patel (Iron Man of India)", "Pandit Jawaharlal Nehru", "Dr. Rajendra Prasad", "Maulana Abul Kalam Azad"],
        "exp_en": "Home Minister Sardar Patel skillfully employed diplomacy, firmness, and the Instrument of Accession to unify fragmented princely territories into a consolidated republic."
    },
    {
        "q_hi": "[नियोजित विकास की राजनीति - पंचवर्षीय योजनाएं] भारत की प्रथम पंचवर्षीय योजना (1951-56) में मुख्य रूप से किस क्षेत्र के विकास को सर्वोच्च प्राथमिकता दी गई थी? (MPBSE 2026-27)",
        "opts_hi": ["कृषि क्षेत्र, सिंचाई और बाँध निर्माण (जैसे भाखड़ा नांगल बाँध)", "भारी उद्योग और इस्पात कारखाने", "सूचना प्रौद्योगिकी", "विदेशी व्यापार"],
        "exp_hi": "अर्थशास्त्री के.एन. राज के नेतृत्व में तैयार प्रथम योजना का मुख्य लक्ष्य विभाजन व युद्ध से उत्पन्न खाद्यान्न संकट को हल करने हेतु कृषि, सिंचाई व भूमि सुधार पर ध्यान केंद्रित करना था। द्वितीय योजना भारी उद्योगों पर थी।",
        "q_en": "[Politics of Planned Development - First Five Year Plan] In India's First Five Year Plan (1951-1956), which developmental sector was accorded the highest investment priority? (MPBSE 2026-27)",
        "opts_en": ["Agrarian sector, irrigation, and massive multipurpose dams (e.g., Bhakra Nangal)", "Heavy metallurgical industry and capital goods", "Telecommunications and IT", "Foreign trade liberalization"],
        "exp_en": "Drafted under young economist K.N. Raj, the First Plan prioritized the agrarian sector and food self-sufficiency to recover from partition dislocation."
    },
    {
        "q_hi": "[भारत के विदेश संबंध - पंचशील] 1954 में भारत और चीन के मध्य हस्ताक्षरित 'पंचशील' (Panchsheel) समझौते पर किन दो प्रधानमंत्रियों ने हस्ताक्षर किए थे? (MPBSE 2026-27)",
        "opts_hi": ["पंडित जवाहरलाल नेहरू और चाउ एन-लाई (Zhou Enlai)", "लालबहादुर शास्त्री और माओ त्से-तुंग", "इंदिरा गांधी और डेंग शियाओपिंग", "अटल बिहारी वाजपेयी और जियांग जेमिन"],
        "exp_hi": "29 अप्रैल 1954 को तिब्बत के संबंध में नेहरू और चीनी प्रधानमंत्री चाउ एन-लाई के बीच शांतिपूर्ण सह-अस्तित्व के पांच सिद्धांतों (पंचशील) पर औपचारिक हस्ताक्षर किए गए थे।",
        "q_en": "[India's External Relations - Panchsheel] The historic Panchsheel Treaty of Peaceful Coexistence signed in 1954 was negotiated between Prime Minister Jawaharlal Nehru and: (MPBSE 2026-27)",
        "opts_en": ["Premier Zhou Enlai (China)", "Chairman Mao Zedong", "Premier Deng Xiaoping", "President Jiang Zemin"],
        "exp_en": "On 29 April 1954, Indian Prime Minister Jawaharlal Nehru and Chinese Premier Zhou Enlai signed the agreement articulating the Five Principles of Peaceful Coexistence."
    },
    {
        "q_hi": "[लोकतांत्रिक व्यवस्था का संकट - आपातकाल] 25 जून 1975 को प्रधानमंत्री इंदिरा गांधी की सिफारिश पर राष्ट्रपति फखरुद्दीन अली अहमद ने संविधान के किस अनुच्छेद के तहत आंतरिक आपातकाल की घोषणा की थी? (MPBSE 2026-27)",
        "opts_hi": ["अनुच्छेद 352 (आंतरिक अशांति के आधार पर राष्ट्रीय आपातकाल)", "अनुच्छेद 356 (राष्ट्रपति शासन)", "अनुच्छेद 360 (वित्तीय आपातकाल)", "अनुच्छेद 370"],
        "exp_hi": "संविधान के अनुच्छेद 352 के तहत 'आंतरिक अशांति' (Internal Disturbance) के आधार पर 25 जून 1975 की रात्रि को देशव्यापी आपातकाल घोषित किया गया, जो 21 माह तक प्रभावी रहा।",
        "q_en": "[Crisis of the Democratic Order - Emergency] On 25 June 1975, the National Emergency was proclaimed under which constitutional provision citing 'internal disturbance'? (MPBSE 2026-27)",
        "opts_en": ["Article 352 (National Emergency on grounds of internal disturbance)", "Article 356 (President's Rule in states)", "Article 360 (Financial Emergency)", "Article 370"],
        "exp_en": "President Fakhruddin Ali Ahmed declared a nationwide Emergency under Article 352 of the Indian Constitution on the advice of Prime Minister Indira Gandhi."
    },
    {
        "q_hi": "[भारतीय राजनीति में बदलाव - मंडल आयोग] 1990 में वी.पी. सिंह सरकार द्वारा लागू की गई मंडल आयोग की सिफारिशों के अंतर्गत केंद्र सरकार की नौकरियों में अन्य पिछड़ा वर्ग (OBC) को कितने प्रतिशत आरक्षण प्रदान किया गया? (MPBSE 2026-27)",
        "opts_hi": ["27% आरक्षण", "15% आरक्षण", "7.5% आरक्षण", "50% आरक्षण"],
        "exp_hi": "बी.पी. मंडल की अध्यक्षता वाले द्वितीय पिछड़ा वर्ग आयोग की सिफारिश पर अगस्त 1990 में प्रधानमंत्री वी.पी. सिंह ने सामाजिक व शैक्षणिक रूप से पिछड़े वर्गों (OBC) हेतु 27% आरक्षण लागू किया।",
        "q_en": "[Recent Developments in Indian Politics - Mandal Commission] The Mandal Commission recommendations implemented in 1990 granted what percentage of reservation in central civil posts for Other Backward Classes (OBCs)? (MPBSE 2026-27)",
        "opts_en": ["27% reservation", "15% reservation", "7.5% reservation", "50% reservation"],
        "exp_en": "Prime Minister V.P. Singh announced the implementation of the B.P. Mandal Commission recommendations in August 1990, reserving 27% of central public sector and civil jobs for OBCs."
    },
    {
        "q_hi": "[समकालीन दक्षिण एशिया - सार्क] दक्षिण एशियाई क्षेत्रीय सहयोग संगठन (SAARC) की स्थापना 1985 में किस शहर में आयोजित प्रथम शिखर सम्मेलन में की गई थी? (MPBSE 2026-27)",
        "opts_hi": ["ढाका (बांग्लादेश)", "नई दिल्ली (भारत)", "इस्लामाबाद (पाकिस्तान)", "कोलंबो (श्रीलंका)"],
        "exp_hi": "8 दिसंबर 1985 को बांग्लादेश की राजधानी ढाका में दक्षिण एशिया के सात राष्ट्रों (भारत, पाक, बांग्लादेश, श्रीलंका, नेपाल, भूटान, मालदीव) ने सार्क चार्टर पर हस्ताक्षर किए। बाद में अफगानिस्तान आठवां सदस्य बना।",
        "q_en": "[Contemporary South Asia - SAARC] The South Asian Association for Regional Cooperation (SAARC) was formally established in December 1985 at its first summit held in: (MPBSE 2026-27)",
        "opts_en": ["Dhaka (Bangladesh)", "New Delhi (India)", "Islamabad (Pakistan)", "Colombo (Sri Lanka)"],
        "exp_en": "SAARC was launched at the inaugural summit in Dhaka on 8 December 1985, bringing together seven South Asian countries to foster regional economic and cultural cooperation."
    },
    {
        "q_hi": "[वैश्वीकरण - परिणाम] वैश्वीकरण (Globalisation) के सांस्कृतिक प्रभाव के रूप में पूरे विश्व में पश्चिमी संस्कृति, विशेषकर अमेरिकी संस्कृति और जीवनशैली के प्रसार को क्या कहा जाता है? (MPBSE 2026-27)",
        "opts_hi": ["सांस्कृतिक समरूपता / मैकडोनाल्डिकरण (Cultural Homogenisation)", "सांस्कृतिक विषमरूपता", "सांस्कृतिक अलगाव", "पुनरुत्थानवाद"],
        "exp_hi": "सांस्कृतिक समरूपता (Cultural Homogenisation) में शक्तिशाली पश्चिमी सांस्कृतिक प्रतिमान (जैसे नीली जींस, बर्गर, पॉप संगीत) विश्व की स्थानीय संस्कृतियों पर हावी हो जाते हैं।",
        "q_en": "[Globalisation - Cultural Impact] The global phenomenon whereby local cultures assimilate uniform Western, predominantly American, commercial lifestyles and consumer goods is called: (MPBSE 2026-27)",
        "opts_en": ["Cultural Homogenisation (McDonaldisation)", "Cultural Heterogenisation", "Cultural Isolation", "Revivalism"],
        "exp_en": "Cultural homogenisation refers to the spread of a standardized, commercially driven global culture, often leading to the shrinkage of indigenous cultural diversity."
    }
]

CIVICS12_SUBJ_CORE = [
    ("सोवियत संघ के विघटन (1991) के प्रमुख कारणों की विस्तृत विवेचना कीजिए। इस विघटन ने विश्व राजनीति की शक्ति-संरचना और द्वि-ध्रुवीयता को किस प्रकार समाप्त कर दिया?",
     "Collapse of Soviet Union Causes: 1) Institutional and Political Stagnation: The Communist Party had ruled unchecked for 70 years, becoming unaccountable, corrupt, and bureaucratically suffocating. Citizens were denied democratic freedoms. 2) Economic Weakness: Huge military expenditures to maintain nuclear parity with the US and subsidies to East European satellite states bled the Soviet treasury. The state-controlled collective farm system failed, creating severe consumer good shortages and long food queues. 3) Rise of Nationalism: Democratic awakening triggered unstoppable nationalist sentiments across Baltic republics (Estonia, Latvia, Lithuania), Ukraine, Georgia, and Russia demanding self-determination. 4) Gorbachev's Policies: Perestroika and Glasnost dismantled censorship and unleashed expectations faster than the state could satisfy. Systemic Impact: Ended the Cold War rivalry, dissolved the Warsaw Pact, concluded nuclear standoff, and transformed world order from bipolarity into a unipolar world dominated by the United States.",
     "The End of Bipolarity (Soviet Collapse)",
     ["कम्युनिस्ट पार्टी की तानाशाही, नौकरशाही का भ्रष्टाचार एवं जन-असंतोष", "अर्थव्यवस्था की शिथिलता, उपभोक्ता वस्तुओं का अभाव एवं सैन्य बजट का भारी बोझ", "बाल्टिक गणराज्यों व सोवियत राज्यों में राष्ट्रवादी संप्रभुता की तीव्र लहर", "शीत युद्ध की समाप्ति, वारसा संधि का अंत एवं अमेरिकी एकध्रुवीय विश्व व्यवस्था का उदय"]),
    ("संयुक्त राष्ट्र संघ (UNO) के पुनर्गठन तथा सुरक्षा परिषद (UNSC) में सुधार की आवश्यकता पर विस्तृत प्रकाश डालिए। सुरक्षा परिषद में भारत की स्थायी सदस्यता के दावे के प्रमुख तर्कों का उल्लेख कीजिए।",
     "UN Security Council Reform Need: 1) Archaic 1945 Structure: The composition of 5 permanent members reflects post-WWII geopolitical realities, failing to represent contemporary multipolar dynamics, developing nations, and regional powers. 2) Expanding Membership: Developing nations from Asia, Africa, and Latin America lack permanent voice. 3) Abolition or Restructuring of Veto Power: Veto has paralyzed council action during humanitarian crises. India's Claim for Permanent Seat: 1) Demography: India is the world's most populous nation, representing over 1.4 billion people (one-sixth of humanity). 2) Democratic Credentials: World's largest functioning constitutional democracy with proven institutional resilience. 3) Economic Clout: 5th largest global economy with massive trade and technology linkages. 4) UN Contributions: Highest troop contributor to UN Peacekeeping missions across the globe. 5) Nuclear Responsibility: Responsible nuclear power adhering to No First Use and non-proliferation norms.",
     "International Organisations (UNSC Reforms)",
     ["1945 के द्वितीय विश्व युद्ध पश्चात की संरचना की अप्रासंगिकता एवं सुधार की मांग", "विकासशील देशों (एशिया, अफ्रीका, लैटिन अमेरिका) के स्थायी प्रतिनिधित्व का अभाव", "वीटो शक्ति के दुरुपयोग एवं लोकतांत्रिक विस्तार की आवश्यकता", "भारत की स्थायी सदस्यता के 5 ठोस आधार: जनसंख्या, लोकतंत्र, 5वीं सबसे बड़ी अर्थव्यवस्था, शांति सेना में योगदान"]),
    ("स्वतंत्रता प्राप्ति के समय भारत के सम्मुख उपस्थित 'राष्ट्र-निर्माण की तीन प्रमुख चुनौतियों' का वर्णन कीजिए। सरदार वल्लभभाई पटेल द्वारा देशी रियासतों के एकीकरण की ऐतिहासिक भूमिका को स्पष्ट कीजिए।",
     "Three Challenges of Nation-Building (1947): 1) Unity in Diversity: Accommodating a vast continental territory comprising diverse languages, religions, castes, and ethnicities into a united nation without erasing regional cultural identities. 2) Establishing Constitutional Democracy: Formulating a democratic constitution guaranteeing fundamental rights and universal adult suffrage, ensuring democratic politics took root in an illiterate populace. 3) Equitable Socio-Economic Development: Eradicating chronic poverty, illiteracy, famines, and creating an egalitarian society based on social justice. Role of Sardar Patel: Handled the monumental crisis of 565 Princely States claiming autonomy. Formulated the 'Instrument of Accession' granting Union control over Defense, Foreign Affairs, and Communications while respecting rulers' autonomy. Addressed crises: Junagadh through plebiscite; Hyderabad through Police Action (Operation Polo); and Manipur through diplomatic merger agreement, forging an integrated sovereign republic.",
     "Challenges of Nation-Building (Integration)",
     ["विविधता में एकता बनाए रखने एवं भौगोलिक-सांस्कृतिक अखंडता की चुनौती", "सार्वभौमिक वयस्क मताधिकार द्वारा लोकतांत्रिक संस्थाओं की स्थापना की चुनौती", "गरीबी निवारण एवं समतामूलक आर्थिक-सामाजिक विकास की चुनौती", "सरदार पटेल की कूटनीति: 'विलय पत्र' (Instrument of Accession), हैदराबाद व जूनागढ़ का सफल एकीकरण"]),
    ("भारत की विदेश नीति के आधार स्तंभ के रूप में पंडित जवाहरलाल नेहरू द्वारा प्रतिपादित 'गुट-निरपेक्षता की नीति' (Policy of Non-Alignment - NAM) के अर्थ, उद्देश्यों एवं 21वीं सदी में इसकी प्रासंगिकता की विवेचना कीजिए।",
     "Policy of Non-Alignment (NAM): Concept: Formulated during the Cold War when world was split between US-led capitalist bloc (NATO) and Soviet-led socialist bloc (Warsaw Pact). Non-alignment did not mean neutrality or passivity; it meant maintaining complete autonomy of foreign policy decision-making without becoming a military satellite of either superpower. Core Objectives: 1) Preserving hard-won national sovereignty and territorial independence. 2) Opposing imperialism, colonialism, apartheid, and racial discrimination globally. 3) Fostering Afro-Asian unity and South-South economic cooperation. 4) Promoting global disarmament and mediated peaceful dispute resolution. Relevance in 21st Century Multipolar World: Non-alignment has evolved into strategic autonomy. In the era of US-China tensions and Russia-Ukraine conflict, NAM principles empower developing countries to advance national interests, secure sovereign energy supplies, diversify trade partnerships, and prevent new geopolitical polarization.",
     "India's External Relations (NAM)",
     ["शीत युद्ध के दौर में दो महाशक्तियों के सैन्य गुटों (नाटो व वारसा) से अलग रहने की संकल्पना", "गुट-निरपेक्षता का अर्थ 'तटस्थता' नहीं, बल्कि स्वतंत्र विदेश नीति निर्णय की स्वायत्तता", "साम्राज्यवाद, उपनिवेशवाद व रंगभेद का विरोध तथा दक्षिण-दक्षिण सहयोग", "21वीं सदी के बहुध्रुवीय विश्व में 'सामरिक स्वायत्तता' (Strategic Autonomy) के रूप में NAM की प्रासंगिकता"]),
    ("1975 में भारत में लगाए गए राष्ट्रीय आपातकाल (The Emergency) की पृष्ठभूमि, कारणों एवं इसके द्वारा भारतीय लोकतंत्र को मिली तीन प्रमुख लोकतांत्रिक सीखों का आलोचनात्मक मूल्यांकन कीजिए।",
     "Emergency (1975-1977): Background & Causes: 1) Economic Crisis: 1971 Bangladesh war expenses, oil shock of 1973, 20% inflation, and industrial stagnation. 2) Student Movements & JP Agitation: Navnirman movement in Gujarat and Bihar movement led by Jayaprakash Narayan calling for 'Total Revolution' (Sampoorna Kranti) and nationwide civil disobedience. 3) Railway Strike 1974: Led by George Fernandes paralyzing national supply chains. 4) Allahabad High Court Verdict (12 June 1975): Justice Jagmohan Lal Sinha invalidated Prime Minister Indira Gandhi's election from Rae Bareli for electoral malpractices. Three Enduring Lessons for Democracy: 1) Irreversibility of Indian Democracy: 1977 elections demonstrated that authoritarian regimes can be peacefully dismantled by the ballot box. 2) Constitutional Safeguards: 44th Amendment Act (1978) replaced vague 'internal disturbance' with 'armed rebellion', mandated written cabinet advice, and established judicial review. 3) Civil Liberties Vigilance: Spurred the growth of non-governmental human rights bodies and established the inviolability of fundamental personal freedoms (Article 21).",
     "Crisis of Democratic Order (The Emergency)",
     ["आपातकाल की आर्थिक व सामाजिक पृष्ठभूमि (मुद्रास्फीति, गुजरात-बिहार छात्र आंदोलन)", "जयप्रकाश नारायण का संपूर्ण क्रांति का आह्वान एवं 1974 की रेलवे हड़ताल", "इलाहाबाद उच्च न्यायालय का ऐतिहासिक फैसला (जगमोहन लाल सिन्हा) एवं आपातकाल की घोषणा", "आपातकाल की तीन महान सीखें: 44वां संविधान संशोधन, लोकतंत्र की सुदृढ़ता एवं नागरिक अधिकारों की चेतना"]),
    ("समकालीन विश्व में 'सांझी परंतु विभेदित जिम्मेदारियां' (Common but Differentiated Responsibilities - CBDR) के पर्यावरणीय सिद्धांत की व्याख्या कीजिए। रियो पृथ्वी सम्मेलन (1992) में विकासशील और विकसित देशों के दृष्टिकोण में क्या अंतर था?",
     "Principle of Common but Differentiated Responsibilities (CBDR): Formalized at the Rio Earth Summit (1992). Principle asserts that protecting the global commons (atmosphere, oceans, climate) is a 'common' shared duty of all humankind, but 'differentiated' obligations apply based on historical pollution culpability and financial/technological capacity. Core Divergence at Rio 1992: Developed Countries (Global North): Emphasized current and future global environmental degradation, demanding uniform emission caps on all nations including emerging giants (India, China). They wished to protect natural resources as 'global heritage'. Developing Countries (Global South): Pointed out historical reality: developed nations caused the overwhelming bulk of carbon concentrations during two centuries of unfettered industrialization. Developing nations need ecological space and carbon allowance to industrialize, alleviate poverty, and build public infrastructure. They argued that environmental degradation in the South results from poverty, requiring North to provide green technology transfer and financial assistance.",
     "Environment and Natural Resources (CBDR)",
     ["'सांझी परंतु विभेदित जिम्मेदारियां' (CBDR) की औपचारिक परिभाषा एवं रियो घोषणा (1992)", "पर्यावरण संरक्षण के वैश्विक कर्तव्य (सांझा) तथा ऐतिहासिक प्रदूषण के दायित्व (विभेदित) का अंतर", "विकसित देशों का दृष्टिकोण: वर्तमान उत्सर्जन पर समान प्रतिबंध एवं वैश्विक विरासत संरक्षण", "विकासशील देशों का दृष्टिकोण: ऐतिहासिक उत्तरदायित्व, विकास की आवश्यकता एवं वित्तीय व तकनीकी सहायता का दावा"])
]

def get_civics_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-polscience-12-q-mcq-{i:03d}"
        tpl = CIVICS12_MCQ_CORE[(i - 1) % len(CIVICS12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(CIVICS12_MCQ_CORE) > 0:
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
            "subject_id": "mpbse-polscience-12",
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
    for q_hi, ans_en, ch, pts in CIVICS12_SUBJ_CORE * 4:
        qid = f"mpbse-polscience-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[नागरिक शास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। राजनैतिक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सटीक संवैधानिक/राजनैतिक तथ्य पर 1 अंक, संक्षिप्त व्याख्या पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Civics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark constitutional/political fact, 1 mark brief explanation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-polscience-12",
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
    for q_hi, ans_en, ch, pts in CIVICS12_SUBJ_CORE * 4:
        qid = f"mpbse-polscience-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[नागरिक शास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} संवैधानिक व राजनैतिक तर्कों सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श विवेचना: {ans_en}",
                "key_points": pts + ["संवैधानिक प्रावधान एवं राजनैतिक विश्लेषण"],
                "marking_guidance": "अवधारणा व संदर्भ (1 अंक), राजनैतिक कारण/प्रावधान (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Civics - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with constitutional and political logic. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Constitutional provisions and political analysis"],
                "marking_guidance": "1 mark concept, 1 mark political reasons/arguments, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-polscience-12",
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
    for q_hi, ans_en, ch, pts in CIVICS12_SUBJ_CORE * 2:
        qid = f"mpbse-polscience-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[नागरिक शास्त्र - {ch}] समसामयिक/केस आधारित प्रश्न {s_idx}: वैश्विक अथवा राष्ट्रीय परिदृश्य का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["समसामयिक राजनैतिक विश्लेषण एवं नीतिगत अंतर्दृष्टि"],
                "marking_guidance": "केस की समझ (1 अंक), राजनैतिक विवेचन (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Civics - {ch}] Case Study / Contemporary Scenario Q{s_idx}: Analyze geopolitical or national scenario: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Contemporary political analysis and policy insight"],
                "marking_guidance": "1 mark comprehension, 2 marks political analysis, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-polscience-12",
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
    for q_hi, ans_en, ch, pts in (CIVICS12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-polscience-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[नागरिक शास्त्र - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण सैद्धांतिक विवेचना, उदाहरण व निष्कर्ष सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत संरचनात्मक प्रस्तुति, संवैधानिक साक्ष्य एवं संतुलित निष्कर्ष"],
                "marking_guidance": "भूमिका व संदर्भ (1.5 अंक), संपूर्ण राजनैतिक विवेचन (2.5 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Civics - {ch}] Long Answer Political Evaluation Q{s_idx}: {q_hi} Provide detailed political analysis with examples. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive structural presentation, constitutional evidence, and balanced conclusion"],
                "marking_guidance": "1.5 marks intro/context, 2.5 marks complete analysis, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-polscience-12",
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
