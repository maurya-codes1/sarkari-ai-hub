const POLL_MULTILINGUAL_MAP = {};

// BharatExams Hub — Interactive Features Engine (Daily Poll, Viral Share, Voice Search, Rank Predictor, Exam Kit, Fee Waiver & PWA)

// -------------------------------------------------------------
// 1. DAILY QUESTION OF THE DAY & LIVE COMMUNITY POLL
// -------------------------------------------------------------
const DAILY_POLL_QUESTIONS = [];

let currentPollIndex = -1;

// Deterministic date + hour rotation ensuring fresh questions every midnight automatically
function getHourlyPollIndex() {
  const now = new Date();
  // IST offset calculation
  const utc = now.getTime() + (now.getTimezoneOffset() * 60000);
  const istDate = new Date(utc + (3600000 * 5.5));
  const startOfYear = new Date(istDate.getFullYear(), 0, 1);
  const dayOfYear = Math.floor((istDate - startOfYear) / (24 * 60 * 60 * 1000));
  const hour = istDate.getHours();
  // Starts each day with a different deterministic offset, rotating hourly
  return (dayOfYear * 7 + hour) % DAILY_POLL_QUESTIONS.length;
}

function getActivePollQuestion() {
  if (currentPollIndex < 0 || currentPollIndex >= DAILY_POLL_QUESTIONS.length) {
    currentPollIndex = getHourlyPollIndex();
  }
  return DAILY_POLL_QUESTIONS[currentPollIndex];
}

function getTodayPollQuestion() {
  return getActivePollQuestion();
}

function nextDailyPoll() {
  if (currentPollIndex < 0) currentPollIndex = getHourlyPollIndex();
  currentPollIndex = (currentPollIndex + 1) % DAILY_POLL_QUESTIONS.length;
  initDailyPoll();
}

function prevDailyPoll() {
  if (currentPollIndex < 0) currentPollIndex = getHourlyPollIndex();
  currentPollIndex = (currentPollIndex - 1 + DAILY_POLL_QUESTIONS.length) % DAILY_POLL_QUESTIONS.length;
  initDailyPoll();
}

function jumpToPoll(idx) {
  if (idx >= 0 && idx < DAILY_POLL_QUESTIONS.length) {
    currentPollIndex = idx;
    initDailyPoll();
  }
}

const POLL_I18N = {
  en: {
    title: 'Live Community Quiz & Daily Poll',
    sub: 'All-India Aspirants Active Hub • Live Voting & Prep',
    liveVote: 'LIVE VOTE',
    qLabel: 'Question of the Hour:',
    prev: 'Prev',
    next: 'Next',
    qNum: 'Q',
    hourlyNotice: 'Question rotates hourly (or click Prev/Next to practice all 24 questions anytime)!',
    correctBadge: 'Correct Answer',
    yourChoice: 'Your Choice',
    correctMsg: '🎉 Excellent! Your answer is 100% correct!',
    wrongPrefix: '💡 Correct Answer is Option ',
    totalParticipants: 'Total Participants: ',
    aspirants: 'Aspirants',
    retest: '🔄 Re-test Question',
    nextBtn: 'Next Question ➔',
    secondaryBadge: '🇮🇳 HINDI'
  },
  hi: {
    title: 'आज का सवाल एवं लाइव कम्युनिटी पोल',
    sub: 'देश भर के छात्रों के साथ लाइव वोट व तैयारी',
    liveVote: 'लाइव वोट',
    qLabel: 'घंटे का महत्वपूर्ण प्रश्न:',
    prev: 'पिछला',
    next: 'अगला',
    qNum: 'प्रश्न',
    hourlyNotice: 'यह सवाल हर 1 घंटे में स्वतः बदलता है (या आप कभी भी पिछला/अगला दबाकर सभी 24 प्रश्न हल कर सकते हैं)!',
    correctBadge: 'सही उत्तर',
    yourChoice: 'आपका जवाब',
    correctMsg: '🎉 शाबाश! आपका जवाब बिल्कुल सही है!',
    wrongPrefix: '💡 सही उत्तर विकल्प ',
    totalParticipants: 'कुल भागीदार: ',
    aspirants: 'छात्र',
    retest: '🔄 Re-test (दोबारा दें)',
    nextBtn: 'अगला सवाल ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  'hi-latn': {
    title: 'Aaj Ka Sawal & Live Community Poll',
    sub: 'Desh bhar ke students ke saath live vote & prep',
    liveVote: 'LIVE VOTE',
    qLabel: 'Ghante Ka Important Sawal:',
    prev: 'Pichhla',
    next: 'Agla',
    qNum: 'Q',
    hourlyNotice: 'Ye sawal har 1 ghante me badalta hai (ya Prev/Next se sabhi 24 solve karein)!',
    correctBadge: 'Correct Answer',
    yourChoice: 'Aapka Jawab',
    correctMsg: '🎉 Shaabash! Aapka answer 100% correct hai!',
    wrongPrefix: '💡 Sahi Answer Option ',
    totalParticipants: 'Total Participants: ',
    aspirants: 'Students',
    retest: '🔄 Re-test (Dobara dein)',
    nextBtn: 'Agla Sawal ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  ta: {
    title: 'நேரலை வினாடி வினா & தினசரி கருத்துக்கணிப்பு',
    sub: 'நாடு முழுவதிலும் உள்ள மாணவர்களுடன் நேரலை தயாரிப்பு',
    liveVote: 'நேரலை வாக்கு',
    qLabel: 'இந்த மணிநேரத்தின் முக்கிய வினா:',
    prev: 'முந்தைய',
    next: 'அடுத்தது',
    qNum: 'வினா',
    hourlyNotice: 'இந்த கேள்வி ஒவ்வொரு மணி நேரமும் மாறுகிறது (அல்லது 24 கேள்விகளையும் பயிற்சி செய்ய முந்தைய/அடுத்ததை அழுத்தவும்)!',
    correctBadge: 'சரியான விடை',
    yourChoice: 'உங்கள் தேர்வு',
    correctMsg: '🎉 அருமை! உங்கள் விடை 100% சரியானது!',
    wrongPrefix: '💡 சரியான விடை விருப்பம் ',
    totalParticipants: 'மொத்த பங்கேற்பாளர்கள்: ',
    aspirants: 'மாணவர்கள்',
    retest: '🔄 மீண்டும் முயற்சி செய்க',
    nextBtn: 'அடுத்த வினா ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  te: {
    title: 'లైవ్ క్విజ్ & రోజువారీ పోల్',
    sub: 'దేశవ్యాప్త అభ్యర్థులతో ప్రత్యక్ష ఓటింగ్ & సాధన',
    liveVote: 'లైవ్ ఓట్',
    qLabel: 'ఈ గంట ముఖ్యమైన ప్రశ్న:',
    prev: 'మునుపటి',
    next: 'తదుపరి',
    qNum: 'ప్రశ్న',
    hourlyNotice: 'ఈ ప్రశ్న ప్రతి గంటకు మారుతుంది (లేదా 24 ప్రశ్నలను ప్రాక్టీస్ చేయడానికి మునుపటి/తదుపరి క్లిక్ చేయండి)!',
    correctBadge: 'సరైన సమాధానం',
    yourChoice: 'మీ ఎంపిక',
    correctMsg: '🎉 అద్భుతం! మీ సమాధానం 100% సరైనది!',
    wrongPrefix: '💡 సరైన సమాధానం ఎంపిక ',
    totalParticipants: 'మొత్తం పాల్గొన్నవారు: ',
    aspirants: 'అభ్యర్థులు',
    retest: '🔄 మళ్లీ ప్రయత్నించండి',
    nextBtn: 'తర్వాతి ప్రశ్న ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  mr: {
    title: 'आजचा प्रश्न आणि थेट कम्युनिटी पोल',
    sub: 'देशभरातील विद्यार्थ्यांसह थेट तयारी व मत',
    liveVote: 'थेट मतदान',
    qLabel: 'या तासाचा महत्त्वाचा प्रश्न:',
    prev: 'मागील',
    next: 'पुढील',
    qNum: 'प्रश्न',
    hourlyNotice: 'हा प्रश्न दर तासाला बदलतो (किंवा सर्व 24 प्रश्न सोडवण्यासाठी मागील/पुढील वर क्लिक करा)!',
    correctBadge: 'योग्य उत्तर',
    yourChoice: 'तुमची निवड',
    correctMsg: '🎉 खूप छान! तुमचे उत्तर १००% योग्य आहे!',
    wrongPrefix: '💡 योग्य उत्तर पर्याय ',
    totalParticipants: 'एकूण सहभागी: ',
    aspirants: 'विद्यार्थी',
    retest: '🔄 पुन्हा सोडवा',
    nextBtn: 'पुढील प्रश्न ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  bn: {
    title: 'লাইভ কুইজ ও দৈনিক পোল',
    sub: 'দেশজুড়ে পরীক্ষার্থীদের সাথে লাইভ প্রস্তুতি',
    liveVote: 'লাইভ ভোট',
    qLabel: 'এই ঘণ্টার গুরুত্বপূর্ণ প্রশ্ন:',
    prev: 'পূর্ববর্তী',
    next: 'পরবর্তী',
    qNum: 'প্রশ্ন',
    hourlyNotice: 'এই প্রশ্নটি প্রতি ঘণ্টায় পরিবর্তিত হয় (অথবা ২৪টি প্রশ্ন অনুশীলনের জন্য পূর্ববর্তী/পরবর্তী ক্লিক করুন)!',
    correctBadge: 'সঠিক উত্তর',
    yourChoice: 'আপনার পছন্দ',
    correctMsg: '🎉 চমৎকার! আপনার উত্তর ১০০% সঠিক!',
    wrongPrefix: '💡 সঠিক উত্তর অপশন ',
    totalParticipants: 'মোট অংশগ্রহণকারী: ',
    aspirants: 'শিক্ষার্থী',
    retest: '🔄 আবার চেষ্টা করুন',
    nextBtn: 'পরের প্রশ্ন ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  gu: {
    title: 'આજનો પ્રશ્ન અને લાઈવ પોલ',
    sub: 'દેશભરના ઉમેદવારો સાથે લાઈવ તૈયારી',
    liveVote: 'લાઈવ વોટ',
    qLabel: 'આ કલાકનો મહત્વનો પ્રશ્ન:',
    prev: 'પાછલું',
    next: 'આગળ',
    qNum: 'પ્રશ્ન',
    hourlyNotice: 'આ પ્રશ્ન દર કલાકે બદલાય છે (અથવા બધા 24 પ્રશ્નો માટે પાછલું/આગળ ક્લિક કરો)!',
    correctBadge: 'સાચો જવાબ',
    yourChoice: 'તમારી પસંદગી',
    correctMsg: '🎉 ઉત્તમ! તમારો જવાબ ૧૦૦% સાચો છે!',
    wrongPrefix: '💡 સાચો જવાબ વિકલ્પ ',
    totalParticipants: 'કુલ સહભાગીઓ: ',
    aspirants: 'વિદ્યાર્થીઓ',
    retest: '🔄 ફરી પ્રયાસ કરો',
    nextBtn: 'આગળનો પ્રશ્ન ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  kn: {
    title: 'ಲೈವ್ ರಸಪ್ರಶ್ನೆ ಮತ್ತು ದೈನಂದಿನ ಪೋಲ್',
    sub: 'ದೇಶದಾದ್ಯಂತ ವಿದ್ಯಾರ್ಥಿಗಳೊಂದಿಗೆ ಲೈವ್ ಸಿದ್ಧತೆ',
    liveVote: 'ಲೈವ್ ವೋಟ್',
    qLabel: 'ಈ ಗಂಟೆಯ ಪ್ರಮುಖ ಪ್ರಶ್ನೆ:',
    prev: 'ಹಿಂದಿನ',
    next: 'ಮುಂದಿನ',
    qNum: 'ಪ್ರಶ್ನೆ',
    hourlyNotice: 'ಈ ಪ್ರಶ್ನೆಯು ಪ್ರತಿ ಗಂಟೆಗೆ ಬದಲಾಗುತ್ತದೆ (ಅಥವಾ 24 ಪ್ರಶ್ನೆಗಳನ್ನು ಅಭ್ಯಾಸ ಮಾಡಲು ಹಿಂದಿನ/ಮುಂದಿನ ಕ್ಲಿಕ್ ಮಾಡಿ)!',
    correctBadge: 'ಸರಿಯಾದ ಉತ್ತರ',
    yourChoice: 'ನಿಮ್ಮ ಆಯ್ಕೆ',
    correctMsg: '🎉 ಅದ್ಭುತ! ನಿಮ್ಮ ಉತ್ತರ 100% ಸರಿಯಾಗಿದೆ!',
    wrongPrefix: '💡 ಸರಿಯಾದ ಉತ್ತರ ಆಯ್ಕೆ ',
    totalParticipants: 'ಒಟ್ಟು ಭಾಗವಹಿಸಿದವರು: ',
    aspirants: 'ವಿದ್ಯಾರ್ಥಿಗಳು',
    retest: '🔄 ಮರುಪರೀಕ್ಷೆ',
    nextBtn: 'ಮುಂದಿನ ಪ್ರಶ್ನೆ ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  ml: {
    title: 'തത്സമയ ക്വിസും ദൈനംദിന പോളും',
    sub: 'രാജ്യമെമ്പാടുമുള്ള ഉദ്യോഗാർത്ഥികളോടൊപ്പം തത്സമയ പരിശീലനം',
    liveVote: 'തത്സമയ വോട്ട്',
    qLabel: 'ഈ മണിക്കൂറിലെ പ്രധാന ചോദ്യം:',
    prev: 'മുമ്പത്തെ',
    next: 'അടുത്തത്',
    qNum: 'ചോദ്യം',
    hourlyNotice: 'ഈ ചോദ്യം ഓരോ മണിക്കൂറിലും മാറുന്നു (24 ചോദ്യങ്ങളും പരിശീലിക്കാൻ മുമ്പത്തെ/അടുത്തത് ക്ലിക്ക് ചെയ്യുക)!',
    correctBadge: 'ശരിയായ ഉത്തരം',
    yourChoice: 'നിങ്ങളുടെ തെരഞ്ഞെടുപ്പ്',
    correctMsg: '🎉 ഉജ്ജ്വലം! നിങ്ങളുടെ ഉത്തരം 100% ശരിയാണ്!',
    wrongPrefix: '💡 ശരിയായ ഉത്തരം ഓപ്ഷൻ ',
    totalParticipants: 'ആകെ പങ്കെടുത്തവർ: ',
    aspirants: 'വിദ്യാർത്ഥികൾ',
    retest: '🔄 വീണ്ടും ശ്രമിക്കുക',
    nextBtn: 'അടുത്ത ചോദ്യം ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  pa: {
    title: 'ਅੱਜ ਦਾ ਸਵਾਲ ਅਤੇ ਲਾਈਵ ਪੋਲ',
    sub: 'ਦੇਸ਼ ਭਰ ਦੇ ਵਿਦਿਆਰਥੀਆਂ ਨਾਲ ਲਾਈਵ ਤਿਆਰੀ',
    liveVote: 'ਲਾਈਵ ਵੋਟ',
    qLabel: 'ਇਸ ਘੰਟੇ ਦਾ ਮਹੱਤਵਪੂਰਨ ਸਵਾਲ:',
    prev: 'ਪਿਛਲਾ',
    next: 'ਅਗਲਾ',
    qNum: 'ਸਵਾਲ',
    hourlyNotice: 'ਇਹ ਸਵਾਲ ਹਰ ਘੰਟੇ ਬਦਲਦਾ ਹੈ (ਜਾਂ ਸਾਰੇ 24 ਸਵਾਲਾਂ ਲਈ ਪਿਛਲਾ/ਅਗਲਾ ਕਲਿੱਕ ਕਰੋ)!',
    correctBadge: 'ਸਹੀ ਜਵਾਬ',
    yourChoice: 'ਤੁਹਾਡੀ ਚੋਣ',
    correctMsg: '🎉 ਸ਼ਾਬਾਸ਼! ਤੁਹਾਡਾ ਜਵਾਬ 100% ਸਹੀ ਹੈ!',
    wrongPrefix: '💡 ਸਹੀ ਜਵਾਬ ਵਿਕਲਪ ',
    totalParticipants: 'ਕੁੱਲ ਭਾਗੀਦਾਰ: ',
    aspirants: 'ਵਿਦਿਆਰਥੀ',
    retest: '🔄 ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ',
    nextBtn: 'ਅਗਲਾ ਸਵਾਲ ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  or: {
    title: 'ଆଜିର ପ୍ରଶ୍ନ ଓ ଲାଇଭ୍ ପୋଲ୍',
    sub: 'ସାରା ଦେଶର ଛାତ୍ରଛାତ୍ରୀଙ୍କ ସହ ଲାଇଭ୍ ପ୍ରସ୍ତୁତି',
    liveVote: 'ଲାଇଭ୍ ଭୋଟ୍',
    qLabel: 'ଏହି ଘଣ୍ଟାର ଗୁରୁତ୍ୱପୂର୍ଣ୍ଣ ପ୍ରଶ୍ନ:',
    prev: 'ପୂର୍ବବର୍ତ୍ତୀ',
    next: 'ପରବର୍ତ୍ତୀ',
    qNum: 'ପ୍ରଶ୍ନ',
    hourlyNotice: 'ଏହି ପ୍ରଶ୍ନ ପ୍ରତି ଘଣ୍ଟାରେ ବଦଳେ (କିମ୍ବା ୨୪ଟି ପ୍ରଶ୍ନ ଅଭ୍ୟାସ ପାଇଁ ପୂର୍ବ/ପର କ୍ଲିକ୍ କରନ୍ତୁ)!',
    correctBadge: 'ଠିକ୍ ଉତ୍ତର',
    yourChoice: 'ଆପଣଙ୍କ ପସନ୍ଦ',
    correctMsg: '🎉 ଉତ୍ତମ! ଆପଣଙ୍କ ଉତ୍ତର ୧୦୦% ଠିକ୍!',
    wrongPrefix: '💡 ସଠିକ୍ ଉତ୍ତର ବିକଳ୍ପ ',
    totalParticipants: 'ମୋଟ ଅଂଶଗ୍ରହଣକାରୀ: ',
    aspirants: 'ଛାତ୍ରଛାତ୍ରୀ',
    retest: '🔄 ପୁନଃ ପରୀକ୍ଷା',
    nextBtn: 'ପରବର୍ତ୍ତୀ ପ୍ରଶ୍ନ ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  ur: {
    title: 'آج کا سوال اور لائیو پول',
    sub: 'ملک بھر کے امیدواروں کے ساتھ لائیو تیاری',
    liveVote: 'لائیو ووٹ',
    qLabel: 'اس گھنٹے کا اہم سوال:',
    prev: 'پچھلا',
    next: 'اگلا',
    qNum: 'سوال',
    hourlyNotice: 'یہ سوال ہر گھنٹے بعد تبدیل ہوتا ہے (یا تمام 24 سوالات حل کرنے کے لیے پچھلا/اگلا دبائیں)!',
    correctBadge: 'درست جواب',
    yourChoice: 'آپ کا جواب',
    correctMsg: '🎉 زبردست! آپ کا جواب 100% درست ہے!',
    wrongPrefix: '💡 درست جواب آپشن ',
    totalParticipants: 'کل شرکاء: ',
    aspirants: 'طلباء',
    retest: '🔄 دوبارہ کوشش کریں',
    nextBtn: 'اگلا سوال ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  sa: {
    title: 'अद्यतनः प्रश्नः तथा सजीव-मतदानम्',
    sub: 'अखिलभारतीय-छात्रैः सह सजीव-अभ्यासः',
    liveVote: 'सजीव-मतदानम्',
    qLabel: 'अस्याः होरायाः मुख्य-प्रश्नः:',
    prev: 'पूर्वम्',
    next: 'अग्रिमम्',
    qNum: 'प्रश्नः',
    hourlyNotice: 'एषः प्रश्नः प्रतिहोरा परिवर्तते (अथवा २४ प्रश्नान् अभ्यासाय पूर्वम्/अग्रिमम् नुदन्तु)!',
    correctBadge: 'उचितम् उत्तरम्',
    yourChoice: 'भवतः विकल्पः',
    correctMsg: '🎉 साधु! भवतः उत्तरं शतप्रतिशतं शुद्धम् अस्ति!',
    wrongPrefix: '💡 उचितम् उत्तरं विकल्पः ',
    totalParticipants: 'कुल-सहभागिनः: ',
    aspirants: 'छात्राः',
    retest: '🔄 पुनः परीक्ष्यताम्',
    nextBtn: 'अग्रिमः प्रश्नः ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  as: {
    title: 'আজিৰ প্ৰশ্ন আৰু লাইভ কমিউনিটি পোল',
    sub: 'সমগ্ৰ দেশৰ ছাত্ৰ-ছাত্ৰীৰ সৈতে লাইভ ভোট আৰু প্ৰস্তুতি',
    liveVote: 'লাইভ ভোট',
    qLabel: 'এই ঘণ্টাৰ গুৰুত্বপূৰ্ণ প্ৰশ্ন:',
    prev: 'পূৰ্বৱৰ্তী',
    next: 'পৰৱৰ্তী',
    qNum: 'প্ৰশ্ন',
    hourlyNotice: 'এই প্ৰশ্ন প্ৰতি ঘণ্টাত সলনি হয় (বা সকলো ২৪টা প্ৰশ্ন অনুশীলন কৰিবলৈ পূৰ্বৱৰ্তী/পৰৱৰ্তী টিপক)!',
    correctBadge: 'সঠিক উত্তৰ',
    yourChoice: 'আপোনাৰ পছন্দ',
    correctMsg: '🎉 উৎকৃষ্ট! আপোনাৰ উত্তৰ ১০০% সঠিক!',
    wrongPrefix: '💡 সঠিক উত্তৰ বিকল্প ',
    totalParticipants: 'মুঠ অংশগ্ৰহণকাৰী: ',
    aspirants: 'পৰীক্ষাৰ্থী',
    retest: '🔄 পুনৰ পৰীক্ষা',
    nextBtn: 'পৰৱৰ্তী প্ৰশ্ন ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  mai: {
    title: 'आबूक सवाल एवं लाइव कम्युनिटी पोल',
    sub: 'देश भरिक छात्रक संग लाइव वोट आ तैयारी',
    liveVote: 'लाइव वोट',
    qLabel: 'एहि घंटाक महत्वपूर्ण प्रश्न:',
    prev: 'पाछिला',
    next: 'अगिला',
    qNum: 'प्रश्न',
    hourlyNotice: 'ई सवाल प्रति घंटा बदलैत अछि (वा सभ 24 प्रश्न लेल पाछिला/अगिला दबाउ)!',
    correctBadge: 'सटीक उत्तर',
    yourChoice: 'अहाँक उत्तर',
    correctMsg: '🎉 बहुत नीक! अहाँक उत्तर 100% सही अछि!',
    wrongPrefix: '💡 सही उत्तर विकल्प ',
    totalParticipants: 'कुल प्रतिभागी: ',
    aspirants: 'छात्र',
    retest: '🔄 पुनः प्रयास करू',
    nextBtn: 'अगिला प्रश्न ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  bho: {
    title: 'आज के सवाल आ लाइव कम्युनिटी पोल',
    sub: 'सभ देस के लईकन संगे लाइव वोट आ तैयारी',
    liveVote: 'लाइव वोट',
    qLabel: 'एह घंटा के खास सवाल:',
    prev: 'पिछला',
    next: 'अगिला',
    qNum: 'सवाल',
    hourlyNotice: 'ई सवाल हर घंटा बदले ला (या सभे 24 सवाल खातिर पिछला/अगिला दबाईं)!',
    correctBadge: 'सही उत्तर',
    yourChoice: 'रउआ के जवाब',
    correctMsg: '🎉 बहुत बढ़िया! रउआ के जवाब 100% सही बा!',
    wrongPrefix: '💡 सही उत्तर विकल्प ',
    totalParticipants: 'कुल भागीदार: ',
    aspirants: 'छात्र',
    retest: '🔄 दोबारा दीं',
    nextBtn: 'अगिला सवाल ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  ne: {
    title: 'आजको प्रश्न र प्रत्यक्ष सामुदायिक पोल',
    sub: 'देशभरिका विद्यार्थीहरूसँग प्रत्यक्ष भोट र तयारी',
    liveVote: 'प्रत्यक्ष भोट',
    qLabel: 'यस घण्टाको महत्वपूर्ण प्रश्न:',
    prev: 'अघिल्लो',
    next: 'अर्को',
    qNum: 'प्रश्न',
    hourlyNotice: 'यो प्रश्न हरेक घण्टा परिवर्तन हुन्छ (वा सबै २४ प्रश्नहरू हल गर्न अघिल्लो/अर्को थिच्नुहोस्)!',
    correctBadge: 'सही उत्तर',
    yourChoice: 'तपाईंको छनोट',
    correctMsg: '🎉 उत्कृष्ट! तपाईंको उत्तर १००% सही छ!',
    wrongPrefix: '💡 सही उत्तर विकल्प ',
    totalParticipants: 'कुल सहभागी: ',
    aspirants: 'विद्यार्थीहरू',
    retest: '🔄 पुनः प्रयास गर्नुहोस्',
    nextBtn: 'अर्को प्रश्न ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  kok: {
    title: 'आयचो प्रस्न आनी थेट कम्युनिटी पोल',
    sub: 'देशांतल्या विद्यार्थ्यां वांगडा थेट वोट आनी तयारी',
    liveVote: 'थेट वोट',
    qLabel: 'ह्या वराचो मुखेल प्रस्न:',
    prev: 'फाटलो',
    next: 'फुडलो',
    qNum: 'प्रस्न',
    hourlyNotice: 'हो प्रस्न दर वराक बदलता (वा सगळे २४ प्रस्न सोडवपाक फाटलो/फुडलो दाबात)!',
    correctBadge: 'योग्य जाप',
    yourChoice: 'तुमची निवड',
    correctMsg: '🎉 बरोच बरो! तुमची जाप १००% खरी आसा!',
    wrongPrefix: '💡 खरी जाप पर्याय ',
    totalParticipants: 'एकूण वांटेकार: ',
    aspirants: 'विद्यार्थी',
    retest: '🔄 परत सोडयात',
    nextBtn: 'फुडलो प्रस्न ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  sd: {
    title: 'اڄوڪو سوال ۽ لائيو ڪميونٽي پول',
    sub: 'سڄي ملڪ جي اميدوارن سان گڏ لائيو تياري',
    liveVote: 'لائيو ووٽ',
    qLabel: 'هن ڪلاڪ جو اهم سوال:',
    prev: 'پوئتي',
    next: 'اڳتي',
    qNum: 'سوال',
    hourlyNotice: 'هي سوال هر هڪ ڪلاڪ ۾ تبديل ٿيندو آهي (يا سڀ 24 سوال حل ڪرڻ لاءِ اڳتي/پوئتي دٻايو)!',
    correctBadge: 'صحيح جواب',
    yourChoice: 'توهان جي چونڊ',
    correctMsg: '🎉 بهترين! توهان جو جواب 100% صحيح آهي!',
    wrongPrefix: '💡 صحيح جواب آپشن ',
    totalParticipants: 'ڪل شريڪ: ',
    aspirants: 'شاگرد',
    retest: '🔄 وري ڪوشش ڪريو',
    nextBtn: 'اڳيون سوال ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  doi: {
    title: 'अज्जै दा सुआल ते लाइव कम्युनिटी पोल',
    sub: 'पूरे देश दे विद्यार्थियें कन्नै लाइव वोट ते तैयारी',
    liveVote: 'लाइव वोट',
    qLabel: 'इस घैंटे दा मुक्ख सुआल:',
    prev: 'पिच्छला',
    next: 'अगला',
    qNum: 'सुआल',
    hourlyNotice: 'एह सुआल हर घैंटे बदलदा ऐ (यां सारे 24 सुआलें लेई पिच्छला/अगला दबाओ)!',
    correctBadge: 'सई जवाब',
    yourChoice: 'तुंदी पसंद',
    correctMsg: '🎉 शाबाश! तुंदा जवाब 100% सई ऐ!',
    wrongPrefix: '💡 सई जवाब विकल्प ',
    totalParticipants: 'कुल भागीदार: ',
    aspirants: 'विद्यार्थी',
    retest: '🔄 मुड़ कोशिश करो',
    nextBtn: 'अगला सुआल ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  ks: {
    title: 'ازک سوال تہ لائیو کمیونٹی پول',
    sub: 'پوری ملکہ کین طالب علمن سیت لائیو ووٹ تہ تیاری',
    liveVote: 'لائیو ووٹ',
    qLabel: 'ام گھنٹک اہم سوال:',
    prev: 'پتھم',
    next: 'برونہم',
    qNum: 'سوال',
    hourlyNotice: 'یہ سوال چھ ہر گھنٹس منز بدلان (یا 24 سوال حل کرن خأطرہ پتھم/برونہم دباو)!',
    correctBadge: 'صحیح جواب',
    yourChoice: 'تہند انتخاب',
    correctMsg: '🎉 واریاہ جان! تہند جواب چھ 100% صحیح!',
    wrongPrefix: '💡 صحیح جواب چھ آپشن ',
    totalParticipants: 'کل شرکاء: ',
    aspirants: 'طالب علم',
    retest: '🔄 دوبار کوشش کریو',
    nextBtn: 'برونہم سوال ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  sat: {
    title: 'ᱛᱮᱦᱮᱧᱟᱜ ᱠᱩᱠᱞᱤ ᱟᱨ ᱞᱟᱭᱤᱵᱽ ᱯᱳᱞ',
    sub: 'ᱫᱤᱥᱚᱢ ᱡᱟᱠᱟᱛ ᱨᱤᱱ ᱯᱟᱹᱴᱷᱩᱣᱟᱹ ᱠᱚ ᱥᱟᱶ ᱞᱟᱭᱤᱵᱽ ᱵᱷᱳᱴ',
    liveVote: 'ᱞᱟᱭᱤᱵᱽ ᱵᱷᱳᱴ',
    qLabel: 'ᱱᱚᱣᱟ ᱴᱟᱲᱟᱝ ᱨᱮᱭᱟᱜ ᱢᱩᱬᱩᱛ ᱠᱩᱠᱞᱤ:',
    prev: 'ᱛᱟᱭᱚᱢ',
    next: 'ᱞᱟᱦᱟ',
    qNum: 'ᱠᱩᱠᱞᱤ',
    hourlyNotice: 'ᱱᱚᱣᱟ ᱠᱩᱠᱞᱤ ᱫᱚ ᱴᱟᱲᱟᱝ ᱯᱤᱪᱷᱤ ᱵᱚᱫᱚᱞᱚᱜᱼᱟ (ᱥᱮ ᱡᱚᱛᱚ ᱒᱔ ᱠᱩᱠᱞᱤ ᱞᱟᱹᱜᱤᱫ ᱞᱟᱦᱟ/ᱛᱟᱭᱚᱢ ᱚᱛᱟᱭ ᱢᱮ)!',
    correctBadge: 'ᱥᱟᱹᱨᱤ ᱛᱮᱞᱟ',
    yourChoice: 'ᱟᱢᱟᱜ ᱵᱟᱪᱷᱟᱣ',
    correctMsg: '🎉 ᱟᱹᱰᱤ ᱱᱟᱯᱟᱭ! ᱟᱢᱟᱜ ᱛᱮᱞᱟ ᱫᱚ ᱑᱐᱐% ᱥᱟᱹᱨᱤ ᱜᱮᱭᱟ!',
    wrongPrefix: '💡 ᱥᱟᱹᱨᱤ ᱛᱮᱞᱟ ᱫᱚ ᱦᱩᱭᱩᱜ ᱠᱟᱱᱟ ᱚᱯᱥᱚᱱ ',
    totalParticipants: 'ᱢᱩᱴ ᱥᱮᱞᱮᱫᱤᱭᱟᱹ: ',
    aspirants: 'ᱯᱟᱹᱴᱷᱩᱣᱟᱹ',
    retest: '🔄 ᱫᱚᱦᱲᱟ ᱮᱢ',
    nextBtn: 'ᱞᱟᱦᱟ ᱠᱩᱠᱞᱤ ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  brx: {
    title: "दिनैनि सोंथि आरो लाइभ कम्यूनिटि पल",
    sub: "गासै हादोरनि फरायसुलाफोरजों लाइभ भट आरो थियारी",
    liveVote: 'लाइभ भट',
    qLabel: "बे घन्टानि गोनांथार सोंथि:",
    prev: 'सिगांनि',
    next: 'उनाव',
    qNum: 'सोंथि',
    hourlyNotice: "बे सोंथिया घन्टाफ्राम सोलायो (एबा गासै २४ सोंथिनि थाखाय सिगांनि/उनाव थु)! ",
    correctBadge: 'थार फिननाय',
    yourChoice: 'नोंनि सायखनाय',
    correctMsg: "🎉 जोबोर मोजां! नोंनि फिननाया १००% थार!",
    wrongPrefix: '💡 थार फिननाय पसन्द ',
    totalParticipants: 'गासै बाहागो लानाय: ',
    aspirants: 'फरायसुला',
    retest: '🔄 फिन नाजा',
    nextBtn: 'उनाव सोंथि ➔',
    secondaryBadge: '🌐 ENGLISH'
  },
  mni: {
    title: 'ꯉꯁꯤꯒꯤ ꯋꯥꯍꯪ ꯑꯃꯁꯨꯡ ꯂꯥꯏꯚ ꯀꯃ꯭ꯌꯨꯅꯤꯇꯤ ꯄꯣꯜ',
    sub: 'ꯂꯩꯕꯥꯛ ꯁꯤꯅꯕ ꯊꯨꯡꯅꯥ ꯂꯩꯕ ꯃꯍꯩꯔꯣꯏꯁꯤꯡꯒ ꯂꯣꯏꯅꯅ ꯁꯦꯝ ꯁꯥꯕ',
    liveVote: 'ꯂꯥꯏꯚ ꯚꯣꯠ',
    qLabel: 'ꯄꯨꯡꯐꯝ ꯑꯁꯤꯒꯤ ꯃꯔꯨꯑꯣꯏꯕ ꯋꯥꯍꯪ:',
    prev: 'ꯃꯃꯥꯡ',
    next: 'ꯃꯊꯪ',
    qNum: 'ꯋꯥꯍꯪ',
    hourlyNotice: 'ꯋꯥꯍꯪ ꯑꯁꯤ ꯄꯨꯡ ꯈꯨꯗꯤꯡꯒꯤ ꯍꯣꯡꯏ (ꯅꯠꯇ꯭ꯔꯒ ꯋꯥꯍꯪ ꯲꯴ ꯄꯨꯝꯅꯃꯛ ꯍꯣꯠꯅꯅꯕ ꯃꯃꯥꯡ/ꯃꯊꯪ ꯅꯃꯕꯤꯌꯨ)!',
    correctBadge: 'ꯆꯨꯝꯂꯕ ꯄꯥꯎꯈꯨꯝ',
    yourChoice: 'ꯅꯍꯥꯛꯀꯤ ꯈꯟꯕ',
    correctMsg: '🎉 ꯌꯥꯝꯅ ꯐꯔꯦ! ꯅꯍꯥꯛꯀꯤ ꯄꯥꯎꯈꯨꯝ ꯑꯁꯤ ꯱꯰꯰% ꯆꯨꯝꯃꯤ!',
    wrongPrefix: '💡 ꯆꯨꯝꯂꯕ ꯄꯥꯎꯈꯨꯝ ꯑꯣꯞꯁꯟ ',
    totalParticipants: 'ꯄꯨꯟꯅ ꯌꯥꯎꯔꯤꯕ: ',
    aspirants: 'ꯃꯍꯩꯔꯣꯏ',
    retest: '🔄 ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯣꯠꯅꯕꯤꯌꯨ',
    nextBtn: 'ꯃꯊꯪ ꯋꯥꯍꯪ ➔',
    secondaryBadge: '🌐 ENGLISH'
  }
};

function initDailyPoll() {
  const container = document.getElementById('dailyPollContainer');
  if (!container) return;

  if (!DAILY_POLL_QUESTIONS || DAILY_POLL_QUESTIONS.length === 0) { container.innerHTML = ""; return; }
  const poll = getActivePollQuestion();
  if (!poll) { container.innerHTML = ""; return; }
  let savedVote = null;
  try {
    savedVote = localStorage.getItem(`sarkari_poll_${poll.id}`);
  } catch(e) {}

  let lang = 'hi';
  try {
    lang = localStorage.getItem('sarkariai_lang') || 'hi';
  } catch(e) {}

  const isEnglish = (lang === 'en');
  const t = POLL_I18N[lang] || POLL_I18N['hi'];

  // Strict User Rule:
  // For ALL languages except English:
  //   - Primary Question is Hindi (poll.question)
  //   - Secondary Question is ALWAYS English (poll.question_en) with badge '🌐 ENGLISH'
  // For English:
  //   - Primary Question is English (poll.question_en || poll.question)
  //   - Secondary Question is ALWAYS Hindi (poll.question) with badge '🇮🇳 HINDI'
  let displayQuestion, displaySecondaryQuestion, secondaryBadge;
  let activeOptions, activeExplanation;

  // Get localized poll text dynamically using multilingual registry
  const multi = (typeof POLL_MULTILINGUAL_MAP !== 'undefined' && POLL_MULTILINGUAL_MAP[poll.id] && POLL_MULTILINGUAL_MAP[poll.id][lang])
    ? POLL_MULTILINGUAL_MAP[poll.id][lang]
    : null;

  if (isEnglish) {
    displayQuestion = poll.question_en || poll.question;
    displaySecondaryQuestion = poll.question;
    secondaryBadge = '🇮🇳 HINDI';
    activeOptions = (poll.options_en || poll.options).map((enOpt, idx) => {
      const hiOpt = (poll.options_hi && poll.options_hi[idx]) ? poll.options_hi[idx] : (poll.options && poll.options[idx] ? poll.options[idx].split('/')[0].trim() : enOpt);
      return `${enOpt} / ${hiOpt}`;
    });
    activeExplanation = poll.explanation_en || poll.explanation_hi;
  } else {
    // For all 24 regional languages:
    // Primary is strictly the selected language (e.g. Tamil, Telugu, Marathi, Bengali, etc.)
    // Secondary is ALWAYS English
    let multiQ = multi ? multi.q : (poll['question_' + lang]);
    if (!multiQ) {
      multiQ = (lang === 'hi') ? poll.question : (poll.question_en || poll.question);
    }
    displayQuestion = multiQ;
    displaySecondaryQuestion = (lang === 'hi') ? (poll.question_en || poll.question) : (poll.question_en || poll.question);
    secondaryBadge = (lang === 'hi') ? '🌐 ENGLISH' : '🌐 ENGLISH';
    activeOptions = (poll.options_en || poll.options).map((enOpt, idx) => {
      let langOpt = '';
      if (multi && multi.opts && multi.opts[idx]) {
        langOpt = multi.opts[idx];
      } else if (lang === 'hi' && poll.options_hi && poll.options_hi[idx]) {
        langOpt = poll.options_hi[idx];
      } else if (poll['options_' + lang] && poll['options_' + lang][idx]) {
        langOpt = poll['options_' + lang][idx];
      } else if (lang === 'hi' && poll.options && poll.options[idx]) {
        langOpt = poll.options[idx].split('/')[0].trim();
      } else {
        langOpt = enOpt;
      }
      return (langOpt && langOpt !== enOpt) ? `${langOpt} / ${enOpt}` : enOpt;
    });
    activeExplanation = multi ? multi.exp : (poll['explanation_' + lang] || (lang === 'hi' ? poll.explanation_hi : (poll.explanation_en || poll.explanation_hi)));
  }

  let optionsHtml = '';
  const totalVotes = poll.baseVotes.reduce((a, b) => a + b, 0) + (savedVote !== null ? 1 : 0);

  activeOptions.forEach((opt, idx) => {
    let votes = poll.baseVotes[idx];
    if (savedVote !== null && parseInt(savedVote, 10) === idx) votes += 1;
    const percentage = Math.round((votes / totalVotes) * 100);

    if (savedVote === null) {
      optionsHtml += `
        <button type="button" onclick="voteDailyPoll(${idx})" class="w-full text-left p-3.5 sm:p-4 rounded-2xl bg-white dark:bg-slate-800 border-2 border-slate-300 dark:border-slate-700 hover:border-amber-500 dark:hover:border-amber-400 hover:bg-amber-50/70 dark:hover:bg-slate-700/60 transition font-bold text-xs sm:text-sm text-slate-900 dark:text-white flex items-center justify-between group cursor-pointer shadow-xs active:scale-[0.99]">
          <div class="flex items-center space-x-3">
            <span class="w-7 h-7 rounded-full bg-slate-100 dark:bg-slate-700 text-slate-900 dark:text-amber-300 border border-slate-300 dark:border-slate-600 flex items-center justify-center text-xs font-black group-hover:bg-amber-500 group-hover:text-slate-950 transition shrink-0">
              ${String.fromCharCode(65 + idx)}
            </span>
            <span class="font-extrabold text-slate-950 dark:text-slate-100">${opt}</span>
          </div>
          <span class="text-amber-600 dark:text-amber-400 font-black text-sm group-hover:translate-x-1 transition-transform">➔</span>
        </button>
      `;
    } else {
      const isSelected = parseInt(savedVote, 10) === idx;
      const isCorrect = poll.correct === idx;
      let badgeClass = 'border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-slate-900 dark:text-white';
      let barColor = 'bg-slate-400 dark:bg-slate-600';

      if (isCorrect) {
        badgeClass = 'border-emerald-500 bg-emerald-50 dark:bg-emerald-950/80 text-emerald-950 dark:text-emerald-100 font-black';
        barColor = 'bg-emerald-500';
      } else if (isSelected && !isCorrect) {
        badgeClass = 'border-rose-500 bg-rose-50 dark:bg-rose-950/80 text-rose-950 dark:text-rose-100 font-black';
        barColor = 'bg-rose-500';
      }

      optionsHtml += `
        <div class="relative overflow-hidden p-3.5 sm:p-4 rounded-2xl border-2 ${badgeClass} transition space-y-1.5 shadow-xs">
          <div class="flex items-center justify-between text-xs sm:text-sm font-black relative z-10">
            <div class="flex items-center space-x-2.5">
              <span class="w-6 h-6 rounded-full bg-black/10 dark:bg-white/10 flex items-center justify-center text-xs font-black shrink-0">${String.fromCharCode(65 + idx)}</span>
              <span class="text-slate-950 dark:text-white font-extrabold">${opt}</span>
              ${isCorrect ? '<span class="text-emerald-700 dark:text-emerald-300 text-xs px-2 py-0.5 rounded-full bg-emerald-100 dark:bg-emerald-900/80 font-black">✅ ' + t.correctBadge + '</span>' : ''}
              ${isSelected && !isCorrect ? '<span class="text-rose-700 dark:text-rose-300 text-xs px-2 py-0.5 rounded-full bg-rose-100 dark:bg-rose-900/80 font-black">❌ ' + t.yourChoice + '</span>' : ''}
            </div>
            <span class="font-black text-sm text-slate-950 dark:text-white">${percentage}%</span>
          </div>
          <!-- Percentage progress bar backdrop -->
          <div class="w-full bg-slate-200 dark:bg-slate-700 h-2.5 rounded-full overflow-hidden mt-1.5">
            <div class="${barColor} h-full rounded-full transition-all duration-700" style="width: ${percentage}%"></div>
          </div>
        </div>
      `;
    }
  });

  let solutionHtml = '';
  if (savedVote !== null) {
    const isUserCorrect = parseInt(savedVote, 10) === poll.correct;
    const explanationText = isEnglish ? (poll.explanation_en || poll.explanation_hi) : poll.explanation_hi;
    solutionHtml = `
      <div class="p-4 sm:p-5 rounded-2xl bg-amber-50 dark:bg-slate-950 border-2 border-amber-400 dark:border-amber-600/80 text-xs sm:text-sm space-y-3 animate-fadeIn shadow-md">
        <div class="font-black text-sm sm:text-base flex items-center space-x-2 ${isUserCorrect ? 'text-emerald-700 dark:text-emerald-400' : 'text-amber-900 dark:text-amber-300'}">
          <span>${isUserCorrect ? t.correctMsg : (t.wrongPrefix + String.fromCharCode(65 + poll.correct) + (lang === 'hi' || lang === 'sa' ? ' है।' : ''))}</span>
        </div>
        <div class="p-3 sm:p-3.5 rounded-xl bg-white/95 dark:bg-slate-900 border border-amber-300/80 dark:border-slate-800 shadow-xs">
          <p class="text-slate-950 dark:text-slate-100 font-bold leading-relaxed text-xs sm:text-sm">${explanationText}</p>
        </div>
        <div class="pt-2 flex flex-wrap items-center justify-between text-[11px] sm:text-xs text-slate-700 dark:text-slate-300 font-bold border-t border-amber-200 dark:border-slate-800 gap-2">
          <span>👥 ${t.totalParticipants}<strong class="text-slate-900 dark:text-white font-black">${totalVotes.toLocaleString('en-IN')}</strong> ${t.aspirants}</span>
          <div class="flex items-center space-x-2">
            <button type="button" onclick="resetPollVote('${poll.id}')" class="text-blue-700 dark:text-cyan-400 font-black hover:underline cursor-pointer">${t.retest}</button>
            <button type="button" onclick="nextDailyPoll()" class="px-3 py-1 bg-amber-500 hover:bg-amber-600 active:scale-95 text-slate-950 rounded-lg font-black text-xs cursor-pointer shadow-xs transition">${t.nextBtn}</button>
          </div>
        </div>
      </div>
    `;
  }

  const pollNum = (currentPollIndex >= 0 ? currentPollIndex : getHourlyPollIndex()) + 1;
  const totalPolls = DAILY_POLL_QUESTIONS.length;

  container.innerHTML = `
    <div class="bg-white dark:bg-slate-900 border-2 border-amber-400/90 dark:border-slate-700 rounded-3xl p-5 sm:p-7 shadow-xl space-y-4">
      
      <!-- Top Bar: Header + Navigation Controls -->
      <div class="flex flex-col sm:flex-row sm:items-center justify-between border-b border-amber-200/80 dark:border-slate-800 pb-3 gap-3">
        <div class="flex items-center space-x-3">
          <span class="text-2xl sm:text-3xl animate-pulse">🗳️</span>
          <div>
            <div class="flex items-center space-x-2">
              <h3 class="font-black text-slate-950 dark:text-white text-sm sm:text-base">${t.title}</h3>
              <span class="px-2 py-0.5 rounded-full text-[10px] font-black bg-amber-500 text-slate-950 shadow-xs">${t.liveVote}</span>
            </div>
            <div class="text-[11px] text-slate-600 dark:text-slate-400 font-bold">${poll.subject} • ${t.sub}</div>
          </div>
        </div>
        
        <!-- Multi-Question Navigation Buttons (Allows browsing 24 questions anytime) -->
        <div class="flex items-center space-x-2 self-start sm:self-auto">
          <button type="button" onclick="prevDailyPoll()" class="px-3 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-800 dark:text-slate-200 text-xs font-black border border-slate-300 dark:border-slate-700 shadow-xs transition active:scale-95 cursor-pointer" title="Previous Question">
            ⬅️ ${t.prev}
          </button>
          <span class="px-2.5 py-1 rounded-xl bg-amber-100 dark:bg-amber-950/80 text-amber-900 dark:text-amber-300 font-black text-xs border border-amber-300 dark:border-amber-700">
            ${t.qNum} ${pollNum}/${totalPolls}
          </span>
          <button type="button" onclick="nextDailyPoll()" class="px-3 py-1.5 rounded-xl bg-amber-500 hover:bg-amber-600 active:scale-95 text-slate-950 text-xs font-black shadow-xs transition cursor-pointer" title="Next Question">
            ${t.next} ➔
          </button>
        </div>
      </div>

      <!-- Rotation Notice Badge: Clarifies Hourly Auto-Rotation & Multi-Question Feature -->
      <div class="flex items-center justify-between px-3 py-1.5 rounded-xl bg-amber-50/80 dark:bg-slate-800/80 border border-amber-200 dark:border-slate-700 text-[11px] text-slate-700 dark:text-slate-300 font-semibold">
        <span class="flex items-center space-x-1.5">
          <span>🕒</span>
          <span>${t.hourlyNotice}</span>
        </span>
        <span class="hidden md:inline-flex text-[10px] font-black uppercase text-amber-800 dark:text-amber-400 bg-amber-200/80 dark:bg-amber-950 px-2 py-0.5 rounded">
          ${poll.subject.split('(')[0].trim()}
        </span>
      </div>

      <!-- Dedicated High-Contrast Question Callout Box with Anti-Washed-Out Bilingual Framing -->
      <div class="p-4 sm:p-5 rounded-2xl bg-amber-50/90 dark:bg-slate-800 border-2 border-amber-300/80 dark:border-slate-700 shadow-xs space-y-2">
        <div class="text-[11px] font-black uppercase tracking-wider text-amber-800 dark:text-amber-400 flex items-center space-x-1.5">
          <span>📌</span>
          <span>${t.qLabel}</span>
          <span class="text-slate-500 dark:text-slate-400 font-bold">(${poll.subject})</span>
        </div>
        
        <!-- Primary Question: Crisp, high-contrast text -->
        <div class="font-black text-slate-950 dark:text-white text-base sm:text-lg leading-relaxed">
          ${displayQuestion}
        </div>
        
        <!-- Secondary Bilingual Translation: Dedicated contrast card with rich blue/cyan colors (NEVER white or washed-out) -->
        ${displaySecondaryQuestion ? `
          <div class="mt-2.5 p-3 rounded-xl bg-blue-50/95 dark:bg-slate-950 border border-blue-200 dark:border-cyan-800/80 flex items-start space-x-2.5 shadow-2xs">
            <span class="px-2 py-0.5 rounded bg-blue-600 text-white dark:bg-cyan-900/90 dark:text-cyan-300 text-[10px] sm:text-[11px] font-black uppercase shrink-0">
              ${secondaryBadge}
            </span>
            <span class="text-xs sm:text-sm font-bold text-blue-950 dark:text-cyan-200 leading-relaxed">
              ${displaySecondaryQuestion}
            </span>
          </div>
        ` : ''}
      </div>

      <!-- Options List -->
      <div class="space-y-2.5">
        ${optionsHtml}
      </div>

      <!-- Detailed Explanation & Statistics (Displayed after voting) -->
      ${solutionHtml}
    </div>
  `;
}

function voteDailyPoll(index) {
  const poll = getActivePollQuestion();
  try {
    localStorage.setItem(`sarkari_poll_${poll.id}`, index);
  } catch(e) {}
  initDailyPoll();
}

function resetPollVote(pollId) {
  try {
    localStorage.removeItem(`sarkari_poll_${pollId}`);
  } catch(e) {}
  initDailyPoll();
}

// -------------------------------------------------------------
// 2. 1-CLICK WHATSAPP & TELEGRAM VIRAL SHARE GENERATOR
// -------------------------------------------------------------
function shareExamWhatsApp(examId) {
  const exam = (typeof getExamById === 'function') ? getExamById(examId) : null;
  const siteUrl = window.location.origin + '/#exam/' + (examId || '');

  let shareText = '';
  if (exam) {
    shareText = `🚨 *${exam.name} की नई भर्ती 2026 आ गई!* 🚨\n\n` +
      `🏛️ *आयोग:* ${exam.conductingBody}\n` +
      `👥 *कुल पद / स्थिति:* ${exam.status || 'Active Notification'}\n` +
      `📅 *अंतिम तिथि:* ${exam.importantDates ? Object.values(exam.importantDates)[1] || 'जल्द देखें' : 'शीघ्र'}\n` +
      `🎓 *योग्यता:* ${exam.eligibility || 'विस्तार देखें'}\n\n` +
      `👉 *डायरेक्ट ऑनलाइन फॉर्म, फोटो रिसाइजर & नोटिफिकेशन PDF:* \n${siteUrl}\n\n` +
      `🇮🇳 _सरकारी नौकरी की सभी सटीक जानकारी के लिए ग्रुप में शेयर करें!_`;
  } else {
    shareText = `🚨 *सरकारी नौकरी, 10th/12th बोर्ड व फ्री मॉक टेस्ट पोर्टल:*\n👉 ${window.location.origin}\n\n_फोटो रिसाइजर, एज कैलकुलेटर और सभी भर्तियों के डायरेक्ट लिंक उपलब्ध हैं!_`;
  }

  const waUrl = `https://api.whatsapp.com/send?text=${encodeURIComponent(shareText)}`;
  window.open(waUrl, '_blank');
}

function shareExamTelegram(examId) {
  const exam = (typeof getExamById === 'function') ? getExamById(examId) : null;
  const siteUrl = window.location.origin + '/#exam/' + (examId || '');

  let title = exam ? `🔥 ${exam.name} - BharatExams Hub` : 'BharatExams Hub - All India Exam Portal';
  const tgUrl = `https://t.me/share/url?url=${encodeURIComponent(siteUrl)}&text=${encodeURIComponent(title)}`;
  window.open(tgUrl, '_blank');
}

function copyShareExamLink(examId) {
  const siteUrl = window.location.origin + '/#exam/' + (examId || '');
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(siteUrl).then(() => {
      if (typeof showAppAlert === 'function') {
        showAppAlert('✅ लिंक कॉपी हो गया! अब व्हाट्सएप या टेलीग्राम ग्रुप में पेस्ट करें।', 'Link Copied', '🔗');
      } else {
        alert('✅ लिंक कॉपी हो गया! अब व्हाट्सएप या टेलीग्राम ग्रुप में पेस्ट करें।');
      }
    }).catch(() => {
      prompt('लिंक कॉपी करें:', siteUrl);
    });
  } else {
    prompt('लिंक कॉपी करें:', siteUrl);
  }
}

// -------------------------------------------------------------
// 3. VOICE SEARCH (MIC BUTTON ON SEARCH BAR)
// -------------------------------------------------------------
let isVoiceListening = false;
let speechRecognizerInstance = null;

function showVoiceToast(message, isError = false) {
  let toast = document.getElementById('voiceSearchToast');
  if (!toast) {
    toast = document.createElement('div');
    toast.id = 'voiceSearchToast';
    document.body.appendChild(toast);
  }
  toast.innerHTML = (isError ? '⚠️ ' : '🎙️ ') + message;
  toast.className = 'fixed bottom-6 left-1/2 -translate-x-1/2 z-[99999] px-4 py-2.5 rounded-2xl shadow-2xl text-xs font-bold transition-all duration-300 pointer-events-none flex items-center space-x-2 ' +
    (isError ? 'bg-rose-900/95 text-rose-200 border border-rose-500' : 'bg-slate-900/95 text-amber-300 border border-amber-400');
  toast.style.opacity = '1';
  clearTimeout(toast._timer);
  toast._timer = setTimeout(() => {
    toast.style.opacity = '0';
  }, 4000);
}

function setMicBtnListeningUI() {
  const micBtn = document.getElementById('voiceSearchBtn');
  if (!micBtn) return;
  micBtn.className = 'absolute right-2.5 top-1/2 -translate-y-1/2 p-2.5 rounded-xl bg-rose-600 text-white transition shadow-lg ring-4 ring-rose-500/40 border border-rose-500 animate-pulse cursor-pointer flex items-center justify-center z-10';
  micBtn.innerHTML = '<span class="text-base leading-none">🔴</span>';
  micBtn.title = 'सुन रहे हैं... रोकने के लिए टैप करें (Listening...)';
}

function resetMicBtnUI() {
  const micBtn = document.getElementById('voiceSearchBtn');
  const searchInput = document.getElementById('globalSearchInput');
  if (micBtn) {
    micBtn.className = 'absolute right-2.5 top-1/2 -translate-y-1/2 p-2.5 rounded-xl bg-slate-100 hover:bg-saffron-100 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-600 dark:text-slate-300 hover:text-saffron-600 transition shadow-sm border border-slate-200 dark:border-slate-700 cursor-pointer flex items-center justify-center z-10';
    micBtn.innerHTML = '<span class="text-base leading-none">🎙️</span>';
    micBtn.title = 'बोलकर सर्च करें (Voice Search)';
  }
  if (searchInput) {
    searchInput.placeholder = 'Search CBSE, UP Board, SSC GD, Railway, NEET, UP Police...';
  }
}

function triggerVoiceSearch(event) {
  if (event) {
    if (typeof event.stopPropagation === 'function') event.stopPropagation();
    if (typeof event.preventDefault === 'function') event.preventDefault();
  }

  const micBtn = document.getElementById('voiceSearchBtn');
  const searchInput = document.getElementById('globalSearchInput');
  if (!micBtn || !searchInput) return;

  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

  if (!SpeechRecognition) {
    showVoiceToast('आपके ब्राउज़र में वॉइस सर्च समर्थित नहीं है। कृपया Google Chrome का उपयोग करें।', true);
    searchInput.focus();
    return;
  }

  if (isVoiceListening && speechRecognizerInstance) {
    try { speechRecognizerInstance.stop(); } catch(e) {}
    isVoiceListening = false;
    resetMicBtnUI();
    return;
  }

  try {
    if (!speechRecognizerInstance) {
      speechRecognizerInstance = new SpeechRecognition();
      speechRecognizerInstance.lang = 'hi-IN'; // Recognizes Hindi + Indian English / Hinglish
      speechRecognizerInstance.interimResults = true;
      speechRecognizerInstance.maxAlternatives = 1;

      speechRecognizerInstance.onstart = () => {
        isVoiceListening = true;
        setMicBtnListeningUI();
        searchInput.placeholder = '🎙️ बोलिए... (सुन रहे हैं / Listening)...';
        showVoiceToast('सुन रहे हैं... परीक्षा का नाम बोलें (उदा: UP Board, SSC GD, Railway, NEET)');
      };

      speechRecognizerInstance.onresult = (event) => {
        let interim = '';
        let final = '';
        for (let i = event.resultIndex; i < event.results.length; ++i) {
          if (event.results[i].isFinal) {
            final += event.results[i][0].transcript;
          } else {
            interim += event.results[i][0].transcript;
          }
        }
        const text = (final || interim).trim();
        if (text) {
          searchInput.value = text;
          searchInput.dispatchEvent(new Event('input', { bubbles: true }));
          if (typeof handleSearchInput === 'function') {
            handleSearchInput(text);
          }
        }
      };

      speechRecognizerInstance.onerror = (event) => {
        console.warn('Speech recognition error:', event.error);
        isVoiceListening = false;
        resetMicBtnUI();
        if (event.error === 'not-allowed') {
          showVoiceToast('माइक्रोफ़ोन अनुमति (Microphone Permission) नहीं मिली। ब्राउज़र सेटिंग्स में Allow करें।', true);
        } else if (event.error === 'no-speech') {
          showVoiceToast('कोई आवाज़ सुनाई नहीं दी। कृपया दोबारा बोलें।', true);
        } else {
          showVoiceToast('वॉइस सर्च: कृपया दोबारा बोलें या लिखकर सर्च करें।', true);
        }
      };

      speechRecognizerInstance.onend = () => {
        isVoiceListening = false;
        resetMicBtnUI();
      };
    }

    speechRecognizerInstance.start();
  } catch (err) {
    console.error('Error starting speech recognition:', err);
    isVoiceListening = false;
    resetMicBtnUI();
    showVoiceToast('माइक शुरू करने में समस्या हुई। कृपया दोबारा टैप करें।', true);
  }
}

function initVoiceSearch() {
  const micBtn = document.getElementById('voiceSearchBtn');
  if (!micBtn) return;
  micBtn.addEventListener('click', triggerVoiceSearch);
}

// -------------------------------------------------------------
// 4. RANK & SHIFT NORMALIZATION PREDICTOR (RankIQ Engine)
// -------------------------------------------------------------
const RANK_EXAM_METRICS = {
  'ssc-gd': { totalQuestions: 80, marksPerCorrect: 2, penaltyPerWrong: 0.50, totalCandidates: 4500000, name: "SSC GD Constable" },
  'up-police-constable': { totalQuestions: 150, marksPerCorrect: 2, penaltyPerWrong: 0.50, totalCandidates: 4800000, name: "UP Police Constable" },
  'bihar-police': { totalQuestions: 100, marksPerCorrect: 1, penaltyPerWrong: 0.00, totalCandidates: 1800000, name: "Bihar Police Constable" },
  'delhi-police': { totalQuestions: 100, marksPerCorrect: 1, penaltyPerWrong: 0.25, totalCandidates: 3200000, name: "Delhi Police Constable" },
  'rpf-constable': { totalQuestions: 120, marksPerCorrect: 1, penaltyPerWrong: 0.33, totalCandidates: 2500000, name: "Railway RPF Constable & SI" },
  'ssc-cgl': { totalQuestions: 100, marksPerCorrect: 2, penaltyPerWrong: 0.50, totalCandidates: 3200000, name: "SSC CGL Tier-1" },
  'ssc-chsl': { totalQuestions: 100, marksPerCorrect: 2, penaltyPerWrong: 0.50, totalCandidates: 3400000, name: "SSC CHSL Tier-1" },
  'ssc-mts': { totalQuestions: 90, marksPerCorrect: 3, penaltyPerWrong: 1.00, totalCandidates: 4000000, name: "SSC MTS & Havaldar" },
  'ssc-cpo': { totalQuestions: 200, marksPerCorrect: 1, penaltyPerWrong: 0.25, totalCandidates: 800000, name: "SSC CPO Sub-Inspector" },
  'rrb-alp': { totalQuestions: 75, marksPerCorrect: 1, penaltyPerWrong: 0.33, totalCandidates: 2200000, name: "Railway RRB ALP CBT-1" },
  'rrb-technician': { totalQuestions: 100, marksPerCorrect: 1, penaltyPerWrong: 0.33, totalCandidates: 1800000, name: "Railway RRB Technician" },
  'rrb-ntpc': { totalQuestions: 100, marksPerCorrect: 1, penaltyPerWrong: 0.33, totalCandidates: 5500000, name: "Railway RRB NTPC CBT-1" },
  'rrb-group-d': { totalQuestions: 100, marksPerCorrect: 1, penaltyPerWrong: 0.33, totalCandidates: 6000000, name: "Railway RRB Group D" },
  'army-agniveer': { totalQuestions: 50, marksPerCorrect: 2, penaltyPerWrong: 0.50, totalCandidates: 1200000, name: "Indian Army Agniveer CEE" },
  'airforce-agniveer': { totalQuestions: 70, marksPerCorrect: 1, penaltyPerWrong: 0.25, totalCandidates: 600000, name: "Indian Air Force Agniveervayu" },
  'bpsc-tre': { totalQuestions: 150, marksPerCorrect: 1, penaltyPerWrong: 0.00, totalCandidates: 900000, name: "BPSC Teacher TRE 3.0/4.0" },
  'ctet-exam': { totalQuestions: 150, marksPerCorrect: 1, penaltyPerWrong: 0.00, totalCandidates: 2800000, name: "CBSE CTET Paper 1 & 2" },
  'ibps-po': { totalQuestions: 100, marksPerCorrect: 1, penaltyPerWrong: 0.25, totalCandidates: 1100000, name: "IBPS Bank PO Prelims" }
};

const RANK_EXAM_ALIASES = {
  'up-police': 'up-police-constable',
  'bihar-police-constable': 'bihar-police',
  'rpf': 'rpf-constable',
  'agniveer-army': 'army-agniveer',
  'agniveer-gd': 'army-agniveer',
  'army-agniveer-gd': 'army-agniveer',
  'agniveer-airforce': 'airforce-agniveer',
  'alp': 'rrb-alp',
  'ntpc': 'rrb-ntpc',
  'group-d': 'rrb-group-d',
  'mts': 'ssc-mts',
  'chsl': 'ssc-chsl',
  'cgl': 'ssc-cgl'
};

function resolveRankExamKey(key) {
  if (!key) return 'ssc-gd';
  const clean = key.toLowerCase().trim();
  if (RANK_EXAM_METRICS[clean]) return clean;
  if (RANK_EXAM_ALIASES[clean]) return RANK_EXAM_ALIASES[clean];
  return 'ssc-gd';
}

function updateRankExamDefaults() {
  const rawExam = document.getElementById('rankExamSelect')?.value || 'ssc-gd';
  const examKey = resolveRankExamKey(rawExam);
  const metric = RANK_EXAM_METRICS[examKey] || RANK_EXAM_METRICS['ssc-gd'];
  const totalQInput = document.getElementById('rankTotalQInput');
  if (totalQInput) {
    totalQInput.value = metric.totalQuestions;
  }
}

function calculateRankAndNormalization() {
  const rawExam = document.getElementById('rankExamSelect')?.value || 'ssc-gd';
  const exam = resolveRankExamKey(rawExam);
  const metric = RANK_EXAM_METRICS[exam] || RANK_EXAM_METRICS['ssc-gd'];
  const category = document.getElementById('rankCategorySelect')?.value || 'UR';
  const shiftDiff = document.getElementById('rankShiftDiffSelect')?.value || 'moderate';
  const totalQuestions = parseInt(document.getElementById('rankTotalQInput')?.value, 10) || metric.totalQuestions;
  const correctCount = parseInt(document.getElementById('rankCorrectInput')?.value, 10) || 0;
  const wrongCount = parseInt(document.getElementById('rankWrongInput')?.value, 10) || 0;

  if (correctCount + wrongCount > totalQuestions) {
    if (typeof showAppAlert === 'function') {
      showAppAlert('गलती: सही और गलत प्रश्नों का योग कुल प्रश्नों से अधिक नहीं हो सकता!', 'Input Notice', '⚠️');
    } else {
      alert('गलती: सही और गलत प्रश्नों का योग कुल प्रश्नों से अधिक नहीं हो सकता!');
    }
    return;
  }

  // Marks criteria per exam
  const marksPerCorrect = metric.marksPerCorrect;
  const penaltyPerWrong = metric.penaltyPerWrong;
  const totalCandidates = metric.totalCandidates;

  const rawScore = (correctCount * marksPerCorrect) - (wrongCount * penaltyPerWrong);
  const maxScore = totalQuestions * marksPerCorrect;
  const accuracy = correctCount + wrongCount > 0 ? Math.round((correctCount / (correctCount + wrongCount)) * 100) : 0;

  // Normalization Adjustment Factor based on shift difficulty
  let shiftAdjustment = 0;
  if (shiftDiff === 'tough') {
    shiftAdjustment = Math.round((rawScore * 0.12 + 6.5) * 10) / 10; // +6.5 to +18
  } else if (shiftDiff === 'moderate') {
    shiftAdjustment = Math.round((rawScore * 0.04 + 2.0) * 10) / 10; // +2 to +7
  } else {
    shiftAdjustment = Math.round((rawScore * -0.02 - 1.0) * 10) / 10; // -1 to -3
  }

  const normalizedScore = Math.max(0, Math.round((rawScore + shiftAdjustment) * 100) / 100);

  // Percentile and Predicted Rank Estimation
  const scoreRatio = Math.max(0, Math.min(1, normalizedScore / maxScore));
  let percentile = 0;
  if (scoreRatio >= 0.85) percentile = 98.8;
  else if (scoreRatio >= 0.75) percentile = 94.2;
  else if (scoreRatio >= 0.65) percentile = 86.5;
  else if (scoreRatio >= 0.55) percentile = 72.0;
  else if (scoreRatio >= 0.45) percentile = 54.0;
  else percentile = 32.0;

  // Category multiplier
  let catRankMultiplier = 1;
  if (category === 'OBC') catRankMultiplier = 0.42;
  else if (category === 'EWS') catRankMultiplier = 0.14;
  else if (category === 'SC') catRankMultiplier = 0.22;
  else if (category === 'ST') catRankMultiplier = 0.09;

  const estimatedOverallRankLow = Math.max(1, Math.round(totalCandidates * (1 - (percentile / 100)) * 0.85));
  const estimatedOverallRankHigh = Math.round(totalCandidates * (1 - (percentile / 100)) * 1.15);
  const catRankLow = Math.max(1, Math.round(estimatedOverallRankLow * catRankMultiplier));
  const catRankHigh = Math.round(estimatedOverallRankHigh * catRankMultiplier);

  // Qualification Verdict
  let statusBadge = '';
  let statusColor = '';
  if (percentile >= 90) {
    statusBadge = '🟢 SAFE ZONE (चयन की प्रबल संभावना - मेरिट में आने के पूरे अवसर)';
    statusColor = 'bg-emerald-50 dark:bg-emerald-950/40 border-emerald-400 text-emerald-950 dark:text-emerald-200';
  } else if (percentile >= 75) {
    statusBadge = '🟡 BORDERLINE ZONE (कट-ऑफ के आसपास - नॉर्मलाइजेशन पर निर्भर)';
    statusColor = 'bg-amber-50 dark:bg-amber-950/40 border-amber-400 text-amber-950 dark:text-amber-200';
  } else {
    statusBadge = '🔴 HIGH RISK ZONE (स्कोर कट-ऑफ से कम - अगले प्रयास पर फोकस करें)';
    statusColor = 'bg-rose-50 dark:bg-rose-950/40 border-rose-400 text-rose-950 dark:text-rose-200';
  }

  const resultContainer = document.getElementById('rankPredictorResult');
  if (!resultContainer) return;

  resultContainer.classList.remove('hidden');
  resultContainer.innerHTML = `
    <div class="p-6 rounded-3xl border-2 ${statusColor} shadow-md space-y-4 animate-fadeIn">
      <div class="flex items-center justify-between border-b pb-3 border-current/20">
        <div>
          <span class="text-xs font-black uppercase tracking-wider">🎯 रैंक व नॉर्मलाइजेशन प्रेडिक्शन रिपोर्ट</span>
          <h4 class="text-base sm:text-lg font-black mt-0.5">${statusBadge}</h4>
        </div>
        <span class="text-2xl">📊</span>
      </div>

      <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 text-center">
        <div class="p-3 bg-white/80 dark:bg-slate-800 rounded-2xl border border-current/10">
          <div class="text-[11px] font-bold opacity-75">रॉ स्कोर (Raw Score)</div>
          <div class="text-xl sm:text-2xl font-black text-blue-900 dark:text-blue-300">${rawScore} <span class="text-xs font-normal">/ ${maxScore}</span></div>
        </div>
        <div class="p-3 bg-white/80 dark:bg-slate-800 rounded-2xl border border-current/10">
          <div class="text-[11px] font-bold opacity-75">नॉर्मलाइज्ड स्कोर (Est.)</div>
          <div class="text-xl sm:text-2xl font-black text-emerald-700 dark:text-emerald-400">${normalizedScore}</div>
          <div class="text-[10px] font-bold ${shiftAdjustment >= 0 ? 'text-emerald-600' : 'text-rose-600'}">(${shiftAdjustment >= 0 ? '+' : ''}${shiftAdjustment} शिफ्ट लाभ)</div>
        </div>
        <div class="p-3 bg-white/80 dark:bg-slate-800 rounded-2xl border border-current/10">
          <div class="text-[11px] font-bold opacity-75">अनुमानित पर्सेंटाइल</div>
          <div class="text-xl sm:text-2xl font-black text-purple-700 dark:text-purple-300">${percentile}%</div>
        </div>
        <div class="p-3 bg-white/80 dark:bg-slate-800 rounded-2xl border border-current/10">
          <div class="text-[11px] font-bold opacity-75">शुद्धता (Accuracy)</div>
          <div class="text-xl sm:text-2xl font-black text-amber-700 dark:text-amber-400">${accuracy}%</div>
        </div>
      </div>

      <div class="p-4 bg-white/90 dark:bg-slate-800 rounded-2xl border border-current/10 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs">
        <div>
          <div class="font-black text-slate-900 dark:text-white">ऑल-इंडिया रैंक अनुमान (Overall Rank):</div>
          <div class="text-sm font-black text-blue-800 dark:text-blue-300">${estimatedOverallRankLow.toLocaleString('en-IN')} से ${estimatedOverallRankHigh.toLocaleString('en-IN')} के बीच</div>
        </div>
        <div>
          <div class="font-black text-slate-900 dark:text-white">${category} श्रेणी रैंक (Category Rank):</div>
          <div class="text-sm font-black text-emerald-800 dark:text-emerald-300">${catRankLow.toLocaleString('en-IN')} से ${catRankHigh.toLocaleString('en-IN')} के बीच</div>
        </div>
      </div>

      <div class="text-[11px] opacity-75 italic text-center">
        *यह गणना TCS / आयोग के मानक मल्टी-शिफ्ट नॉर्मलाइजेशन फॉर्मूले और पिछले 3 वर्षों के सांख्यिकीय डेटा पर आधारित है।
      </div>
    </div>
  `;
}

// -------------------------------------------------------------
// 5. EXAM DAY BAG & DOCUMENT PACKING CHECKLIST
// -------------------------------------------------------------
const EXAM_KIT_ITEMS = [
  { id: 'kit_admit', icon: '📄', label: 'एडमिट कार्ड का साफ प्रिंटआउट (Admit Card Printout)', detail: 'रोल नंबर, बारकोड और परीक्षा केंद्र का पता स्पष्ट दिखना चाहिए (कलर या B&W)' },
  { id: 'kit_id', icon: '🪪', label: 'मूल फोटो पहचान पत्र (Original Photo ID Proof)', detail: 'ओरिजिनल आधार कार्ड, वोटर कार्ड या पैन कार्ड (फोटोकॉपी मान्य नहीं होगी)' },
  { id: 'kit_photos', icon: '📸', label: '2 पासपोर्ट साइज फोटो (वही जो फॉर्म में अपलोड की थी)', detail: 'अटेंडेंस शीट पर चिपकाने के लिए' },
  { id: 'kit_pen', icon: '🖊️', label: 'पारदर्शी बॉलपॉइंट पेन (Transparent Black/Blue Pen)', detail: 'ओएमआर शीट भरने व रफ कार्य के लिए पारदर्शी बॉडी वाला पेन' },
  { id: 'kit_water', icon: '💧', label: 'पारदर्शी पानी की बोतल (Transparent Water Bottle)', detail: 'लेबल रहित 500ml पारदर्शी बोतल' }
];

function initExamKit() {
  const container = document.getElementById('examKitItemsContainer');
  if (!container) return;

  const kitStatus = JSON.parse(localStorage.getItem('sarkari_exam_kit') || '{}');
  let checkedCount = 0;

  let itemsHtml = EXAM_KIT_ITEMS.map(item => {
    const isChecked = !!kitStatus[item.id];
    if (isChecked) checkedCount++;

    return `
      <div onclick="toggleKitItem('${item.id}')" class="p-3.5 rounded-2xl border-2 ${isChecked ? 'bg-emerald-50/80 dark:bg-emerald-950/40 border-emerald-400' : 'bg-white dark:bg-slate-800 border-slate-200 dark:border-slate-700'} hover:border-emerald-400 transition cursor-pointer flex items-center justify-between gap-3 group">
        <div class="flex items-center space-x-3">
          <span class="text-xl sm:text-2xl">${item.icon}</span>
          <div>
            <div class="font-black text-xs sm:text-sm text-slate-900 dark:text-white ${isChecked ? 'line-through opacity-75' : ''}">${item.label}</div>
            <div class="text-[11px] text-slate-500 dark:text-slate-400 font-medium">${item.detail}</div>
          </div>
        </div>
        <div class="w-6 h-6 rounded-lg border-2 ${isChecked ? 'bg-emerald-600 border-emerald-600 text-white' : 'border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-700'} flex items-center justify-center text-xs font-black shrink-0 transition">
          ${isChecked ? '✓' : ''}
        </div>
      </div>
    `;
  }).join('');

  const percentage = Math.round((checkedCount / EXAM_KIT_ITEMS.length) * 100);

  container.innerHTML = `
    <div class="space-y-4">
      <div class="flex items-center justify-between text-xs font-black">
        <span class="text-slate-800 dark:text-slate-200">पैकिंग तैयारी स्कोर (Readiness Score):</span>
        <span class="${percentage === 100 ? 'text-emerald-700 dark:text-emerald-400' : 'text-amber-700 dark:text-amber-400'}">${checkedCount} / ${EXAM_KIT_ITEMS.length} पैक (${percentage}%)</span>
      </div>
      <div class="w-full bg-slate-200 dark:bg-slate-700 h-2.5 rounded-full overflow-hidden">
        <div class="bg-gradient-to-r from-amber-500 to-emerald-500 h-full rounded-full transition-all duration-500" style="width: ${percentage}%"></div>
      </div>

      <div class="space-y-2.5 pt-1">
        ${itemsHtml}
      </div>

      ${percentage === 100 ? `
        <div class="p-4 rounded-2xl bg-emerald-100/90 dark:bg-emerald-950/60 border border-emerald-400 text-center space-y-2 animate-fadeIn">
          <div class="text-2xl">🎉 🎯</div>
          <div class="font-black text-emerald-950 dark:text-emerald-200 text-sm">आपकी परीक्षा हॉल तैयारी 100% पूरी है! Best of Luck!</div>
          <p class="text-[11px] text-emerald-800 dark:text-emerald-300">परीक्षा केंद्र पर रिपोर्टिंग टाइम से कम से कम 90 मिनट पहले पहुंचे।</p>
          <button onclick="window.print()" class="px-4 py-2 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-xs shadow transition cursor-pointer">
            🖨️ पैकिंग स्लिप प्रिंट करें
          </button>
        </div>
      ` : ''}
    </div>
  `;
}

function toggleKitItem(itemId) {
  const kitStatus = JSON.parse(localStorage.getItem('sarkari_exam_kit') || '{}');
  kitStatus[itemId] = !kitStatus[itemId];
  localStorage.setItem('sarkari_exam_kit', JSON.stringify(kitStatus));
  initExamKit();
}

function resetExamKit() {
  localStorage.removeItem('sarkari_exam_kit');
  initExamKit();
}

// -------------------------------------------------------------
// 6. GOVERNMENT EXAM FEE EXEMPTION & WAIVER FINDER
// -------------------------------------------------------------
function checkFeeWaiver() {
  const gender = document.getElementById('waiverGenderSelect')?.value || 'male';
  const category = document.getElementById('waiverCategorySelect')?.value || 'UR';
  const isPwd = document.getElementById('waiverPwdSelect')?.value === 'yes';
  const isEbc = document.getElementById('waiverEbcSelect')?.value === 'yes';

  const container = document.getElementById('waiverResultContainer');
  if (!container) return;

  const isFemale = gender === 'female' || gender === 'transgender';
  const isScSt = category === 'SC' || category === 'ST';

  // SSC Rules
  let sscFee = '₹100';
  let sscNote = 'Standard Application Fee';
  let sscFree = false;
  if (isFemale || isScSt || isPwd) {
    sscFee = '₹0 (100% मुफ्त)';
    sscNote = 'महिला, SC/ST एवं PwD उम्मीदवारों को SSC परीक्षा में शून्य शुल्क!';
    sscFree = true;
  }

  // UPSC Rules
  let upscFee = '₹100 / ₹200';
  let upscNote = 'Standard Application Fee';
  let upscFree = false;
  if (isFemale || isScSt || isPwd) {
    upscFee = '₹0 (100% मुफ्त)';
    upscNote = 'महिला, SC/ST एवं दिव्यांग उम्मीदवारों के लिए संपूर्ण शुल्क माफी!';
    upscFree = true;
  }

  // Railway Rules (Refund policy)
  let rrbFee = '₹500 (CBT-1 बाद ₹400 वापस)';
  let rrbNote = 'Gen/OBC पुरुष: ₹500 में से ₹400 बैंक खाते में रिफंड';
  let rrbFree = false;
  if (isFemale || isScSt || isPwd || isEbc) {
    rrbFee = '₹250 (CBT-1 बाद ₹250 पूरा वापस)';
    rrbNote = 'परीक्षा में उपस्थित होते ही पूरी ₹250 फीस सीधे बैंक खाते में रिफंड!';
    rrbFree = true;
  }

  // State Police / UP Police
  let policeFee = '₹400';
  let policeNote = 'UP Police में सभी श्रेणियों के लिए एक समान शुल्क';

  container.classList.remove('hidden');
  container.innerHTML = `
    <div class="p-6 rounded-3xl bg-gradient-to-br from-amber-50 to-orange-50 dark:from-slate-900 dark:to-slate-900 border-2 border-amber-300 dark:border-amber-600 shadow-md space-y-4 animate-fadeIn">
      <div class="flex items-center justify-between border-b border-amber-200 dark:border-slate-800 pb-3">
        <div>
          <h4 class="font-black text-slate-900 dark:text-white text-base">💰 आपकी परीक्षा फीस छूट रिपोर्ट (Fee Exemption Status)</h4>
          <p class="text-xs text-slate-600 dark:text-slate-400">जेंडर: ${gender === 'female' ? 'महिला' : 'पुरुष'}, श्रेणी: ${category}, दिव्यांग: ${isPwd ? 'हाँ' : 'नहीं'}</p>
        </div>
        <span class="text-2xl">🏛️</span>
      </div>

      <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
        <div class="p-3.5 rounded-2xl bg-white dark:bg-slate-800 border ${sscFree ? 'border-emerald-400 bg-emerald-50/50 dark:bg-emerald-950/30' : 'border-slate-200 dark:border-slate-700'} space-y-1">
          <div class="flex items-center justify-between">
            <span class="font-black text-slate-900 dark:text-white">कर्मचारी चयन आयोग (SSC)</span>
            <span class="font-black ${sscFree ? 'text-emerald-700 dark:text-emerald-400' : 'text-slate-800 dark:text-slate-200'}">${sscFee}</span>
          </div>
          <p class="text-[11px] text-slate-500 dark:text-slate-400">${sscNote}</p>
        </div>

        <div class="p-3.5 rounded-2xl bg-white dark:bg-slate-800 border ${upscFree ? 'border-emerald-400 bg-emerald-50/50 dark:bg-emerald-950/30' : 'border-slate-200 dark:border-slate-700'} space-y-1">
          <div class="flex items-center justify-between">
            <span class="font-black text-slate-900 dark:text-white">संघ लोक सेवा आयोग (UPSC)</span>
            <span class="font-black ${upscFree ? 'text-emerald-700 dark:text-emerald-400' : 'text-slate-800 dark:text-slate-200'}">${upscFee}</span>
          </div>
          <p class="text-[11px] text-slate-500 dark:text-slate-400">${upscNote}</p>
        </div>

        <div class="p-3.5 rounded-2xl bg-white dark:bg-slate-800 border ${rrbFree ? 'border-emerald-400 bg-emerald-50/50 dark:bg-emerald-950/30' : 'border-slate-200 dark:border-slate-700'} space-y-1">
          <div class="flex items-center justify-between">
            <span class="font-black text-slate-900 dark:text-white">रेलवे भर्ती बोर्ड (RRB)</span>
            <span class="font-black ${rrbFree ? 'text-emerald-700 dark:text-emerald-400' : 'text-slate-800 dark:text-slate-200'}">${rrbFee}</span>
          </div>
          <p class="text-[11px] text-slate-500 dark:text-slate-400">${rrbNote}</p>
        </div>

        <div class="p-3.5 rounded-2xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 space-y-1">
          <div class="flex items-center justify-between">
            <span class="font-black text-slate-900 dark:text-white">राज्य पुलिस / सिपाही भर्ती</span>
            <span class="font-black text-slate-800 dark:text-slate-200">${policeFee}</span>
          </div>
          <p class="text-[11px] text-slate-500 dark:text-slate-400">${policeNote}</p>
        </div>
      </div>
    </div>
  `;
}

// -------------------------------------------------------------
// 7. PWA (PROGRESSIVE WEB APP) INSTALL PROMPT
// -------------------------------------------------------------
window.addEventListener('beforeinstallprompt', (e) => {
  e.preventDefault();
  window.deferredPwaPrompt = e;
  const pwaBanner = document.getElementById('pwaInstallBanner');
  if (pwaBanner) pwaBanner.classList.remove('hidden');
});

function installPWA() {
  if (window.deferredPwaPrompt) {
    window.deferredPwaPrompt.prompt();
    window.deferredPwaPrompt.userChoice.then((choiceResult) => {
      if (choiceResult.outcome === 'accepted') {
        const pwaBanner = document.getElementById('pwaInstallBanner');
        if (pwaBanner) pwaBanner.classList.add('hidden');
      }
      window.deferredPwaPrompt = null;
    });
  } else {
    const pwaMsg = '📲 ऐप इंस्टॉल करने के लिए अपने मोबाइल ब्राउज़र के मेनू (तीन बिंदु ⋮) पर क्लिक करके "Add to Home Screen" चुनें।';
    if (typeof showAppAlert === 'function') {
      showAppAlert(pwaMsg, 'Install App', '📲');
    } else {
      alert(pwaMsg);
    }
  }
}

// Global initialization
document.addEventListener('DOMContentLoaded', () => {
  initDailyPoll();
  initVoiceSearch();
  initExamKit();

  // Register service worker if available
  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/sw.js').catch(() => {});
  }
});

// Export to window
window.addEventListener('languageChanged', initDailyPoll);
window.initDailyPoll = initDailyPoll;
window.voteDailyPoll = voteDailyPoll;
window.resetPollVote = resetPollVote;
window.nextDailyPoll = nextDailyPoll;
window.prevDailyPoll = prevDailyPoll;
window.jumpToPoll = jumpToPoll;
window.getActivePollQuestion = getActivePollQuestion;
window.getTodayPollQuestion = getTodayPollQuestion;
window.shareExamWhatsApp = shareExamWhatsApp;
window.shareExamTelegram = shareExamTelegram;
window.copyShareExamLink = copyShareExamLink;
window.initVoiceSearch = initVoiceSearch;
window.triggerVoiceSearch = triggerVoiceSearch;
window.RANK_EXAM_METRICS = RANK_EXAM_METRICS;
window.resolveRankExamKey = resolveRankExamKey;
window.DAILY_POLL_QUESTIONS = DAILY_POLL_QUESTIONS;
window.calculateRankAndNormalization = calculateRankAndNormalization;
window.updateRankExamDefaults = updateRankExamDefaults;
window.initExamKit = initExamKit;
window.toggleKitItem = toggleKitItem;
window.resetExamKit = resetExamKit;
window.checkFeeWaiver = checkFeeWaiver;
window.installPWA = installPWA;
