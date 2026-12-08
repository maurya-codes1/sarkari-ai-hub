// public/js/current-affairs.js
// Daily Current Affairs & Static GK Booster (2025-2026 High-Yield Edition)
// Tailored for SSC CGL/CHSL/GD, RRB NTPC/ALP/Group D, UP/Bihar Police & Defence Exams

const CURRENT_AFFAIRS_QUIZ_DATA = [];
const MONTHLY_CAPSULE_DATA = [];

let caCurrentQuestionIndex = 0;
let caUserAnswers = {}; // { questionId: selectedOptionIndex }


// Universal Multilingual Support & Strict Bilingual Rule for Current Affairs & Monthly Capsule
const CA_MULTILINGUAL_MAP = {};

function getActiveLanguage() {
  if (typeof getCurrentLanguage === 'function') return getCurrentLanguage();
  return localStorage.getItem('sarkari_lang') || 'hi';
}

// Deterministic Daily Rotation of Current Affairs
function getTodayCAQuestions() {
  const now = new Date();
  const utc = now.getTime() + (now.getTimezoneOffset() * 60000);
  const istDate = new Date(utc + (3600000 * 5.5));
  const startOfYear = new Date(istDate.getFullYear(), 0, 1);
  const dayOfYear = Math.floor((istDate - startOfYear) / (24 * 60 * 60 * 1000));
  
  // Rotate starting question index deterministically per day
  if (!CURRENT_AFFAIRS_QUIZ_DATA.length) return [];
  const offset = dayOfYear % CURRENT_AFFAIRS_QUIZ_DATA.length;
  const reordered = [];
  for (let i = 0; i < CURRENT_AFFAIRS_QUIZ_DATA.length; i++) {
    const idx = (i + offset) % CURRENT_AFFAIRS_QUIZ_DATA.length;
    reordered.push(CURRENT_AFFAIRS_QUIZ_DATA[idx]);
  }
  return reordered;
}

function renderCAQuiz() {
  const container = document.getElementById('caQuizCardContainer');
  const progressText = document.getElementById('caQuizProgressText');
  const progressBar = document.getElementById('caQuizProgressBar');
  if (!container) return;

  const activeList = getTodayCAQuestions();
  const total = activeList.length;
  if (!total) { container.innerHTML = '<div class="p-6 text-center text-sm font-bold text-slate-500 dark:text-slate-400">No Current Affairs questions loaded yet.</div>'; if (progressText) progressText.innerText = '0 / 0'; if (progressBar) progressBar.style.width = '0%'; return; }
  const currentQ = activeList[caCurrentQuestionIndex];
  const userAns = caUserAnswers[currentQ.id];
  const isAnswered = userAns !== undefined;

  const lang = getActiveLanguage();
  const isEnglish = (lang === 'en');
  const multi = CA_MULTILINGUAL_MAP[currentQ.id] && CA_MULTILINGUAL_MAP[currentQ.id][lang];

  // Strict Bilingual Rule:
  // - If English: Primary = English, Secondary = Hindi with [🇮🇳 HINDI] badge
  // - If Regional (e.g. Tamil): Primary = Regional Language, Secondary = English with [🌐 ENGLISH] badge
  let displayPrimaryQ, displaySecondaryQ, secondaryBadge;
  if (isEnglish) {
    displayPrimaryQ = currentQ.qEn;
    displaySecondaryQ = currentQ.qHi;
    secondaryBadge = '🇮🇳 HINDI';
  } else {
    displayPrimaryQ = multi ? multi.q : (lang === 'hi' ? currentQ.qHi : (currentQ['q_' + lang] || currentQ.qHi));
    displaySecondaryQ = currentQ.qEn;
    secondaryBadge = '🌐 ENGLISH';
  }

  if (progressText) {
    progressText.innerText = `${isEnglish ? 'Question' : (lang === 'ta' ? 'வினா' : (lang === 'te' ? 'ప్రశ్న' : 'प्रश्न'))} ${caCurrentQuestionIndex + 1} / ${total}`;
  }
  if (progressBar) {
    const pct = Math.round(((caCurrentQuestionIndex + 1) / total) * 100);
    progressBar.style.width = `${pct}%`;
  }

  let optionsHtml = '';
  currentQ.options.forEach((opt, idx) => {
    const isSelected = userAns === idx;
    const isCorrect = opt.correct;
    
    // Format Option according to rule:
    // If English: English / Hindi
    // If Regional: Regional / English
    let optDisplay = '';
    const cleanEn = opt.text.split('(')[0].trim();
    const cleanHi = opt.text.includes('(') ? opt.text.slice(opt.text.indexOf('(') + 1).replace(')', '').trim() : opt.text;
    
    if (isEnglish) {
      optDisplay = cleanEn + (cleanHi ? ` / ${cleanHi}` : '');
    } else {
      let regOpt = (multi && multi.opts && multi.opts[idx]) ? multi.opts[idx] : cleanHi;
      optDisplay = `${regOpt} / ${cleanEn}`;
    }

    let btnClass = "border-slate-200 hover:border-indigo-400 hover:bg-indigo-50/50 text-slate-800";
    let icon = String.fromCharCode(65 + idx);

    if (isAnswered) {
      if (isCorrect) {
        btnClass = "border-emerald-500 bg-emerald-50 text-emerald-900 font-bold";
        icon = "✓";
      } else if (isSelected && !isCorrect) {
        btnClass = "border-rose-500 bg-rose-50 text-rose-900 font-bold";
        icon = "✕";
      } else {
        btnClass = "border-slate-100 opacity-60 text-slate-400";
      }
    }

    optionsHtml += `
      <button type="button" 
              onclick="handleCAAnswerSelection(${currentQ.id}, ${idx})"
              ${isAnswered ? 'disabled' : ''}
              class="w-full text-left p-3.5 sm:p-4 rounded-2xl border-2 transition-all flex items-center justify-between text-xs sm:text-sm font-semibold ${btnClass}">
        <div class="flex items-center space-x-3">
          <span class="w-6 h-6 rounded-lg bg-slate-100 flex items-center justify-center text-xs font-bold shrink-0">
            ${icon}
          </span>
          <span>${optDisplay}</span>
        </div>
      </button>
    `;
  });

  let explanationHtml = '';
  if (isAnswered) {
    const isUserCorrect = currentQ.options[userAns]?.correct;
    const expText = isEnglish ? currentQ.explanationEn : (multi ? multi.exp : currentQ.explanationHi);
    const expSecondary = isEnglish ? currentQ.explanationHi : currentQ.explanationEn;

    explanationHtml = `
      <div class="mt-4 p-4 rounded-2xl ${isUserCorrect ? 'bg-emerald-50 border border-emerald-200' : 'bg-rose-50 border border-rose-200'} space-y-2 animate-fadeIn">
        <div class="flex items-center gap-2">
          <span class="text-base">${isUserCorrect ? '🎉' : '💡'}</span>
          <span class="text-xs font-bold ${isUserCorrect ? 'text-emerald-800' : 'text-rose-800'}">
            ${isUserCorrect ? (isEnglish ? 'Correct Answer!' : 'सही उत्तर!') : (isEnglish ? 'Answer Explanation:' : 'सही उत्तर की व्याख्या:')}
          </span>
        </div>
        <p class="text-xs text-slate-700 leading-relaxed font-medium">
          ${expText}
        </p>
        <p class="text-[11px] text-slate-500 italic border-t border-slate-200/60 pt-1.5">
          <span class="font-bold uppercase tracking-wider text-[10px] text-blue-600 mr-1">${secondaryBadge}:</span>${expSecondary}
        </p>
      </div>
    `;
  }

  container.innerHTML = `
    <div class="space-y-4">
      <div class="flex items-center justify-between">
        <span class="px-2.5 py-1 rounded-full text-[11px] font-bold bg-indigo-100 text-indigo-800 uppercase tracking-wide">
          ${currentQ.category}
        </span>
        <span class="text-xs text-slate-400 font-mono">QID: #CA-2026-${currentQ.id}</span>
      </div>

      <!-- Question Text (Strict Bilingual Formatting) -->
      <div class="p-4 rounded-2xl bg-amber-50/80 dark:bg-slate-800 border-2 border-amber-300 dark:border-slate-700 space-y-2">
        <h3 class="text-base sm:text-lg font-black text-slate-900 dark:text-white leading-snug">
          ${displayPrimaryQ}
        </h3>
        <div class="p-2.5 rounded-xl bg-blue-50/95 dark:bg-slate-950 border border-blue-200 dark:border-cyan-800 text-xs text-blue-950 dark:text-cyan-200 font-medium leading-relaxed">
          <span class="text-[10px] font-black uppercase text-blue-700 dark:text-cyan-400 mr-1.5 bg-blue-200/70 dark:bg-cyan-950 px-1.5 py-0.5 rounded">${secondaryBadge}</span>
          ${displaySecondaryQ}
        </div>
      </div>

      <!-- Options -->
      <div class="space-y-2.5 pt-2">
        ${optionsHtml}
      </div>

      <!-- Explanation Box -->
      ${explanationHtml}

      <!-- Navigation Footer -->
      <div class="pt-4 border-t border-slate-100 flex items-center justify-between gap-2">
        <button type="button" 
                onclick="navigateCAQuestion(-1)"
                ${caCurrentQuestionIndex === 0 ? 'disabled' : ''}
                class="px-4 py-2 rounded-xl border border-slate-300 text-xs font-semibold text-slate-700 hover:bg-slate-100 disabled:opacity-40 disabled:cursor-not-allowed">
          ← ${isEnglish ? 'Previous' : 'पिछला (Prev)'}
        </button>

        ${caCurrentQuestionIndex < total - 1 ? `
          <button type="button" 
                  onclick="navigateCAQuestion(1)"
                  class="px-5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-semibold shadow-xs">
            ${isEnglish ? 'Next →' : 'अगला (Next) →'}
          </button>
        ` : `
          <button type="button" 
                  onclick="finishCAQuiz()"
                  class="px-5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold shadow-md">
            ${isEnglish ? 'View Scorecard 🎯' : 'स्कोर देखें (View Score) 🎯'}
          </button>
        `}
      </div>
    </div>
  `;
}

function handleCAAnswerSelection(questionId, selectedIdx) {
  if (caUserAnswers[questionId] !== undefined) return;
  caUserAnswers[questionId] = selectedIdx;
  renderCAQuiz();
}

function navigateCAQuestion(delta) {
  const total = CURRENT_AFFAIRS_QUIZ_DATA.length;
  const newIndex = caCurrentQuestionIndex + delta;
  if (newIndex >= 0 && newIndex < total) {
    caCurrentQuestionIndex = newIndex;
    renderCAQuiz();
  }
}

function finishCAQuiz() {
  const container = document.getElementById('caQuizCardContainer');
  if (!container) return;

  let correctCount = 0;
  let wrongCount = 0;
  let unattempted = 0;

  CURRENT_AFFAIRS_QUIZ_DATA.forEach(q => {
    const userAns = caUserAnswers[q.id];
    if (userAns === undefined) {
      unattempted++;
    } else if (q.options[userAns]?.correct) {
      correctCount++;
    } else {
      wrongCount++;
    }
  });

  const total = CURRENT_AFFAIRS_QUIZ_DATA.length;
  const accuracy = Math.round((correctCount / total) * 100);

  let badge = "उत्कृष्ट तैयारी (Outstanding)";
  let badgeColor = "bg-emerald-100 text-emerald-800 border-emerald-300";
  if (accuracy < 50) {
    badge = "रिवीजन की सख्त जरूरत (Needs Revision)";
    badgeColor = "bg-rose-100 text-rose-800 border-rose-300";
  } else if (accuracy < 80) {
    badge = "अच्छा प्रयास, निरंतर अभ्यास करें (Good Effort)";
    badgeColor = "bg-amber-100 text-amber-800 border-amber-300";
  }

  container.innerHTML = `
    <div class="text-center py-6 px-4 space-y-6">
      <div class="inline-flex items-center justify-center w-20 h-20 rounded-full bg-indigo-50 border-4 border-indigo-200 text-3xl shadow-inner animate-bounce">
        🎯
      </div>
      <div>
        <h2 class="text-2xl font-black text-slate-900">क्विज परिणाम (Daily Quiz Scorecard)</h2>
        <p class="text-xs text-slate-500 mt-1">BharatExams Real-Time Current Affairs Assessment</p>
      </div>

      <div class="inline-block px-4 py-1.5 rounded-full border text-xs font-bold ${badgeColor}">
        ${badge}
      </div>

      <div class="grid grid-cols-3 gap-3 max-w-sm mx-auto text-center">
        <div class="p-3 bg-emerald-50 rounded-2xl border border-emerald-200">
          <div class="text-2xl font-black text-emerald-700">${correctCount}</div>
          <div class="text-[11px] font-semibold text-emerald-800">सही उत्तर</div>
        </div>
        <div class="p-3 bg-rose-50 rounded-2xl border border-rose-200">
          <div class="text-2xl font-black text-rose-700">${wrongCount}</div>
          <div class="text-[11px] font-semibold text-rose-800">गलत उत्तर</div>
        </div>
        <div class="p-3 bg-indigo-50 rounded-2xl border border-indigo-200">
          <div class="text-2xl font-black text-indigo-700">${accuracy}%</div>
          <div class="text-[11px] font-semibold text-indigo-800">सटीकता</div>
        </div>
      </div>

      <div class="flex items-center justify-center gap-3 pt-4">
        <button type="button" 
                onclick="resetCAQuiz()"
                class="px-5 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-xs shadow-md transition-all">
          🔄 पुनः अभ्यास करें (Retake Quiz)
        </button>
        <button type="button"
                onclick="reviewCAQuiz()"
                class="px-4 py-2.5 rounded-xl border border-slate-300 hover:bg-slate-50 text-slate-700 font-semibold text-xs transition-all">
          📖 सभी प्रश्नों की व्याख्या देखें
        </button>
      </div>
    </div>
  `;
}

function resetCAQuiz() {
  caUserAnswers = {};
  caCurrentQuestionIndex = 0;
  renderCAQuiz();
}

function reviewCAQuiz() {
  caCurrentQuestionIndex = 0;
  renderCAQuiz();
}

function renderMonthlyCapsule() {
  const containers = document.querySelectorAll('.caMonthlyCapsuleContainer, #caMonthlyCapsuleContainer');
  if (!containers || containers.length === 0) return;

  const lang = (typeof getActiveLanguage === 'function') ? getActiveLanguage() : (localStorage.getItem('preferred_language') || 'hi');
  const isEnglish = (lang === 'en');

  let html = '';
  MONTHLY_CAPSULE_DATA.forEach((sec, idx) => {
    let itemsHtml = '';
    const catTitle = (!isEnglish && sec.category_i18n && sec.category_i18n[lang])
      ? sec.category_i18n[lang]
      : (isEnglish ? (sec.category_en || sec.category) : sec.category);

    sec.points.forEach((pt, pIdx) => {
      // If English: pt.en primary, pt.hi secondary
      // If Regional (Tamil, Telugu, Marathi, etc.): pt[lang] primary, pt.en secondary
      let primaryText = '';
      let secondaryText = '';
      let secBadge = '';

      if (isEnglish) {
        primaryText = pt.en || pt.hi;
        secondaryText = pt.hi || pt.en;
        secBadge = 'HINDI';
      } else {
        primaryText = pt[lang] || pt.ta || pt.hi;
        secondaryText = pt.en || pt.hi;
        secBadge = 'ENGLISH';
      }

      itemsHtml += `
        <li class="p-3 rounded-xl bg-slate-50/70 dark:bg-slate-800/80 border border-slate-100 dark:border-slate-700/80 hover:border-indigo-200 dark:hover:border-indigo-500/50 hover:bg-indigo-50/30 dark:hover:bg-indigo-950/20 transition-all text-xs space-y-1">
          <div class="text-slate-900 dark:text-slate-100 font-bold leading-relaxed">
            <span class="text-indigo-600 dark:text-indigo-400 font-black mr-1.5">•</span>${primaryText}
          </div>
          <div class="text-slate-500 dark:text-slate-400 text-[11px] pl-3.5 italic flex items-center space-x-1.5">
            <span class="text-[9px] font-black uppercase text-blue-700 dark:text-blue-300 bg-blue-100 dark:bg-blue-950/80 px-1.5 py-0.5 rounded border border-blue-200 dark:border-blue-800">${secBadge}</span>
            <span>${secondaryText}</span>
          </div>
        </li>
      `;
    });

    html += `
      <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200 dark:border-slate-800 p-5 shadow-xs space-y-3">
        <div class="flex items-center justify-between pb-2 border-b border-slate-100 dark:border-slate-800">
          <h4 class="font-bold text-sm sm:text-base text-slate-800 dark:text-white flex items-center gap-2">
            ${catTitle}
          </h4>
          <span class="text-[10px] font-semibold px-2 py-0.5 rounded-md bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 border border-slate-200 dark:border-slate-700">
            ${sec.points.length} ${isEnglish ? 'Key Points' : 'முக்கிய குறிப்புகள் / मुख्य बिंदु'}
          </span>
        </div>
        <ul class="space-y-2">
          ${itemsHtml}
        </ul>
      </div>
    `;
  });

  containers.forEach(container => {
    container.innerHTML = html;
  });
}

function copyCACapsuleNotes() {
  let text = "📚 BharatExams Daily Current Affairs & Static GK High-Yield Capsule 2026\n\n";
  MONTHLY_CAPSULE_DATA.forEach(sec => {
    text += `== ${sec.category} ==\n`;
    sec.points.forEach(pt => {
      text += `• ${pt.hi}\n  (${pt.en})\n`;
    });
    text += "\n";
  });

  navigator.clipboard.writeText(text).then(() => {
    const btn = document.getElementById('caCopyCapsuleBtn');
    if (btn) {
      const orig = btn.innerHTML;
      btn.innerHTML = "✓ नोट्स कॉपी हो गए (Copied)!";
      btn.classList.add("bg-emerald-600", "text-white");
      setTimeout(() => {
        btn.innerHTML = orig;
        btn.classList.remove("bg-emerald-600", "text-white");
      }, 2500);
    }
  }).catch(err => {
    if (typeof showAppAlert === 'function') {
      showAppAlert("Clipboard copy failed. Please select text manually.", 'Copy Notice', '📋');
    } else {
      alert("Clipboard copy failed. Please select text manually.");
    }
  });
}

function initCurrentAffairs() {
  renderCAQuiz();
  renderMonthlyCapsule();

  const copyBtn = document.getElementById('caCopyCapsuleBtn');
  if (copyBtn) {
    copyBtn.removeEventListener('click', copyCACapsuleNotes);
    copyBtn.addEventListener('click', copyCACapsuleNotes);
  }
}

// Global exposure
window.initCurrentAffairs = initCurrentAffairs;
window.handleCAAnswerSelection = handleCAAnswerSelection;
window.navigateCAQuestion = navigateCAQuestion;
window.finishCAQuiz = finishCAQuiz;
window.resetCAQuiz = resetCAQuiz;
window.reviewCAQuiz = reviewCAQuiz;
window.copyCACapsuleNotes = copyCACapsuleNotes;

document.addEventListener('DOMContentLoaded', initCurrentAffairs);


// Auto re-render on language switch
if (typeof window !== 'undefined') {
  window.addEventListener('languageChanged', () => {
    if (typeof renderCAQuiz === 'function') renderCAQuiz();
    if (typeof renderMonthlyCapsule === 'function') renderMonthlyCapsule();
  });
}
