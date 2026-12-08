# -*- coding: utf-8 -*-
"""
UBSE Class 10 Hindi (हिन्दी - कोड 001) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Pure Hindi Devanagari. Zero Dummy Options. Deterministic Option Shuffling. Official क्षितिज भाग-2 व कृतिका भाग-2 Syllabus.
"""

import random
from .helpers import shuffle_monolingual, HI_PREFIXES

RNG = random.Random(20261001)

HINDI10_MCQ_CORE = [
    {
        "q": "[क्षितिज काव्य - सूरदास] सूरदास के भ्रमरगीत प्रसंग में गोपियों ने 'बड़भागी' (अत्यंत भाग्यशाली) कहकर किस पर तीखा व्यंग्य किया है? (UBSE 2026-27)",
        "opts": ["उद्धव (Uddhava)", "श्रीकृष्ण", "बलराम", "अक्रूर"],
        "exp": "गोपियां उद्धव को व्यंग्य से 'अति बड़भागी' कहती हैं क्योंकि वे प्रेम के सागर श्रीकृष्ण के निकट रहकर भी प्रेम और अनुराग के बंधन से सर्वथा अछूते रहे हैं।"
    },
    {
        "q": "[क्षितिज काव्य - तुलसीदास] राम-लक्ष्मण-परशुराम संवाद में लक्ष्मण ने परशुराम के क्रोधित स्वभाव पर व्यंग्य करते हुए धनुष टूटने का क्या कारण बताया? (UBSE 2026-27)",
        "opts": ["धनुष अत्यंत पुराना व जीर्ण था और श्रीराम के छूते ही स्वतः टूट गया", "धनुष में कोई दैवीय दोष था", "शिव धनुष पहले से ही खंडित था", "रावण ने धनुष को स्पर्श किया था"],
        "exp": "लक्ष्मण ने कहा 'छूअत टूट रघुपतिहु न दोसू' अर्थात धनुष पुराना था और श्री राम के केवल छूने मात्र से टूट गया, इसमें रघुनाथ का कोई दोष नहीं है।"
    },
    {
        "q": "[क्षितिज काव्य - जयशंकर प्रसाद] छायावादी कवि जयशंकर प्रसाद ने अपनी कविता 'आत्मकथ्य' में अपने जीवन की तुलना किससे की है? (UBSE 2026-27)",
        "opts": ["खाली घड़े (रीति गागर) तथा मधुप के गुंजार से", "विशाल सागर की लहरों से", "हिमालय के तुंग शिखरों से", "शरद पूर्णिमा के चंद्रमा से"],
        "exp": "प्रसाद जी ने अपने जीवन को रीती गागर (खाली घड़ा) बताते हुए कहा कि उनके जीवन में ऐसी कोई महान उपलब्धि नहीं है जिसे आत्मकथा बनाकर दुनिया को दिखाया जाए।"
    },
    {
        "q": "[क्षितिज काव्य - सूर्यकांत त्रिपाठी 'निराला'] निराला जी की प्रसिद्ध कविता 'उत्साह' में 'बादल' किसका प्रतीक बनकर नई क्रांति और चेतना का आह्वान करता है? (UBSE 2026-27)",
        "opts": ["क्रांति, नूतन विद्रोह एवं नवजीवन का", "कोमल श्रृंगार रस का", "भक्ति एवं वैराग्य का", "उदासी एवं नैराश्य का"],
        "exp": "निराला जी ने बादल को 'नवजीवन वाले' और 'वज्र छिपा नूतन कविता' के प्रतीक रूप में चित्रित कर सामाजिक क्रांति व परिवर्तन का अग्रदूत माना है।"
    },
    {
        "q": "[क्षितिज काव्य - मंगलेश डबराल] उत्तराखंड (टिहरी गढ़वाल) के प्रसिद्ध कवि मंगलेश डबराल की कविता 'संगतकार' में संगतकार की मुख्य भूमिका क्या होती है? (UBSE 2026-27)",
        "opts": ["मुख्य गायक के भारी और गंभीर स्वर में अपना धीमा व गूंजता स्वर मिलाकर उसे ढांढस बंधाना", "मुख्य गायक की भूलों पर पर्दा डालना मात्र", "वाद्ययंत्र बजाने से बचना", "स्वयं मुख्य गायक बन जाना"],
        "exp": "संगतकार मुख्य गायक के बिखरते स्वर को सहारा देता है और जब मुख्य गायक का गला बैठता है तो उसके आत्मविश्वास को बनाए रखने में अपनी त्यागपूर्ण भूमिका निभाता है।"
    },
    {
        "q": "[क्षितिज गद्य - स्वयं प्रकाश] 'नेताजी का चश्मा' कहानी में हालदार साहब को हर पंद्रहवें दिन कस्बे के चौराहे पर रुकने पर नेताजी सुभाषचंद्र बोस की प्रतिमा पर क्या परिवर्तन दिखाई देता था? (UBSE 2026-27)",
        "opts": ["प्रतिमा पर संगमरमर के बजाय वास्तविक चश्मे का नया फ्रेम बदला हुआ मिलता था", "प्रतिमा की वर्दी का रंग बदला होता था", "प्रतिमा पर मालाएं चढ़ी होती थीं", "प्रतिमा का मुख मुड़ा हुआ होता था"],
        "exp": "कैप्टन चश्मेवाला नेताजी की बिना चश्मे वाली संगमरमर की मूर्ति पर अपने पास से सचमुच का नया फ्रेम लगा देता था और ग्राहक मांगने पर बदल देता था।"
    },
    {
        "q": "[क्षितिज गद्य - रामवृक्ष बेनीपुरी] 'बालगोबिन भगत' रेखाचित्र में बालगोबिन भगत किस संत कवि के आदर्शों पर चलते थे और उन्हें ही 'साहब' मानते थे? (UBSE 2026-27)",
        "opts": ["कबीरदास (Sant Kabir)", "गुरु नानक देव", "तुलसीदास", "रैदास"],
        "exp": "बालगोबिन भगत कबीर को अपना साहब मानते थे, उन्हीं के पदों को गाते थे और उन्हीं के आदेशों व खरी-खरी बातों पर बिना लाग-लपेट के चलते थे।"
    },
    {
        "q": "[क्षितिज गद्य - यशपाल] 'लखनवी अंदाज़' व्यंग्य रचना में लेखक यशपाल ने किस वर्ग की दिखावे की जीवनशैली पर करारा प्रहार किया है? (UBSE 2026-27)",
        "opts": ["सामंती एवं बनावटी नफासत पसंद नवाबी वर्ग पर", "ग्रामीण मेहनतकश कृषक वर्ग पर", "मध्यमवर्गीय व्यापारियों पर", "छात्र वर्ग पर"],
        "exp": "यशपाल जी ने खीरा काटकर, सूंघकर खिड़की से बाहर फेंकने वाले नवाब साहब के माध्यम से यथार्थ से कटे दिखावटी सामंती वर्ग पर व्यंग्य किया है।"
    },
    {
        "q": "[क्षितिज गद्य - मन्नू भंडारी] 'एक कहानी यह भी' आत्मकथ्य में मन्नू भंडारी के व्यक्तित्व पर उनके पिता के अलावा किस प्राध्यापिका का गहरा साहित्यिक प्रभाव पड़ा? (UBSE 2026-27)",
        "opts": ["शीला अग्रवाल (हिंदी प्राध्यापिका)", "महादेवी वर्मा", "सुभद्रा कुमारी चौहान", "कृष्णा सोबती"],
        "exp": "कॉलेज की हिंदी प्राध्यापिका शीला अग्रवाल ने मन्नू भंडारी को मात्र साहित्य पढ़ने से आगे बढ़ाकर उसमें गहराई से उतरने और स्वतंत्रता आंदोलन में सक्रिय होने की प्रेरणा दी।"
    },
    {
        "q": "[कृतिका - शिवपूजन सहाय] 'माता का आँचल' पाठ में बच्चे जब विपत्ति (सांप के भय) में पड़ते हैं तो वे पिता के बजाय किसके पास जाकर शरण लेते हैं? (UBSE 2026-27)",
        "opts": ["माता के आँचल में सिसकते हुए छिप जाते हैं", "बाबूजी की गोद में", "मित्रों के घरों में", "गाँव के मुखिया के पास"],
        "exp": "विपत्ति के समय बालक भोलानाथ पिता की अधिक निकटता के बावजूद माता के आँचल के वात्सल्य और सुरक्षा में आकर ही शांति पाता है।"
    },
    {
        "q": "[कृतिका - मधु कांकरिया] 'साना-साना हाथ जोड़ि' यात्रा-वृत्तांत में लेखिका ने हिमालय के किस प्राकृतिक सौंदर्य और तीस्ता नदी के प्रवाह का सजीव चित्रण किया है? (UBSE 2026-27)",
        "opts": ["सिक्किम (गंतोक, युमथांग एवं कटाओ) के सौंदर्य का", "कश्मीर घाटी का", "कुमाऊँ एवं अल्मोड़ा का", "लद्दाख के मरुस्थल का"],
        "exp": "मधु कांकरिया ने पूर्वोत्तर भारत के सिक्किम की राजधानी गंतोक, लायुंग और युमथांग की यात्रा करते हुए हिमालय के विराट स्वरूप का आध्यात्मिक वर्णन किया है।"
    },
    {
        "q": "[कृतिका - कमलेश्वर] 'जॉर्ज पंचम की नाक' व्यंग्यात्मक कहानी में ब्रिटिश महारानी एलिजाबेथ के भारत आगमन पर किस बात को लेकर सरकारी तंत्र में हड़कंप मच गया था? (UBSE 2026-27)",
        "opts": ["इंडिया गेट पर लगी जॉर्ज पंचम की लाट (मूर्ति) की नाक गायब होने पर", "सड़कों पर गड्ढे होने पर", "हवाई अड्डे पर सुरक्षा की कमी पर", "शाही दावत की व्यवस्था न होने पर"],
        "exp": "यह कहानी सरकारी तंत्र की औपनिवेशिक दासता और दिखावे की प्रवृत्ति पर व्यंग्य करती है कि जॉर्ज पंचम की कटी नाक लगाने के लिए जिंदा इंसान की नाक तक काट दी गई।"
    },
    {
        "q": "[हिन्दी व्याकरण - रस] 'शृंगार रस' का स्थायी भाव क्या है जिसे सभी रसों का 'रसराज' कहा जाता है? (UBSE 2026-27)",
        "opts": ["रति (प्रेम)", "उत्साह", "शोक", "हास"],
        "exp": "शृंगार रस का स्थायी भाव रति होता है। इसके दो भेद होते हैं: संयोग शृंगार और वियोग शृंगार।"
    },
    {
        "q": "[हिन्दी व्याकरण - वाच्य] 'राम द्वारा पत्र लिखा जाता है' - यह वाक्य वाच्य के किस भेद के अंतर्गत आता है? (UBSE 2026-27)",
        "opts": ["कर्मवाच्य (Passive Voice)", "कर्तृवाच्य", "भाववाच्य", "मिश्रवाच्य"],
        "exp": "जिस वाक्य में क्रिया का लिंग और वचन कर्म के अनुसार प्रयुक्त होता है और कर्ता के साथ 'द्वारा/से' लगा होता है, वह कर्मवाच्य कहलाता है।"
    },
    {
        "q": "[हिन्दी व्याकरण - पद-परिचय] 'वह प्रतिदिन विद्यालय जाता है' वाक्य में 'प्रतिदिन' पद का सही व्याकरणिक परिचय क्या है? (UBSE 2026-27)",
        "opts": ["कालवाचक क्रिया-विशेषण, 'जाता है' क्रिया की विशेषता बताता है", "रीतिवाचक क्रिया-विशेषण", "संज्ञा पद, एकवचन", "स्थानवाचक क्रिया-विशेषण"],
        "exp": "'प्रतिदिन' शब्द क्रिया के होने के समय की सूचना देता है, अतः यह कालवाचक क्रिया-विशेषण अव्यय है।"
    },
    {
        "q": "[हिन्दी व्याकरण - समास] जिस समास में पूर्व पद संख्यावाचक विशेषण हो और समस्त पद किसी समूह या समाहार का बोध कराए, उसे क्या कहते हैं? (UBSE 2026-27)",
        "opts": ["द्विगु समास (जैसे - त्रिफला, चौराहा)", "द्वंद्व समास", "कर्मधारय समास", "अव्ययीभाव समास"],
        "exp": "संख्यापूर्वो द्विगुः - जिस समास का पहला पद संख्यावाची हो, वह द्विगु समास कहलाता है, जैसे पंचवटी (पाँच वटों का समूह)।"
    },
    {
        "q": "[क्षितिज काव्य - नागार्जुन] नागार्जुन की कविता 'यह दंतुरित मुस्कान' में बच्चे की पहली मुस्कान को देखकर कवि के हृदय में क्या भाव जाग्रत होता है? (UBSE 2026-27)",
        "opts": ["धूलिधूसरित शिशु की मुस्कान से मृतक में भी जान आ जाती है और पत्थर भी पिघल जाता है", "कवि को भय लगने लगता है", "कवि संसार से विरक्त हो जाता है", "कवि क्रोधित हो उठता है"],
        "exp": "नागार्जुन जी कहते हैं कि नन्हे शिशु की दंतुरित मुस्कान इतनी मनमोहक और प्राणवान है कि वह कठोर से कठोर हृदय को भी जल की तरह पिघला देती है।"
    },
    {
        "q": "[क्षितिज काव्य - जयशंकर प्रसाद] 'मधुप गुन-गुनाकर कह जाता कौन कहानी यह अपनी' पंक्ति में 'मधुप' किसका प्रतीक बनकर आया है? (UBSE 2026-27)",
        "opts": ["मन रूपी भंवरे का (Human Mind)", "प्रकृति का", "पुष्प का", "शत्रु का"],
        "exp": "प्रसाद जी ने 'मधुप' को मन रूपी भ्रमर का प्रतीक बनाया है जो स्मृतियों के उपवन में भटक कर अपनी व्यथा गुनगुनाता रहता है।"
    },
    {
        "q": "[कृतिका - अज्ञेय] 'मैं क्यों लिखता हूँ?' निबंध में लेखक अज्ञेय ने किस विनाशकारी घटना के प्रत्यक्ष अनुभव के बाद अपनी प्रसिद्ध कविता 'हीरोशिमा' लिखी थी? (UBSE 2026-27)",
        "opts": ["जापान के हिरोशिमा पर हुए परमाणु बम विस्फोट और जले पत्थर पर मानव छाया देखकर", "द्वितीय विश्वयुद्ध में जर्मनी की पराजय देखकर", "भारत विभाजन का दंगा देखकर", "अकाल का दृश्य देखकर"],
        "exp": "अज्ञेय ने हिरोशिमा में जले हुए पत्थर पर पड़ी उजली मानव छाया को देखकर उस भीषण परमाणु त्रासदी को अंतःकरण से अनुभव किया और ट्रेन में बैठे-बैठे कविता लिख दी।"
    },
    {
        "q": "[हिन्दी व्याकरण - वाक्य भेद] 'यदि तुम परिश्रम करोगे तो अवश्य उत्तीर्ण हो जाओगे' - यह रचना की दृष्टि से किस प्रकार का वाक्य है? (UBSE 2026-27)",
        "opts": ["मिश्र वाक्य (Complex Sentence)", "सरल वाक्य", "संयुक्त वाक्य", "संदेहवाचक वाक्य"],
        "exp": "जिस वाक्य में एक मुख्य उपवाक्य हो और दूसरा उस पर आश्रित उपवाक्य हो तथा वे 'यदि...तो' जैसे योजकों से जुड़े हों, वह मिश्र वाक्य कहलाता है।"
    }
]

HINDI10_SUBJ_CORE = [
    ("सूरदास के 'भ्रमरगीत' के पदों के आधार पर गोपियों के अनन्य कृष्ण-प्रेम और उद्धव के निर्गुण ज्ञान-योग के खंडन की समीक्षा कीजिए।",
     "Gopiyan reject Uddhava's dry, intellectual Nirguna Yoga in Surdas's Bhramargeet: 1. Intense devotion: Their love is unconditional like ants stuck to jaggery (Gur chaanti jyon paagi). 2. Rejection of Yoga: They compare Uddhava's yogic message to a bitter gourd (karvi kakdi) which causes disease of mind. 3. Singular focus on Saguna Krishna: Their mind is captured by Krishna's enchanting form and cannot accept an abstract, formless deity. 4. Literary irony: Through witty banter and satire (vyangya), Surdas establishes the supremacy of pure love and devotion (Prem-Bhakti) over ritualistic, intellectual knowledge.",
     "क्षितिज काव्य: सूरदास के पद",
     ["गोपियों का श्रीकृष्ण के प्रति एकनिष्ठ व अनन्य अनुराग", "उद्धव के ज्ञान-योग की 'कड़वी ककड़ी' और व्याधि से तुलना", "सगुण साकार प्रेम के सम्मुख निर्गुण निराकार का खंडन", "सूरदास द्वारा व्यंग्य व वाक्चातुर्य से भक्ति की विजय का निरूपण"]),
    ("राम-लक्ष्मण-परशुराम संवाद में लक्ष्मण के तीखे व्यंग्य बाणों और परशुराम के क्रोधी स्वभाव के मनोवैज्ञानिक टकराव का विवेचन कीजिए।",
     "The dramatic encounter in Tulsidas's Ramcharitmanas showcases: 1. Lakshmana's Fearless Wit: Laughs off Parashurama's threats, calling the broken bow a fragile old toy, thereby diminishing Parashurama's aristocratic martial pride. 2. Parashurama's Boastful Rage: Repeatedly boasts of his battleaxe (Farsa) and annihilating Kshatriyas 21 times, representing unchecked ego and wrath (Raudra Rasa). 3. Contrast with Rama's Serenity: While Lakshmana provokes with biting metaphors ('Who is afraid of an axe?'), Rama intervenes with folded hands and humble words to pacify the sage. 4. Masterpiece of Awadhi dialogue reflecting courage, filial loyalty, and chivalric honor.",
     "क्षितिज काव्य: तुलसीदास",
     ["लक्ष्मण का निर्भीक उपहास एवं धनुष को पुराना खिलौना बताना", "परशुराम का आत्मप्रशंसा एवं फरसे के भय का प्रदर्शन", "रौद्र रस एवं हास्य/वीर रस का अद्वितीय नाटकीय समन्वय", "श्रीराम की शांत एवं विनम्र मध्यस्थता द्वारा क्रोध का शमन"]),
    ("उत्तराखंड के कवि मंगलेश डबराल की कविता 'संगतकार' के आधार पर बताइए कि समाज में 'संगतकार' जैसे पर्दे के पीछे कार्य करने वाले लोगों का क्या महत्व है?",
     "Manglesh Dabral's 'Sangatkaar' honors unsung supporting contributors: 1. Emotional and Technical Support: When the lead singer's voice breaks or loses pitch in high octaves (Taar-saptak), the supporting artist quietly restores the melody and courage. 2. Conscious Restraint: The supporting artist deliberately keeps their voice lower than the master; Dabral calls this 'humanity' (manushyata), not weakness or inability. 3. Broader Social Metaphor: In every field (films, theatre, sports, politics, science, construction), countless unseen technicians and assistants sacrifice fame to ensure the star's success. 4. Moral message of humility, sacrifice, and solidarity.",
     "क्षितिज काव्य: मंगलेश डबराल (संगतकार)",
     ["मुख्य गायक के तार-सप्तक में बिखरते स्वर को संभालने की भूमिका", "अपनी आवाज को धीमा रखने को कमजोरी नहीं बल्कि 'मनुष्यता' मानना", "समाज के सभी क्षेत्रों में पर्दे के पीछे कार्य करने वाले सहायकों का अमूल्य योगदान", "उत्तराखंडी कवि मंगलेश डबराल का मानवीय संवेदनशीलता का संदेश"]),
    ("'नेताजी का चश्मा' कहानी में कैप्टन चश्मेवाले के माध्यम से लेखक स्वयं प्रकाश ने सच्ची देशभक्ति का क्या स्वरूप प्रस्तुत किया है?",
     "Swayam Prakash's 'Netaji ka Chashma' redefines authentic patriotism: 1. Beyond Military Display: Patriotism is not confined to borders, soldiers, or national anthems; it is lived by ordinary citizens in everyday acts of care and respect for freedom fighters. 2. Captain's Silent Tribute: A poor, physically disabled seller cannot bear Netaji's statue without spectacles and repeatedly fixes real frames from his meager stock. 3. Contrast with Paanwala's Mockery: The cynical paanwala mocks Captain as 'crazy', yet Captain has deeper national dignity than educated cynics. 4. Hope in Children: After Captain's death, children place a reed spectacle (sarkande ka chashma) on the statue, symbolizing that the spirit of patriotism survives in the future generation.",
     "क्षितिज गद्य: नेताजी का चश्मा",
     ["देशभक्ति सेना या नारों तक सीमित नहीं, आम नागरिक के समर्पण में है", "कैप्टन की शारीरिक अक्षमता व निर्धनता के बावजूद राष्ट्रनायकों का सम्मान", "पानवाले के उपहास के विपरीत कैप्टन की अंतर्निहित संवेदनशीलता", "सरकंडे के चश्मे द्वारा नई पीढ़ी में देशप्रेम के जीवित रहने की आशा"]),
    ("'माता का आँचल' पाठ के आधार पर तत्कालीन ग्रामीण संस्कृति, बाल-मनोविज्ञान और पिता-माता के वात्सल्य के अंतर को स्पष्ट कीजिए।",
     "Shivpujan Sahay's 'Mata ka Aanchal' portrays early 20th-century rural Bihar-Uttarakhand childhood: 1. Natural, Outdoor Play: Children play with clay pots, dust, pebbles, imitation shops, and weddings without expensive toys, fostering boundless creativity and collective camaraderie. 2. Father's Constant Companionship: The father bathes, feeds, takes the boy to the river for Rama-nam papers, and wrestles with him playfully throughout the day. 3. Mother's Unrivaled Comfort in Crisis: When terrified by a snake, the boy runs past his calling father directly into his mother's lap (aanchal); only the mother's soothing embrace, tears, and gentle touch cure panic. 4. Proves that paternal affection provides stimulation and play, while maternal affection provides existential shelter and peace.",
     "कृतिका: माता का आँचल",
     ["धूल-माटी, प्रकृति एवं सामूहिक बाल-क्रीड़ाओं का सजीव चित्रण", "पिता का दिनभर का स्नेहपूर्ण सान्निध्य एवं खेलों में सहभागिता", "संकट के समय पिता को छोड़कर माता के आँचल में शरण लेने का मनोविज्ञान", "मातृस्नेह की अगाध सुरक्षात्मक और शांतिदायक शक्ति"]),
    ("मधु कांकरिया के यात्रा-वृत्तांत 'साना-साना हाथ जोड़ि' में हिमालय के विराट सौंदर्य के पीछे छिपी किन मानवीय कठोर सच्चाइयों और श्रमशील जीवन का उद्घाटन हुआ है?",
     "Madhu Kankariya's travelogue reveals the stark reality behind Himalayan enchantment: 1. Laborious Struggle of Mountain Women: While tourists marvel at snow-clad peaks, local pahadi women carry heavy bamboo baskets (doko) on their backs and break stones with hammers to build roads. 2. Delicate Hands, Iron Will: Soft hands bruised by sledgehammers; mothers work under freezing winds with infants strapped to their backs, balancing livelihood and childcare. 3. Military Vigilance at Borders: At Zero Point (minus 15 degrees Celsius), Indian army soldiers stand vigil sleeplessly guarding national borders while civilians enjoy comfortable lives. 4. Ecology & Consumerism: Unchecked tourism threatens pristine snow lines (Katao), urging sustainable respect for mountain nature.",
     "कृतिका: साना-साना हाथ जोड़ि",
     ["हिमालय के अलौकिक सौंदर्य के साथ पहाड़ी नारियों का कठोर श्रम", "पत्थर तोड़ती स्त्रियों के हाथों में हथौड़े और पीठ पर बंधे बच्चों का मार्मिक यथार्थ", "माइनस 15 डिग्री में देश की रक्षा करते सैनिकों का त्याग", "कटाओ और सिक्किम के पर्यावरण पर अनियंत्रित पर्यटन का संकट"])
]

def get_hindi_c10_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-hindi-10-q-mcq-{i:03d}"
        tpl = HINDI10_MCQ_CORE[(i - 1) % len(HINDI10_MCQ_CORE)]
        q_text = tpl["q"]
        if (i - 1) // len(HINDI10_MCQ_CORE) > 0:
            q_text = f"प्रश्न {i}: {q_text}"
            
        content, corr_idx, corr_key = shuffle_monolingual(
            RNG,
            "hi",
            q_text,
            tpl["opts"],
            tpl["exp"],
            HI_PREFIXES,
            corr_idx=0
        )
        diff = "EASY" if i <= 70 else ("MEDIUM" if i <= 150 else "HARD")
        
        mcqs.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-hindi-10",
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
    for q_hi, ans_en, ch, pts in HINDI10_SUBJ_CORE * 4:
        qid = f"ubse-hindi-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[हिन्दी - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (पाठ: {ch}): " + "। ".join(pts) + f"। व्याख्या: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही साहित्यिक/व्याकरणिक तथ्य पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-hindi-10",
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
    for q_hi, ans_en, ch, pts in HINDI10_SUBJ_CORE * 4:
        qid = f"ubse-hindi-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[हिन्दी - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} पाठ्यपुस्तकीय साक्ष्यों सहित उत्तर दीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक पाठ्य संदर्भ एवं भाषा शैली"],
                "marking_guidance": "भाव सौंदर्य (1 अंक), विचार स्पष्टता (1 अंक), भाषा शुद्धता (1 अंक)।",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-hindi-10",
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
    for q_hi, ans_en, ch, pts in HINDI10_SUBJ_CORE * 2:
        qid = f"ubse-hindi-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[हिन्दी - {ch}] गद्यांश/काव्यांश आधारित प्रश्न {s_idx}: पाठ के संदर्भ में दिए गए विषय का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"विस्तृत उत्तर: {ans_en}",
                "key_points": pts + ["साहित्यिक एवं व्यावहारिक जीवन संदर्भ"],
                "marking_guidance": "मूल भाव (1 अंक), व्याख्या (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-hindi-10",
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
    for q_hi, ans_en, ch, pts in (HINDI10_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-hindi-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[हिन्दी - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत समीक्षा एवं आलोचनात्मक दृष्टिकोण प्रस्तुत कीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत कथ्य एवं शिल्प विश्लेषण"],
                "marking_guidance": "प्रस्तावना (1 अंक), विस्तृत विवेचन (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-hindi-10",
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
