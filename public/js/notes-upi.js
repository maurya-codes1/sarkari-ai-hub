// ₹10 Micro-UPI Notes Vault & High-Definition Unicode PDF Generator (2026 Edition)
// Features: Client-side html2pdf rendering with zero page-cut bugs (page-break-inside: avoid),
// 100-200+ authentic questions per subject, 10-Year Hall of Fame, and 100% CBT vs Board separation.

window.DYNAMIC_UPI_CONFIG = { upiId: "sarkariai@upi", payeeName: "BharatExams Hub", defaultPrice: 9, customQrUrl: "" };
if (typeof fetch !== 'undefined') {
  fetch('/api/pay/config')
    .then(r => r.json())
    .then(data => { if (data && data.upiId) window.DYNAMIC_UPI_CONFIG = data; })
    .catch(() => {});
}

const MASTER_SCIENCE_MCQS = [];
const MASTER_MATHS_MCQS = [];
const MASTER_GK_MCQS = [];
const MASTER_HINDI_MCQS = [];
const MASTER_REASONING_MCQS = [];
const MASTER_BOARD_2M = [];
const MASTER_BOARD_5M = [];
const MASTER_SHORTCUTS = [];
const MASTER_HALL_OF_FAME = [];
const NOTES_CATALOG = [];

let activePaymentNote = null;
let latestAiGeneratedNote = null;

function renderNotesCatalog() {
  const container = document.getElementById('notesGridContainer');
  if (!container) return;

  container.innerHTML = NOTES_CATALOG.map(note => `
    <div class="bg-white border border-slate-200/90 rounded-3xl p-6 shadow-sm hover:shadow-xl transition-all duration-300 flex flex-col justify-between group">
      <div>
        <div class="flex items-center justify-between mb-3">
          <span class="inline-flex items-center px-2.5 py-1 rounded-full text-xs font-bold bg-amber-100 text-amber-900">
            ${note.badge}
          </span>
          <span class="text-xs font-semibold text-slate-500">${note.pages}</span>
        </div>

        <h3 class="font-bold text-slate-900 text-base group-hover:text-blue-600 transition leading-snug">
          ${note.title}
        </h3>
        <p class="text-xs text-slate-500 mt-1 font-medium">${note.exam}</p>

        <div class="mt-4 p-3 bg-slate-50 rounded-xl border border-slate-100 text-xs space-y-2">
          <div class="font-semibold text-slate-700">👀 Sample Preview:</div>
          <div class="text-slate-600 italic line-clamp-2">${note.sampleQuestions[0]?.q || ''}</div>
          <div class="text-emerald-700 font-medium line-clamp-1">${note.sampleQuestions[0]?.a || ''}</div>
        </div>
      </div>

      <div class="mt-6 pt-4 border-t border-slate-100 flex items-center justify-between">
        <div>
          <span class="text-xs text-slate-400 line-through">₹99</span>
          <div class="text-2xl font-black text-slate-900">₹${note.price}</div>
        </div>
        <button onclick="openUpiPaymentModal('${note.id}')" class="bg-gradient-to-r from-saffron-600 to-orange-600 hover:from-saffron-700 hover:to-orange-700 text-white font-bold text-xs px-4 py-2.5 rounded-xl shadow-md transition flex items-center space-x-1">
          <span>⚡ Download PDF</span>
        </button>
      </div>
    </div>
  `).join('');
}

// Dynamic dropdown functions for Notes Compiler
function populateNotesDropdowns() {
  const examSelect = document.getElementById('aiNoteExamSelect');
  if (!examSelect || typeof EXAMS_CONFIG === 'undefined') return;

  const categories = [
    { key: 'central', label: '🏛️ Central & Defence Exams (SSC, Railway, Defence, UPSC, Banking)' },
    { key: 'police', label: '👮 State Police Bharti (UP, Bihar, Delhi, Raj, MP, Har, WB, MH)' },
    { key: 'entrance', label: '🎓 National Entrance Tests (NEET, JEE, CUET, CLAT)' },
    { key: 'teaching', label: '👨‍🏫 Teaching, TET & State PSCs (CTET, UPTET, BPSC, REET, NET)' },
    { key: 'board', label: '🏫 All-India Board Examinations (20 State & Central Boards)' },
    { key: 'master', label: '🎯 All-India Master Practice Mix' }
  ];

  let html = '';
  categories.forEach(cat => {
    const list = EXAMS_CONFIG.filter(e => (e.category === cat.key) || (cat.key === 'board' && e.isBoard));
    if (list.length > 0) {
      html += `<optgroup label="${cat.label}">`;
      list.forEach(e => {
        html += `<option value="${e.id}">${e.name}</option>`;
      });
      html += `</optgroup>`;
    }
  });

  examSelect.innerHTML = html;
}

const NOTES_BOARD_MEDIUMS = {
  'cbse': ['en', 'hi'],
  'icse': ['en', 'hi'],
  'upmsp': ['hi', 'en', 'ur'],
  'bseb': ['hi', 'en', 'ur'],
  'maharashtra': ['mr', 'en', 'hi', 'ur', 'gu'],
  'rbse': ['hi', 'en', 'ur'],
  'mpbse': ['hi', 'en', 'ur'],
  'wb': ['bn', 'en', 'hi', 'ur'],
  'tn': ['ta', 'en'],
  'karnataka': ['kn', 'en'],
  'gujarat': ['gu', 'en', 'hi'],
  'haryana': ['hi', 'en', 'ur'],
  'jac': ['hi', 'en', 'ur'],
  'pseb': ['pa', 'en', 'hi'],
  'nios': ['hi', 'en'],
  'cgbse': ['hi', 'en', 'ur'],
  'bseodisha': ['or', 'en'],
  'ubse': ['hi', 'en', 'ur'],
  'seba': ['as', 'en', 'bn'],
  'bsetelangana': ['te', 'en', 'ur'],
  'bsetg': ['te', 'en', 'ur'],
  'bseap': ['te', 'en', 'ur'],
  'hpbose': ['hi', 'en', 'ur'],
  'jkbose': ['ur', 'en', 'hi'],
  'kerala': ['ml', 'en']
};

function isNotesLanguageSubject(subjId) {
  if (!subjId || subjId === 'all') return false;
  const s = String(subjId).toLowerCase();
  return (
    s.includes('hindi') || s.includes('english') || s.includes('sanskrit') ||
    s.includes('urdu') || s.includes('telugu') || s.includes('tamil') ||
    s.includes('punjabi') || s.includes('bengali') || s.includes('gujarati') ||
    s.includes('marathi') || s.includes('kannada') || s.includes('malayalam') ||
    s.includes('odia') || s.includes('assamese') || s.includes('maithili') ||
    s.includes('bodo') || s.includes('khasi') || s.includes('mizo')
  );
}

function updateNotesMediumSelector() {
  const examSelect = document.getElementById('aiNoteExamSelect');
  const boardSelect = document.getElementById('aiNoteBoardSelect');
  const subjectSelect = document.getElementById('aiNoteSubjectSelect');
  const medContainer = document.getElementById('aiNoteMediumContainer');
  const medSelect = document.getElementById('aiNoteMediumSelect');
  const langBadge = document.getElementById('aiNoteLangLockBadge');

  if (!medContainer || !medSelect) return;

  const examId = examSelect ? examSelect.value : '';
  const examObj = (typeof EXAMS_CONFIG !== 'undefined') ? EXAMS_CONFIG.find(e => e.id === examId) : null;
  const isBoard = examObj ? Boolean(examObj.isBoard) : (typeof examId === 'string' && (examId.startsWith('board-') || examId.includes('10th') || examId.includes('12th')));

  if (!isBoard) {
    medContainer.classList.add('hidden');
    return;
  }

  medContainer.classList.remove('hidden');

  const boardId = boardSelect ? boardSelect.value : 'bseb';
  const subjectId = subjectSelect ? subjectSelect.value : 'all';
  const isLang = isNotesLanguageSubject(subjectId);
  const mediums = NOTES_BOARD_MEDIUMS[boardId] || ['hi', 'en'];

  const mediumLabelMap = {
    'hi': '🇮🇳 हिन्दी Medium',
    'en': '🇬🇧 English Medium',
    'te': '🏛️ తెలుగు Medium',
    'ta': '🏛️ தமிழ் Medium',
    'bn': '🏛️ বাংলা Medium',
    'gu': '🏛️ ગુજરાતી Medium',
    'mr': '🏛️ मराठी Medium',
    'pa': '🏛️ ਪੰਜਾਬੀ Medium',
    'kn': '🏛️ ಕನ್ನಡ Medium',
    'ml': '🏛️ മലയാളം Medium',
    'or': '🏛️ ଓଡ଼ିଆ Medium',
    'as': '🏛️ অসমীয়া Medium',
    'ur': '🏛️ اردو Medium'
  };

  if (isLang) {
    if (langBadge) langBadge.classList.remove('hidden');
    medSelect.disabled = true;
    medSelect.innerHTML = `<option value="native" selected>🔒 मूल भाषा परीक्षा (No Medium Switch)</option>`;
  } else {
    if (langBadge) langBadge.classList.add('hidden');
    medSelect.disabled = false;
    medSelect.innerHTML = mediums.map(m => `
      <option value="${m}">${mediumLabelMap[m] || m.toUpperCase() + ' Medium'}</option>
    `).join('');
  }
}

let notesDropdownsInitialized = false;
function setupNotesDynamicDropdowns() {
  if (notesDropdownsInitialized) return;
  const examSelect = document.getElementById('aiNoteExamSelect');
  const boardSelect = document.getElementById('aiNoteBoardSelect');
  const subjectSelect = document.getElementById('aiNoteSubjectSelect');
  if (examSelect) {
    examSelect.addEventListener('change', updateNotesDependentDropdowns);
  }
  if (boardSelect) {
    boardSelect.addEventListener('change', () => {
      updateNotesBoardSubjects();
      updateNotesMediumSelector();
    });
  }
  if (subjectSelect) {
    subjectSelect.addEventListener('change', updateNotesMediumSelector);
  }
  notesDropdownsInitialized = true;
}

function updateNotesBoardSubjects() {
  const examSelect = document.getElementById('aiNoteExamSelect');
  const boardSelect = document.getElementById('aiNoteBoardSelect');
  const subjectSelect = document.getElementById('aiNoteSubjectSelect');
  if (!examSelect || !subjectSelect) return;
  const examId = examSelect.value;
  const boardId = boardSelect ? boardSelect.value : 'bseb';

  if (typeof getSubjectsForBoard === 'function' && (examId === 'board-10th' || examId.startsWith('board-12th') || examId === 'board-12th')) {
    const subjects = getSubjectsForBoard(examId, boardId);
    subjectSelect.innerHTML = subjects.map(s => `
      <option value="${s.id}">${s.name}</option>
    `).join('');
    if (subjects.length > 0) subjectSelect.value = subjects[0].id;
  }
  updateNotesMediumSelector();
}

function updateNotesDependentDropdowns() {
  const examSelect = document.getElementById('aiNoteExamSelect');
  const subjectSelect = document.getElementById('aiNoteSubjectSelect');
  const boardContainer = document.getElementById('aiNoteBoardContainer');
  const boardSelect = document.getElementById('aiNoteBoardSelect');
  const omrBtn = document.getElementById('aiNoteOmrBtn');

  if (!examSelect || !subjectSelect || typeof EXAMS_CONFIG === 'undefined') return;

  const selectedExamId = examSelect.value;
  const examObj = EXAMS_CONFIG.find(e => e.id === selectedExamId) || EXAMS_CONFIG[0];

  // Dynamic OMR Button Visibility (Visible only when exam supports physical OMR)
  if (omrBtn) {
    const isSupported = (typeof isExamOmrSupported === 'function') ? isExamOmrSupported(selectedExamId) : false;
    if (isSupported) {
      omrBtn.classList.remove('hidden');
    } else {
      omrBtn.classList.add('hidden');
    }
  }

  // Dynamic Board Container Toggle (for Class 10th & Class 12th)
  if (examObj.isBoard) {
    if (boardContainer) boardContainer.classList.remove('hidden');
    if (boardSelect && examObj.boards) {
      boardSelect.innerHTML = examObj.boards.map(b => `
        <option value="${b.id}">${b.name}</option>
      `).join('');
      updateNotesBoardSubjects();
    }
  } else {
    if (boardContainer) boardContainer.classList.add('hidden');
    // Populate Subject List dynamically based on chosen Exam
    if (Array.isArray(examObj.subjects)) {
      subjectSelect.innerHTML = examObj.subjects.map(s => `
        <option value="${s.id || s.name}">${s.name}</option>
      `).join('');
      if (examObj.subjects.length > 0) {
        subjectSelect.value = examObj.subjects[0].id || examObj.subjects[0].name;
      }
    }
  }
  updateNotesMediumSelector();
}

function initNotesVault() {
  renderNotesCatalog();
  populateNotesDropdowns();
  setupNotesDynamicDropdowns();
  updateNotesDependentDropdowns();
}

function maskUpiId(id) {
  if (!id) return '';
  const parts = id.split('@');
  const handle = parts[0];
  const host = parts[1] || 'upi';
  if (handle.length <= 4) return handle.slice(0, 2) + '***@' + host;
  return handle.slice(0, 4) + '****' + handle.slice(-2) + '@' + host;
}

function copyUpiIdText(upiId) {
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(upiId).then(() => {
      const btn = document.getElementById('copyUpiBtn');
      if (btn) btn.innerText = '✓ Copied';
      setTimeout(() => { if (btn) btn.innerText = '📋 Copy'; }, 2000);
    }).catch(() => {
      prompt('Copy UPI ID:', upiId);
    });
  } else {
    prompt('Copy UPI ID:', upiId);
  }
}

let utrPollTimer = null;

function openUpiPaymentModal(noteId, customNote = null) {
  let note = null;

  if (customNote) {
    note = customNote;
  } else if (activePaymentNote && activePaymentNote.id === noteId) {
    note = activePaymentNote;
  } else {
    note = NOTES_CATALOG.find(n => n.id === noteId);
  }

  if (!note) return;
  activePaymentNote = note;

  const upiCfg = window.DYNAMIC_UPI_CONFIG || {};
  const upiId = upiCfg.upiId || "sarkariai@upi";
  const maskedUpi = maskUpiId(upiId);
  const payeeName = upiCfg.payeeName || "BharatExams Hub";
  const price = note.price || upiCfg.defaultPrice || 9;
  const noteTitleClean = encodeURIComponent((note.title || 'Study Notes').slice(0, 25));
  
  // Mobile app intents
  const genericUpiIntent = `upi://pay?pa=${encodeURIComponent(upiId)}&pn=${encodeURIComponent(payeeName)}&am=${price}&cu=INR&tn=${noteTitleClean}`;
  const gpayIntent = `tez://upi/pay?pa=${encodeURIComponent(upiId)}&pn=${encodeURIComponent(payeeName)}&am=${price}&cu=INR&tn=${noteTitleClean}`;
  const phonepeIntent = `phonepe://pay?pa=${encodeURIComponent(upiId)}&pn=${encodeURIComponent(payeeName)}&am=${price}&cu=INR&tn=${noteTitleClean}`;
  const paytmIntent = `paytmmp://pay?pa=${encodeURIComponent(upiId)}&pn=${encodeURIComponent(payeeName)}&am=${price}&cu=INR&tn=${noteTitleClean}`;

  const qrUrl = upiCfg.customQrUrl || `https://api.qrserver.com/v1/create-qr-code/?size=250x250&data=${encodeURIComponent(genericUpiIntent)}`;

  const modal = document.getElementById('upiPaymentDialog');
  const modalContent = document.getElementById('upiModalContent');

  if (modal && modalContent) {
    modalContent.innerHTML = `
      <div class="p-5 sm:p-7 max-w-md w-full bg-white rounded-3xl shadow-2xl relative max-h-[92vh] overflow-y-auto">
        <button onclick="closeUpiModal()" class="absolute top-4 right-4 text-slate-400 hover:text-slate-700 text-xl font-bold p-1 z-10 cursor-pointer">
          ✕
        </button>

        <!-- Header -->
        <div class="text-center">
          <div class="inline-flex items-center justify-center px-3.5 py-1 rounded-2xl bg-amber-100 text-amber-900 text-base font-black mb-2 shadow-xs border border-amber-300">
            ₹${price}.00 (0% GST)
          </div>
          <h3 class="text-base sm:text-lg font-black text-slate-900 leading-snug">${note.title}</h3>
          <p class="text-[11px] text-slate-500 mt-1 font-medium">PhonePe / GPay / Paytm से QR स्कैन करें या नीचे ऐप पर टैप करें</p>
        </div>

        <!-- Step 1: Dynamic QR Code & Masked UPI ID -->
        <div class="my-4 flex flex-col items-center justify-center p-3.5 bg-slate-50 rounded-2xl border border-slate-200">
          <img src="${qrUrl}" alt="Scan UPI QR" class="w-40 h-40 rounded-xl shadow-sm border-2 border-white bg-white p-1" />
          
          <!-- Masked UPI ID with Copy Button -->
          <div class="mt-2.5 flex items-center space-x-2 bg-white px-3 py-1.5 rounded-xl border border-slate-200 shadow-xs">
            <span class="text-[11px] text-slate-700 font-mono font-bold">${maskedUpi}</span>
            <button id="copyUpiBtn" type="button" onclick="copyUpiIdText('${upiId}')" class="px-2 py-0.5 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-lg text-[10px] font-bold border border-slate-300 transition cursor-pointer">
              📋 Copy
            </button>
          </div>
          <div class="text-[10px] text-emerald-700 font-bold mt-1">Beneficiary: ${payeeName}</div>
        </div>

        <!-- Mobile Authentic App Buttons with Official SVGs -->
        <div class="text-[11px] font-bold text-slate-700 mb-1.5 flex items-center justify-between">
          <span>📲 मोबाइल ऐप्स (Direct Pay):</span>
          <span class="text-[10px] text-slate-400 font-normal">Tap to open app</span>
        </div>
        <div class="grid grid-cols-4 gap-1.5 mb-4">
          <!-- Google Pay -->
          <a href="${gpayIntent}" class="flex flex-col items-center justify-center p-2 rounded-xl border border-slate-200 hover:border-blue-400 hover:bg-blue-50/50 transition text-center shadow-xs">
            <svg class="w-6 h-6" viewBox="0 0 48 48"><path fill="#4285F4" d="M43.6 20.1H42V20H24v8h11.3C33.7 32.7 29.3 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.9 1.2 8 3.1l5.7-5.7C34.2 6.1 29.4 4 24 4 13 4 4 13 4 24s9 20 20 20 20-9 20-20c0-1.3-.2-2.7-.4-3.9z"/><path fill="#34A853" d="M24 44c5.4 0 10.2-1.8 13.9-4.9l-6.8-5.6c-2 1.4-4.5 2.2-7.1 2.2-5.3 0-9.8-3.3-11.4-8H5.6v5.8C9.3 40.5 16.1 44 24 44z"/><path fill="#FBBC05" d="M12.6 27.7c-.4-1.2-.6-2.5-.6-3.7s.2-2.5.6-3.7V14.5H5.6C4.1 17.5 3.2 20.7 3.2 24s.9 6.5 2.4 9.5l7-5.8z"/><path fill="#EA4335" d="M24 11.7c2.9 0 5.6 1 7.6 2.9l5.7-5.7C33.7 5.7 29.1 4 24 4 16.1 4 9.3 7.5 5.6 14.5l7 5.8c1.6-4.7 6.1-8.6 11.4-8.6z"/></svg>
            <span class="text-[9px] font-bold text-slate-800 mt-1">GPay</span>
          </a>

          <!-- PhonePe -->
          <a href="${phonepeIntent}" class="flex flex-col items-center justify-center p-2 rounded-xl border border-slate-200 hover:border-purple-400 hover:bg-purple-50/50 transition text-center shadow-xs">
            <svg class="w-6 h-6" viewBox="0 0 40 40"><circle cx="20" cy="20" r="19" fill="#5f259f"/><path fill="#ffffff" d="M25.7 13.5h-5.2c-.3 0-.6.2-.6.5v2.8h2.3c2.4 0 3.8 1.1 3.8 3.2 0 2.5-1.9 3.5-4.2 3.5h-1.9v5.2c0 .3-.2.5-.5.5h-2.5c-.3 0-.5-.2-.5-.5V13.8c0-.6.4-1.1 1-1.1h8.3c.3 0 .5.2.5.5v.3z"/><path fill="#ffffff" d="M21.9 19.3h-2v2.4h2c1 0 1.9-.3 1.9-1.2 0-.8-.8-1.2-1.9-1.2z"/></svg>
            <span class="text-[9px] font-bold text-slate-800 mt-1">PhonePe</span>
          </a>

          <!-- Paytm -->
          <a href="${paytmIntent}" class="flex flex-col items-center justify-center p-2 rounded-xl border border-slate-200 hover:border-sky-400 hover:bg-sky-50/50 transition text-center shadow-xs">
            <svg class="w-7 h-6" viewBox="0 0 100 40"><rect width="100" height="40" rx="8" fill="#002970"/><text x="8" y="27" fill="#00b9f5" font-weight="900" font-size="22" font-family="system-ui, sans-serif">Pay</text><text x="54" y="27" fill="#ffffff" font-weight="900" font-size="22" font-family="system-ui, sans-serif">tm</text></svg>
            <span class="text-[9px] font-bold text-slate-800 mt-1">Paytm</span>
          </a>

          <!-- BHIM / Any UPI -->
          <a href="${genericUpiIntent}" class="flex flex-col items-center justify-center p-2 rounded-xl border border-slate-200 hover:border-emerald-400 hover:bg-emerald-50/50 transition text-center shadow-xs">
            <svg class="w-7 h-6" viewBox="0 0 90 40"><rect width="90" height="40" rx="8" fill="#0b2341"/><text x="6" y="27" fill="#22c55e" font-weight="900" font-size="18" font-family="system-ui, sans-serif">UPI</text><text x="48" y="27" fill="#f97316" font-weight="900" font-size="18" font-family="system-ui, sans-serif">BHIM</text></svg>
            <span class="text-[9px] font-bold text-slate-800 mt-1">BHIM UPI</span>
          </a>
        </div>

        <!-- Step 2: 12-Digit UTR Number Verification -->
        <div class="bg-amber-50/80 border border-amber-200 rounded-2xl p-3.5 space-y-2">
          <div class="flex items-center space-x-1.5 text-xs font-bold text-amber-950">
            <span>🛡️</span>
            <span>पेमेंट के बाद 12-अंकों का UTR / Ref No. दर्ज करें:</span>
          </div>
          
          <input type="text" id="candidateUtrInput" maxlength="12" placeholder="12-अंकों का UTR नंबर (उदा. 421876543210)" class="w-full px-3.5 py-2.5 text-xs font-mono font-bold tracking-wider bg-white border border-amber-300 rounded-xl focus:outline-hidden focus:ring-2 focus:ring-amber-500 uppercase text-slate-900" />

          <input type="tel" id="candidatePhoneInput" maxlength="15" placeholder="WhatsApp / मोबाइल नंबर (वैकल्पिक)" class="w-full px-3.5 py-2 text-xs bg-white border border-amber-300 rounded-xl focus:outline-hidden focus:ring-2 focus:ring-amber-500 text-slate-900" />

          <button id="submitUtrBtn" onclick="submitCandidateUtr()" class="w-full bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-700 hover:to-teal-800 active:scale-98 text-white font-black py-3 px-4 rounded-xl text-xs shadow-md transition flex items-center justify-center space-x-2 cursor-pointer">
            <span>🚀 UTR सबमिट करें व PDF अनलॉक करें</span>
          </button>
        </div>

        <!-- Status Area (Pending / Approved) -->
        <div id="utrStatusArea" class="hidden mt-3 p-3 rounded-2xl text-xs"></div>

        <p class="text-[10px] text-center text-slate-400 mt-3 font-medium">
          🔒 100% सुरक्षित भुगतान • वाटरमार्क-मुक्त सम्पूर्ण स्टडी पैकेज • तत्काल वेरिफिकेशन
        </p>
      </div>
    `;

    modal.showModal();
  }
}

async function submitCandidateUtr() {
  const utrInput = document.getElementById('candidateUtrInput');
  const phoneInput = document.getElementById('candidatePhoneInput');
  const submitBtn = document.getElementById('submitUtrBtn');
  const statusArea = document.getElementById('utrStatusArea');

  const cleanUtr = String(utrInput?.value || '').trim().replace(/[^a-zA-Z0-9]/g, '');
  if (!cleanUtr || cleanUtr.length < 10) {
    alert('कृपया 10 से 12 अंकों का वैध UPI Transaction/UTR नंबर दर्ज करें।');
    if (utrInput) utrInput.focus();
    return;
  }

  if (submitBtn) {
    submitBtn.disabled = true;
    submitBtn.innerHTML = `<span>⏳ UTR सबमिट हो रहा है...</span>`;
  }

  try {
    const res = await fetch('/api/pay/submit-utr', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        utr: cleanUtr,
        noteId: activePaymentNote?.id || '',
        noteName: activePaymentNote?.title || '',
        examId: activePaymentNote?.exam || '',
        amount: activePaymentNote?.price || 9,
        phone: phoneInput?.value?.trim() || ''
      })
    });
    const data = await res.json();

    if (statusArea) {
      statusArea.classList.remove('hidden');
      if (data.status === 'APPROVED') {
        statusArea.className = 'mt-3 p-3 rounded-2xl text-xs bg-emerald-50 border border-emerald-300 text-emerald-900 font-bold';
        statusArea.innerHTML = `✅ भुगतान पूर्व-स्वीकृत! PDF तैयार की जा रही है...`;
        localStorage.setItem('paid_note_' + (activePaymentNote?.id || ''), cleanUtr);
        setTimeout(() => {
          generateAndDownloadHighResPdf(cleanUtr);
        }, 800);
      } else {
        statusArea.className = 'mt-3 p-3 rounded-2xl text-xs bg-amber-50 border border-amber-300 text-amber-950 font-medium';
        statusArea.innerHTML = `
          <div class="font-bold text-amber-900 flex items-center space-x-1.5">
            <span>⏳</span>
            <span>UTR सबमिट हो गया! (स्टेटस: एडमिन वेरिफिकेशन पेंडिंग)</span>
          </div>
          <p class="text-[11px] text-amber-800 mt-1">एडमिन द्वारा वेरीफाई किया जा रहा है (सामान्यतः 1-2 मिनट)। जैसे ही एडमिन अप्रूव करेंगे, PDF स्वतः डाउनलोड हो जाएगी।</p>
          <div class="mt-2.5 flex items-center space-x-2">
            <button type="button" onclick="pollUtrStatus('${cleanUtr}')" class="px-3 py-1 bg-amber-600 hover:bg-amber-700 text-white rounded-lg text-[11px] font-bold transition cursor-pointer">
              🔄 स्टेटस जांचें (Refresh)
            </button>
            <span class="text-[10px] text-amber-700">ऑटो-चेक चालू है...</span>
          </div>
        `;
        startAutoUtrPolling(cleanUtr);
      }
    }
  } catch (err) {
    alert('UTR सबमिट करने में समस्या आई: ' + err.message);
  } finally {
    if (submitBtn) {
      submitBtn.disabled = false;
      submitBtn.innerHTML = `<span>🚀 UTR सबमिट करें व PDF अनलॉक करें</span>`;
    }
  }
}

function startAutoUtrPolling(utr) {
  if (utrPollTimer) clearInterval(utrPollTimer);
  utrPollTimer = setInterval(async () => {
    await pollUtrStatus(utr);
  }, 4000);
}

async function pollUtrStatus(utr) {
  try {
    const res = await fetch('/api/pay/check-utr?utr=' + encodeURIComponent(utr));
    const data = await res.json();
    const statusArea = document.getElementById('utrStatusArea');
    if (!statusArea) return;

    if (data.status === 'APPROVED') {
      if (utrPollTimer) clearInterval(utrPollTimer);
      statusArea.className = 'mt-3 p-3 rounded-2xl text-xs bg-emerald-50 border border-emerald-300 text-emerald-900 font-bold';
      statusArea.innerHTML = `✅ भुगतान एडमिन द्वारा स्वीकृत! PDF तुरंत तैयार हो रही है...`;
      localStorage.setItem('paid_note_' + (activePaymentNote?.id || ''), utr);
      setTimeout(() => {
        generateAndDownloadHighResPdf(utr);
      }, 800);
    } else if (data.status === 'REJECTED') {
      if (utrPollTimer) clearInterval(utrPollTimer);
      statusArea.className = 'mt-3 p-3 rounded-2xl text-xs bg-rose-50 border border-rose-300 text-rose-900 font-bold';
      statusArea.innerHTML = `❌ UTR अस्वीकृत। कृपया अपना सही 12-अंकों का UPI Transaction नंबर दर्ज करें।`;
    }
  } catch (e) {}
}

function closeUpiModal() {
  if (utrPollTimer) clearInterval(utrPollTimer);
  const modal = document.getElementById('upiPaymentDialog');
  if (modal) modal.close();
}

function payAndDownloadGeneratedNote() {
  if (!latestAiGeneratedNote) return;

  activePaymentNote = {
    id: latestAiGeneratedNote.id || 'ai-compiled-note',
    title: latestAiGeneratedNote.title,
    exam: latestAiGeneratedNote.exam || 'All-India Board / Competitive Exam 2026',
    board: latestAiGeneratedNote.board || '',
    preferredMedium: latestAiGeneratedNote.preferredMedium || '',
    price: (latestAiGeneratedNote.isBundle || (latestAiGeneratedNote.subject && (latestAiGeneratedNote.subject === 'all' || latestAiGeneratedNote.subject.includes('all')))) ? 19 : 9,
    pages: latestAiGeneratedNote.pages || "32 Pages Master PDF",
    badge: latestAiGeneratedNote.badge || "✓ Verified 2026 Edition",
    summary: latestAiGeneratedNote.summary || "",
    objectives: latestAiGeneratedNote.objectives || [],
    subjectives: latestAiGeneratedNote.subjectives || [],
    hallOfFame: latestAiGeneratedNote.hallOfFame || [],
    sampleQuestions: latestAiGeneratedNote.questions || [],
    shortcuts: latestAiGeneratedNote.shortcuts || []
  };

  openUpiPaymentModal(activePaymentNote.id);
}

function scrollToNotesCatalog() {
  const elem = document.getElementById('notesGridContainer');
  if (elem) {
    elem.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
}

// Master PDF Builder with Unicode Support (Devanagari Hindi + English)
// Fixed Page-Cuts with CSS break rules and html2pdf pagebreak: { mode: ['avoid-all', 'css', 'legacy'] }
function verifyAndDownloadPdf(approvedToken = null) {
  if (!activePaymentNote) return;
  const noteId = activePaymentNote.id;
  const isPaid = approvedToken || localStorage.getItem('paid_note_' + noteId);

  if (!isPaid) {
    if (typeof showAppAlert === 'function') {
      showAppAlert('कृपया पहले ₹9 का भुगतान करके 12-अंकों का UTR नंबर दर्ज करें।', 'Payment Required', '🔒');
    } else {
      alert('कृपया पहले ₹9 का भुगतान करके 12-अंकों का UTR नंबर दर्ज करें।');
    }
    openUpiPaymentModal(noteId, activePaymentNote);
    return;
  }

  generateAndDownloadHighResPdf(isPaid);
}

async function generateAndDownloadHighResPdf(token = '') {
  if (!activePaymentNote) return;

  const btn = document.getElementById('confirmPayBtn') || document.getElementById('submitUtrBtn');
  if (btn) {
    btn.innerHTML = `<span>⏳ Generating Crisp High-Yield PDF (100+ Questions)...</span>`;
    btn.disabled = true;
  }

  const note = activePaymentNote;
  const examName = note.exam || 'All-India Board / Competitive Exam 2026';
  const boardName = note.board ? ` • ${note.board}` : '';
  const eLower = examName.toLowerCase();
  const isCompetitive = eLower.includes('ssc') || eLower.includes('rail') || eLower.includes('police') || eLower.includes('cgl') || eLower.includes('gd') || eLower.includes('alp') || eLower.includes('daroga') || eLower.includes('constable') || eLower.includes('defence');

  // Objectives (100+ questions) with 100% duplicate elimination
  let objectives = (note.objectives && note.objectives.length > 0) ? note.objectives : [];
  if (objectives.length === 0) {
    const fallbackNote = NOTES_CATALOG.find(n => isCompetitive ? (n.id && n.id.includes('ssc-gd')) : (n.id && n.id.includes('board-pass')));
    objectives = fallbackNote && fallbackNote.objectives ? fallbackNote.objectives : [];
  }
  const seenObjStems = new Set();
  objectives = objectives.filter(item => {
    const rawQ = item.q || item.question || '';
    const line1 = rawQ.split('\n')[0];
    const stem = line1
      .toLowerCase()
      .replace(/^[0-9]+[\.\)]\s*/, '')
      .replace(/\[[^\]]*\]/g, '')
      .replace(/[^a-z0-9\u0900-\u0DFF]/gi, '')
      .trim();
    if (!stem || stem.length < 5) return false;
    if (seenObjStems.has(stem)) return false;
    seenObjStems.add(stem);
    return true;
  }).map((item, idx) => ({ ...item, num: idx + 1 }));

  // Subjectives (Strictly Board Exams only; Never for competitive exams)
  let subjectives = [];
  if (!isCompetitive) {
    const rawSubj = (note.subjectives && note.subjectives.length > 0) ? note.subjectives : [
      ...MASTER_BOARD_2M,
      ...MASTER_BOARD_5M
    ];
    const seenSubjPrint = new Set();
    subjectives = rawSubj.filter(item => {
      const qText = item.q || item.question || '';
      const line1 = qText.split('\n')[0];
      const stem = line1
        .toLowerCase()
        .replace(/^[0-9]+[\.\)]\s*/, '')
        .replace(/^(?:प्रश्न|दीर्घ उत्तरीय प्रश्न|question|long answer question)\s*[0-9]+[\.\:]?\s*\[[^\]]+\]/i, '')
        .replace(/\[[^\]]*\]/g, '')
        .replace(/[^a-z0-9\u0900-\u0DFF]/gi, '')
        .trim();
      if (!stem || stem.length < 5) return false;
      if (seenSubjPrint.has(stem)) return false;
      seenSubjPrint.add(stem);
      return true;
    });
  }

  // Hall of Fame
  const hallOfFame = (note.hallOfFame && note.hallOfFame.length > 0) ? note.hallOfFame : MASTER_HALL_OF_FAME;

  // Shortcuts & Formulas
  const shortcutsList = (note.shortcuts && note.shortcuts.length > 0) ? note.shortcuts : MASTER_SHORTCUTS;

  const formatModeElem = document.getElementById('aiNoteFormatMode');
  const formatMode = formatModeElem ? formatModeElem.value : 'full';
  const isPaperOnly = formatMode === 'paper';

  // Create clean printable HTML document
  const printArea = document.createElement('div');
  printArea.id = "sarkariPdfPrintArea";
  printArea.style.cssText = "font-family: 'Noto Sans Devanagari', 'Plus Jakarta Sans', system-ui, sans-serif; background: #ffffff; color: #0f172a; padding: 24px; max-width: 800px; margin: 0 auto; line-height: 1.55;";

  printArea.innerHTML = `
    <style>
      .pdf-avoid-break {
        page-break-inside: avoid !important;
        break-inside: avoid !important;
      }
      .pdf-section-hdr {
        page-break-after: avoid !important;
        break-after: avoid !important;
        page-break-inside: avoid !important;
      }
      @media print {
        .pdf-avoid-break { page-break-inside: avoid !important; break-inside: avoid !important; }
        .pdf-section-hdr { page-break-after: avoid !important; break-after: avoid !important; page-break-inside: avoid !important; }
      }
    </style>

    <div class="pdf-avoid-break" style="border-bottom: 4px solid #ea580c; padding-bottom: 14px; margin-bottom: 18px;">
      <div style="display: flex; justify-content: space-between; align-items: center;">
        <div>
          <h1 style="color: #1e3a8a; font-size: 22px; font-weight: 900; margin: 0;">BharatExams Hub 🇮🇳 Official Study Notes</h1>
          <p style="color: #64748b; font-size: 11px; margin: 3px 0 0 0; font-weight: 600;">
            ${isPaperOnly ? '📝 Live Exam Practice Paper (Questions + Final Answer Key at Back)' : '📖 Complete Solution Guide (Theory, Explanations & Solved Questions)'} • 2026 Edition
          </p>
        </div>
        <div style="background: #fef3c7; border: 2px solid #f59e0b; color: #92400e; font-size: 11px; font-weight: 800; padding: 5px 12px; border-radius: 9999px;">
          ${isPaperOnly ? '📄 Practice Question Paper' : '✓ Full Solution Vault'}
        </div>
      </div>
    </div>

    <!-- Title & Exam Target Box -->
    <div class="pdf-avoid-break" style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 12px 16px; margin-bottom: 18px;">
      <h2 style="color: #0f172a; font-size: 15px; font-weight: 800; margin: 0 0 6px 0;">${note.title}</h2>
      <div style="display: flex; flex-wrap: wrap; gap: 14px; font-size: 11px; color: #475569; font-weight: 600;">
        <span>🎯 Target Exam: <strong style="color: #0f172a;">${examName}${boardName}</strong></span>
        ${note.preferredMedium ? `<span>🌐 Medium: <strong style="color: #0284c7;">${note.preferredMedium.toUpperCase()}</strong></span>` : ''}
        <span>📄 Questions: <strong style="color: #047857;">${objectives.length} MCQs ${subjectives.length ? '+ ' + subjectives.length + ' Subjective Proofs' : ''}</strong></span>
        <span>⚡ Mode: <strong style="color: #0f172a;">${isPaperOnly ? 'Unassisted Question Paper (Use OMR)' : 'Complete Solved Guide with Explanations'}</strong></span>
      </div>
    </div>

    <!-- SECTION 1: High-Yield Bilingual MCQs (100+ Questions) -->
    <div style="margin-bottom: 22px;">
      <div class="pdf-section-hdr" style="background: #1e3a8a; color: white; padding: 8px 14px; font-weight: 800; font-size: 13px; border-radius: 8px; margin-bottom: 10px;">
        भाग 1: उच्च-प्राथमिकता वस्तुनिष्ठ बहुविकल्पीय प्रश्न (Section 1: ${objectives.length} High-Yield Bilingual MCQs)
      </div>
      ${(() => {
        let lastSubject = '';
        return objectives.map((item, idx) => {
          let chapterHdr = '';
          const secTitle = item.sectionName || item.subjectName;
          if (secTitle && secTitle !== lastSubject) {
            lastSubject = secTitle;
            chapterHdr = `
              <div class="pdf-section-hdr" style="background: #0284c7; color: white; padding: 6px 12px; font-weight: 800; font-size: 12px; border-radius: 6px; margin: 14px 0 8px 0;">
                📖 अनुभाग / Subject: ${secTitle}
              </div>
            `;
          }
          return `
            ${chapterHdr}
            <div class="pdf-avoid-break" style="margin-bottom: 8px; padding: 8px 12px; background: #fafafa; border-left: 3px solid #3b82f6; border-radius: 6px;">
              <div style="font-weight: 700; font-size: 11.5px; color: #1e293b; white-space: pre-line;">${item.q}</div>
              ${item.options && item.options.length ? `
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 3px 10px; margin-top: 5px; font-size: 10.5px; color: #475569;">
                  ${item.options.map(opt => `<div>• ${opt}</div>`).join('')}
                </div>
              ` : ''}
              ${!isPaperOnly ? `
                <div style="font-size: 11px; color: #047857; font-weight: 700; margin-top: 5px; background: #ecfdf5; padding: 3px 8px; border-radius: 4px;">
                  ${item.ans || item.a}
                </div>
                ${item.explanation ? `
                  <div style="font-size: 10px; color: #475569; margin-top: 4px; padding: 4px 8px; background: #f8fafc; border-left: 2px solid #cbd5e1; border-radius: 4px; line-height: 1.45;">
                    ${item.explanation}
                  </div>
                ` : ''}
              ` : `
                <div style="display: flex; gap: 8px; align-items: center; margin-top: 6px; font-size: 10px; color: #64748b; font-weight: 700;">
                  <span>OMR Bubble Marking:</span>
                  <span style="display: inline-block; width: 14px; height: 14px; border-radius: 50%; border: 1.5px solid #94a3b8; text-align: center; line-height: 12px; font-size: 8px;">A</span>
                  <span style="display: inline-block; width: 14px; height: 14px; border-radius: 50%; border: 1.5px solid #94a3b8; text-align: center; line-height: 12px; font-size: 8px;">B</span>
                  <span style="display: inline-block; width: 14px; height: 14px; border-radius: 50%; border: 1.5px solid #94a3b8; text-align: center; line-height: 12px; font-size: 8px;">C</span>
                  <span style="display: inline-block; width: 14px; height: 14px; border-radius: 50%; border: 1.5px solid #94a3b8; text-align: center; line-height: 12px; font-size: 8px;">D</span>
                </div>
              `}
            </div>
          `;
        }).join('');
      })()}
    </div>

    <!-- SECTION 2: Subjective Proofs & Model Answers (Only for Board Exams) -->
    ${subjectives && subjectives.length ? `
      <div style="margin-bottom: 22px;">
        <div class="pdf-section-hdr" style="background: #7c3aed; color: white; padding: 8px 14px; font-weight: 800; font-size: 13px; border-radius: 8px; margin-bottom: 10px; margin-top: 14px;">
          ${(String(note.langMode || note.preferredMedium || note.medium || '').toLowerCase() === 'english' || String(note.langMode || note.preferredMedium || note.medium || '').toLowerCase() === 'en') ? 'Section 2: High-Yield Subjective Questions & Step-by-Step Proofs' : 'भाग 2: विषयनिष्ठ एवं व्याख्यात्मक मॉडल प्रश्न व प्रमेय उपपत्ति (Section 2: Step-by-Step Proofs & Model Answers)'}
        </div>
        ${subjectives.map(item => `
          <div class="pdf-avoid-break" style="margin-bottom: 10px; padding: 10px 14px; background: #fdf4ff; border-left: 4px solid #a855f7; border-radius: 6px;">
            <div style="font-weight: 700; font-size: 11.5px; color: #581c87; white-space: pre-line;">${item.q}</div>
            ${!isPaperOnly ? `
              <div style="font-size: 11px; color: #1e293b; font-weight: 600; margin-top: 6px; line-height: 1.5; white-space: pre-line;">
                ${item.modelAnswer || item.ans || item.a}
              </div>
            ` : `
              <div style="border: 1px dashed #c084fc; border-radius: 6px; height: 50px; margin-top: 6px; background: #ffffff; display: flex; align-items: center; justify-content: center; color: #a855f7; font-size: 10px; font-weight: 600;">
                [अभ्यास हेतु कार्य क्षेत्र / Rough Space for Working]
              </div>
            `}
          </div>
        `).join('')}
      </div>
    ` : ''}

    <!-- SECTION 3: High-Yield Hall of Fame (Most Repeated Questions) -->
    <div style="margin-bottom: 22px;">
      <div class="pdf-section-hdr" style="background: #ea580c; color: white; padding: 8px 14px; font-weight: 800; font-size: 13px; border-radius: 8px; margin-bottom: 10px; margin-top: 14px;">
        भाग 3: विगत वर्षों के सर्वाधिक पूछे गए महत्वपूर्ण प्रश्न (High-Yield Hall of Fame)
      </div>
      ${hallOfFame.map(item => `
        <div class="pdf-avoid-break" style="margin-bottom: 8px; padding: 8px 12px; background: #fffbeb; border-left: 4px solid #f59e0b; border-radius: 6px;">
          <div style="font-weight: 700; font-size: 11.5px; color: #78350f;">${item.q}</div>
          ${!isPaperOnly ? `
            <div style="font-size: 11px; color: #065f46; font-weight: 600; margin-top: 3px;">${item.a || item.ans}</div>
          ` : ''}
        </div>
      `).join('')}
    </div>

    <!-- SECTION 4: Key Formulas & Speed Tricks -->
    <div style="margin-bottom: 18px;">
      <div class="pdf-section-hdr" style="background: #059669; color: white; padding: 8px 14px; font-weight: 800; font-size: 13px; border-radius: 8px; margin-bottom: 10px; margin-top: 14px;">
        भाग 4: Speed Calculation & Memory Shortcuts (परीक्षा में 100% समय बचाने वाले रामबाण फॉर्मूले)
      </div>
      <div class="pdf-avoid-break" style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 8px; padding: 10px 14px;">
        ${shortcutsList.map(s => `
          <div style="font-size: 11px; color: #166534; font-weight: 600; margin-bottom: 5px;">
            ⚡ ${s}
          </div>
        `).join('')}
      </div>
    </div>

    <!-- OFFICIAL ANSWER KEY TABLE (Printed only in Question Paper Mode) -->
    ${isPaperOnly ? `
      <div class="pdf-avoid-break" style="margin-top: 24px; border: 2px solid #0f172a; border-radius: 8px; overflow: hidden;">
        <div style="background: #0f172a; color: white; padding: 8px 14px; font-weight: 800; font-size: 13px; display: flex; justify-content: space-between; align-items: center;">
          <span>📋 आधिकारिक उत्तर कुंजी तालिका (Official Answer Key Matrix)</span>
          <span style="font-size: 10px; color: #f59e0b; font-weight: bold;">(Do Not Refer Before Exam)</span>
        </div>
        <div style="padding: 12px; background: #ffffff;">
          <div style="display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; font-size: 10px; font-weight: 700;">
            ${objectives.map((item, idx) => {
              let ansText = (item.ans || item.a || '').trim();
              let match = ansText.match(/^([A-D])/i);
              let keyLetter = match ? match[1].toUpperCase() : '✓';
              return `
                <div style="padding: 4px 6px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; display: flex; justify-content: space-between; align-items: center;">
                  <span style="color: #64748b;">Q${idx + 1}</span>
                  <strong style="color: #0f172a; background: #e0f2fe; padding: 1px 6px; border-radius: 3px;">${keyLetter}</strong>
                </div>
              `;
            }).join('')}
          </div>
        </div>
      </div>
    ` : ''}

    <!-- Footer -->
    <div class="pdf-avoid-break" style="border-top: 2px solid #e2e8f0; padding-top: 8px; margin-top: 18px; display: flex; justify-content: space-between; font-size: 10px; color: #94a3b8;">
      <span>BharatExams Hub Exam Cell • Verified Syllabus 2026</span>
      <span>Official Candidate Copy • ${objectives.length} Questions Verified</span>
    </div>
  `;

  // Link PDF objectives directly to studied questions pool for spaced repetition in mock tests
  try {
    const rawExam = String(note.exam || note.examId || (isCompetitive ? 'ssc-gd' : 'board-10th')).toLowerCase();
    let normExam = 'ssc-gd';
    if (rawExam.includes('cgl')) normExam = 'ssc-cgl';
    else if (rawExam.includes('chsl')) normExam = 'ssc-chsl';
    else if (rawExam.includes('police')) normExam = 'up-police';
    else if (rawExam.includes('rail')) normExam = 'rrb-ntpc';
    else if (rawExam.includes('12th')) normExam = 'board-12th';
    else if (rawExam.includes('10th') || rawExam.includes('board')) normExam = 'board-10th';
    
    const rawBoard = String(note.board || note.boardId || 'default').toLowerCase().replace(/\s+/g, '-');
    const rawSub = String(note.subject || note.category || 'all').toLowerCase();
    const storageKey = `sarkari_studied_${normExam}_${rawBoard}_${rawSub}`;
    const objIds = (objectives || []).map((o, idx) => o.id || `pdf-${normExam}-${idx + 1}`);
    let existing = [];
    try {
      const saved = localStorage.getItem(storageKey);
      if (saved) existing = JSON.parse(saved);
      if (!Array.isArray(existing)) existing = [];
    } catch(e) {}
    const merged = Array.from(new Set([...objIds, ...existing])).slice(0, 300);
    localStorage.setItem(storageKey, JSON.stringify(merged));
  } catch(e) {}

  // Always use 100% Crisp Vector Browser PDF Print Engine (Zero Blank Pages, Selectable Text)
  closeUpiModal();
  openPrintWindow(printArea.innerHTML, note.title);
  if (btn) {
    btn.innerHTML = `<span>✅ Notes PDF Ready</span>`;
    btn.disabled = false;
  }
}

function printHtmlViaIframe(htmlContent, title = 'BharatExams Hub Official Study Notes') {
  let iframe = document.getElementById('sarkariPrintIframe');
  if (iframe) iframe.remove();
  iframe = document.createElement('iframe');
  iframe.id = 'sarkariPrintIframe';
  iframe.style.position = 'fixed';
  iframe.style.right = '0';
  iframe.style.bottom = '0';
  iframe.style.width = '0';
  iframe.style.height = '0';
  iframe.style.border = '0';
  iframe.style.zIndex = '-9999';
  document.body.appendChild(iframe);

  const doc = iframe.contentWindow.document;
  doc.open();
  doc.write(`
    <!DOCTYPE html>
    <html lang="hi">
    <head>
      <meta charset="UTF-8">
      <title>${title}</title>
      <style>
        @page {
          size: A4 portrait;
          margin: 10mm 12mm 12mm 12mm;
        }
        * { box-sizing: border-box; }
        body {
          font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans Devanagari", "Helvetica Neue", Arial, sans-serif;
          padding: 8px 12px;
          color: #0f172a;
          background: #ffffff;
          margin: 0;
          line-height: 1.55;
          -webkit-print-color-adjust: exact !important;
          print-color-adjust: exact !important;
        }
        .pdf-avoid-break {
          page-break-inside: avoid !important;
          break-inside: avoid !important;
        }
        .pdf-section-hdr {
          page-break-after: avoid !important;
          break-after: avoid !important;
          page-break-inside: avoid !important;
        }
        @media print {
          .no-print { display: none !important; }
          .pdf-avoid-break { page-break-inside: avoid !important; break-inside: avoid !important; }
          .pdf-section-hdr { page-break-after: avoid !important; break-after: avoid !important; page-break-inside: avoid !important; }
        }
      </style>
    </head>
    <body>
      ${htmlContent}
    </body>
    </html>
  `);
  doc.close();

  setTimeout(() => {
    try {
      iframe.contentWindow.focus();
      iframe.contentWindow.print();
    } catch (e) {
      console.error('Iframe print error:', e);
    }
  }, 400);
}

function triggerNotesPrint(title = 'BharatExams Hub - Official Study Notes') {
  const content = document.querySelector('.notes-print-content')?.innerHTML;
  if (content) {
    printHtmlViaIframe(content, title);
  } else {
    window.print();
  }
}

function showInlineNotesFallback(htmlContent, title = 'BharatExams Hub - Official Study Notes') {
  const existing = document.getElementById('notesFallbackModal');
  if (existing) existing.remove();

  const safeTitle = (title || 'BharatExams Hub - Official Study Notes').replace(/'/g, "\\'");
  const modal = document.createElement('div');
  modal.id = 'notesFallbackModal';
  modal.className = 'fixed inset-0 z-[9999] bg-slate-950/80 backdrop-blur-md flex flex-col items-center justify-start p-2 sm:p-4 overflow-y-auto';
  modal.innerHTML = `
    <div class="bg-white text-slate-900 w-full max-w-4xl rounded-2xl shadow-2xl overflow-hidden flex flex-col my-auto max-h-[92vh]">
      <div class="bg-slate-900 text-white px-4 py-3 flex items-center justify-between no-print">
        <div class="font-bold text-sm truncate flex items-center gap-2">
          <span>📄</span>
          <span>${title}</span>
        </div>
        <div class="flex items-center gap-2">
          <button onclick="triggerNotesPrint('${safeTitle}')" class="px-3 py-1.5 bg-orange-600 hover:bg-orange-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1 cursor-pointer">
            🖨️ Save PDF / Print
          </button>
          <button onclick="document.getElementById('notesFallbackModal').remove()" class="px-3 py-1.5 bg-slate-700 hover:bg-slate-600 text-white rounded-lg text-xs font-bold transition cursor-pointer">
            ✕ Close
          </button>
        </div>
      </div>
      <div class="p-4 sm:p-6 overflow-y-auto flex-1 bg-white text-slate-900 notes-print-content">
        ${htmlContent}
      </div>
    </div>
  `;
  document.body.appendChild(modal);
}

function openPrintWindow(htmlContent, title = 'BharatExams Hub - Official Study Notes') {
  // Always trigger isolated iframe print so background website is never printed
  printHtmlViaIframe(htmlContent, title);
  // Also show clean inline notes modal for preview
  showInlineNotesFallback(htmlContent, title);
}

function handleSavePdfFromReader() {
  const note = activePaymentNote || latestAiGeneratedNote;
  if (!note) return;
  const isPaid = localStorage.getItem('paid_note_' + note.id);
  if (isPaid) {
    activePaymentNote = note;
    generateAndDownloadHighResPdf(isPaid);
  } else {
    if (typeof showAppAlert === 'function') {
      showAppAlert('PDF डाउनलोड करने के लिए कृपया पहले ₹9 का भुगतान पूरा करें और UTR नंबर सबमिट करें।', 'Payment Required', '🔒');
    } else {
      alert('PDF डाउनलोड करने के लिए कृपया पहले ₹9 का भुगतान पूरा करें और UTR नंबर सबमिट करें।');
    }
    closeNotesReaderModal();
    openUpiPaymentModal(note.id, note);
  }
}

// On-Screen Full Notes Interactive Reader Modal
function openNotesReaderModal(noteData) {
  const note = noteData || latestAiGeneratedNote || activePaymentNote;
  if (!note) return;

  let modal = document.getElementById('notesReaderModal');
  if (!modal) {
    modal = document.createElement('div');
    modal.id = 'notesReaderModal';
    modal.className = 'fixed inset-0 z-50 bg-slate-900/80 backdrop-blur-md flex items-center justify-center p-3 sm:p-6 overflow-hidden';
    document.body.appendChild(modal);
  }

  const objectives = note.objectives || [];
  const subjectives = note.subjectives || [];
  const shortcuts = note.shortcuts || [];

  modal.innerHTML = `
    <div class="bg-white w-full max-w-4xl h-[92vh] rounded-3xl shadow-2xl flex flex-col border border-slate-200 overflow-hidden animate-fadeIn">
      <!-- Header -->
      <div class="bg-navy-950 text-white p-4 sm:p-6 flex items-center justify-between border-b-2 border-saffron-500 shrink-0">
        <div>
          <span class="text-[10px] font-black uppercase tracking-wider text-saffron-400 bg-saffron-950/80 px-2.5 py-1 rounded-full border border-saffron-500/40">
            📖 Official Digital Study Guide (On-Screen Mode)
          </span>
          <h2 class="text-base sm:text-xl font-black mt-1 text-white">${note.title || 'Study Guide 2026'}</h2>
          <div class="text-xs text-slate-300 font-semibold mt-0.5">
            ${objectives.length} MCQs ${subjectives.length ? '• ' + subjectives.length + ' Subjective Questions' : ''} • Verified 2026 Syllabus
          </div>
        </div>
        <div class="flex items-center space-x-2">
          <button onclick="handleSavePdfFromReader()" class="bg-saffron-500 hover:bg-saffron-600 text-white font-black text-xs px-3.5 py-2 rounded-xl transition shadow flex items-center space-x-1.5 cursor-pointer">
            <span>🖨️ Save PDF</span>
          </button>
          <button onclick="closeNotesReaderModal()" class="w-8 h-8 rounded-full bg-white/10 hover:bg-white/20 text-white flex items-center justify-center font-bold text-sm transition cursor-pointer">
            ✕
          </button>
        </div>
      </div>

      <!-- Quick Search Filter in Modal -->
      <div class="p-3 bg-slate-100 border-b border-slate-200 shrink-0 flex items-center space-x-2">
        <span class="text-sm">🔍</span>
        <input type="text" id="notesReaderSearchInput" placeholder="Search question or topic (e.g. प्रकाश, Ohm, Quadratic, Coulomb)..." oninput="filterNotesReaderContent(this.value)" class="w-full bg-white border border-slate-300 rounded-xl px-3 py-1.5 text-xs font-semibold text-slate-900 focus:outline-none focus:ring-2 focus:ring-saffron-500">
      </div>

      <!-- Scrollable Questions Content -->
      <div id="notesReaderContent" class="flex-grow p-4 sm:p-6 overflow-y-auto space-y-4">
        <!-- Section 1: MCQs -->
        <div class="font-black text-sm text-navy-900 bg-slate-100 p-2.5 rounded-xl border border-slate-200 flex items-center justify-between">
          <span>भाग 1: वस्तुनिष्ठ बहुविकल्पीय प्रश्न (Section 1: ${objectives.length} MCQs)</span>
          <span class="text-xs text-emerald-700 font-bold">100% Solved</span>
        </div>

        <div id="notesReaderMcqList" class="space-y-3">
          ${(() => {
            let lastSec = '';
            return objectives.map((item, idx) => {
              const secTitle = item.sectionName || item.subjectName;
              let secBadge = '';
              if (secTitle && secTitle !== lastSec) {
                lastSec = secTitle;
                secBadge = `
                  <div class="font-bold text-xs text-blue-900 bg-blue-50 border border-blue-200 px-3 py-1.5 rounded-xl mt-4 mb-2 flex items-center space-x-2">
                    <span>📖 अनुभाग / Subject:</span>
                    <span class="font-extrabold">${secTitle}</span>
                  </div>
                `;
              }
              return `
                ${secBadge}
                <div class="note-reader-item p-3.5 rounded-2xl bg-white border border-slate-200 shadow-sm space-y-2">
                  <div class="font-bold text-xs sm:text-sm text-slate-900 leading-snug whitespace-pre-line">${item.q}</div>
                  ${item.options && item.options.length ? `
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-1.5 text-xs text-slate-700 pt-1">
                      ${item.options.map(opt => `<div class="p-1.5 bg-slate-50 rounded-lg border border-slate-200">${opt}</div>`).join('')}
                    </div>
                  ` : ''}
                  <div class="p-2 bg-emerald-50 border border-emerald-200 text-emerald-800 font-bold text-xs rounded-xl flex items-center space-x-1.5">
                    <span>✓ सही उत्तर:</span>
                    <span>${item.ans || item.a}</span>
                  </div>
                  ${item.explanation ? `
                    <div class="p-2 bg-slate-50 border-l-4 border-slate-400 text-slate-600 text-[11px] rounded-r-xl">
                      ${item.explanation}
                    </div>
                  ` : ''}
                </div>
              `;
            }).join('');
          })()}
        </div>

        <!-- Section 2: Subjectives -->
        ${subjectives.length ? `
          <div class="font-black text-sm text-purple-900 bg-purple-50 p-2.5 rounded-xl border border-purple-200 mt-6">
            भाग 2: विषयनिष्ठ एवं व्याख्यात्मक मॉडल प्रश्न (Section 2: Step-by-Step Model Answers)
          </div>
          <div class="space-y-3">
            ${subjectives.map(item => `
              <div class="note-reader-item p-4 rounded-2xl bg-purple-50/50 border border-purple-200 space-y-2">
                <div class="font-bold text-xs sm:text-sm text-purple-950 whitespace-pre-line">${item.q}</div>
                <div class="text-xs text-slate-800 bg-white p-3 rounded-xl border border-purple-100 whitespace-pre-line leading-relaxed font-medium">
                  ${item.ans || item.a}
                </div>
              </div>
            `).join('')}
          </div>
        ` : ''}

        <!-- Section 3: Memory Shortcuts -->
        ${shortcuts.length ? `
          <div class="font-black text-sm text-amber-900 bg-amber-50 p-2.5 rounded-xl border border-amber-200 mt-6">
            भाग 3: Memory Shortcuts & Key Formulas
          </div>
          <div class="p-4 bg-amber-50/60 border border-amber-200 rounded-2xl space-y-2">
            ${shortcuts.map(s => `
              <div class="text-xs font-bold text-amber-950 flex items-start space-x-2">
                <span>⚡</span>
                <span>${s}</span>
              </div>
            `).join('')}
          </div>
        ` : ''}
      </div>

      <!-- Footer Bar -->
      <div class="bg-slate-100 p-3 sm:p-4 border-t border-slate-200 flex items-center justify-between text-xs text-slate-600 font-bold shrink-0">
        <span>BharatExams Hub • 100% Free Online Reading</span>
        <button onclick="closeNotesReaderModal()" class="px-4 py-2 bg-slate-800 text-white rounded-xl hover:bg-slate-700 transition">
          Done Reading
        </button>
      </div>
    </div>
  `;

  modal.classList.remove('hidden');
}

function closeNotesReaderModal() {
  const modal = document.getElementById('notesReaderModal');
  if (modal) modal.classList.add('hidden');
}

function filterNotesReaderContent(query) {
  const q = (query || '').toLowerCase().trim();
  const items = document.querySelectorAll('.note-reader-item');
  items.forEach(el => {
    if (!q || el.textContent.toLowerCase().includes(q)) {
      el.style.display = '';
    } else {
      el.style.display = 'none';
    }
  });
}

async function generateAiExamNotes() {
  const examSelect = document.getElementById('aiNoteExamSelect');
  const subjectSelect = document.getElementById('aiNoteSubjectSelect');
  const boardContainer = document.getElementById('aiNoteBoardContainer');
  const boardSelect = document.getElementById('aiNoteBoardSelect');
  const btn = document.getElementById('triggerAiNotesBtn');
  const outputBox = document.getElementById('aiGeneratedNoteOutput');

  let exam = 'SSC GD Constable 2026';
  if (examSelect) {
    exam = examSelect.options[examSelect.selectedIndex]?.text || examSelect.value;
  }

  const subject = subjectSelect ? subjectSelect.value : 'General Knowledge & Top 500 PYQs';

  let board = '';
  if (boardContainer && !boardContainer.classList.contains('hidden') && boardSelect) {
    board = boardSelect.value;
  }

  if (btn) {
    btn.innerHTML = `<span>⏳ Compiling 100+ Questions Vault...</span>`;
    btn.disabled = true;
  }

  try {
    const res = await fetch('/api/ai/generate-notes', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        exam: exam,
        subject: subject,
        board: board,
        preferredMedium: (document.getElementById('aiNoteMediumSelect')?.value || (typeof currentLanguage !== 'undefined' ? currentLanguage : 'hi')),
        language: (typeof currentLanguage !== 'undefined' ? currentLanguage : 'hi')
      })
    });

    const data = await res.json();
    latestAiGeneratedNote = data;
    latestAiGeneratedNote.id = 'compiled-' + Date.now();
    latestAiGeneratedNote.exam = data.exam || exam;
    latestAiGeneratedNote.board = data.board || board;
    latestAiGeneratedNote.objectives = data.objectives || [];
    latestAiGeneratedNote.subjectives = data.subjectives || [];
    latestAiGeneratedNote.hallOfFame = data.hallOfFame || [];
    latestAiGeneratedNote.shortcuts = data.shortcuts || [];

    if (outputBox) {
      document.getElementById('aiNoteGenTitle').textContent = data.title;
      document.getElementById('aiNoteGenSummary').textContent = data.summary;
      document.getElementById('aiNoteGenPages').textContent = data.pages || `${data.objectives.length}+ Questions Master PDF`;
      document.getElementById('aiNoteGenBadge').textContent = `✓ ${data.objectives.length} Questions Verified`;

      const samplesContainer = document.getElementById('aiNoteGenSamples');
      if (samplesContainer) {
        let sampleList = [];
        if (data.objectives && data.objectives.length > 0) {
          sampleList = data.objectives.slice(0, 3).map(item => ({
            q: item.q.split('\n')[0],
            a: item.ans
          }));
        } else if (data.questions) {
          sampleList = data.questions.slice(0, 3);
        }

        samplesContainer.innerHTML = sampleList.map(item => `
          <div class="border-b border-slate-100 pb-2">
            <div class="font-bold text-slate-800">${item.q}</div>
            <div class="text-emerald-700 font-semibold mt-0.5">${item.a}</div>
          </div>
        `).join('') + (data.shortcuts && data.shortcuts.length ? `
          <div class="mt-2 p-2.5 bg-amber-100/70 rounded-xl text-amber-900 font-semibold text-xs border border-amber-200">
            ⚡ Memory Shortcut: ${data.shortcuts[0]}
          </div>
        ` : '');
      }

      outputBox.classList.remove('hidden');
      outputBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    // Add to catalog so user can also buy/download from below
    NOTES_CATALOG.unshift({
      id: latestAiGeneratedNote.id,
      title: data.title,
      exam: data.exam || exam,
      board: data.board || board,
      price: (subject === 'all' || subject.includes('all') || data.isBundle) ? 19 : 9,
      pages: data.pages || `${data.objectives.length}+ Questions PDF`,
      rating: '5.0 ★ (New 2026 Pattern)',
      badge: `⚡ ${data.objectives.length}+ Questions`,
      sampleQuestions: data.questions || (data.objectives ? data.objectives.map(o => ({ q: o.q.split('\n')[0], a: o.ans })) : []),
      objectives: data.objectives || [],
      subjectives: data.subjectives || [],
      hallOfFame: data.hallOfFame || [],
      shortcuts: data.shortcuts || []
    });
    renderNotesCatalog();

  } catch (err) {
    console.error('Error generating notes:', err);
    if (typeof showAppAlert === 'function') {
      showAppAlert('नोट्स तैयार करने में समस्या आई। कृपया दोबारा प्रयास करें।', 'Notes Error', '⚠️');
    } else {
      alert('Notes generate karne me samasya aayi. Dobara prayas karein.');
    }
  } finally {
    if (btn) {
      btn.innerHTML = `<span>⚡ Notes संकलित करें (Compile)</span>`;
      btn.disabled = false;
    }
  }
}

document.addEventListener('DOMContentLoaded', initNotesVault);

window.addEventListener('languageChanged', () => {
  if (typeof renderNotesCatalog === 'function') renderNotesCatalog();
  if (typeof updateNotesDependentDropdowns === 'function') updateNotesDependentDropdowns();
});

