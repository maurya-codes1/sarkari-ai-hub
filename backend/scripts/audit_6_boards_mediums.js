const Database = require('better-sqlite3');
const path = require('path');

const db = new Database(path.join(__dirname, '../db/sarkari_core.db'));

const BOARDS = [
  'cbse-board',
  'pseb-punjab',
  'bseb-bihar',
  'ubse-uttarakhand',
  'upmsp-uttar-pradesh',
  'mpbse-madhya-pradesh'
];

console.log('=== FORENSIC MEDIUM & SCRIPT AUDIT ACROSS ALL 6 ACTIVE BOARDS ===\n');

const auditResults = {};

for (const boardId of BOARDS) {
  const questions = db.prepare(`
    SELECT q.question_id, q.stage, q.subject_id, q.question_type_id, qv.language_content
    FROM questions q
    JOIN question_versions qv ON q.question_id = qv.question_id
    WHERE q.board_id = ?
  `).all(boardId);

  const langKeyCounts = {};
  let jsonErrors = 0;
  let emptyQuestionCount = 0;
  let emptyOptionsCount = 0;
  let invalidAnsFormat = 0;

  for (const q of questions) {
    let parsed;
    try {
      parsed = typeof q.language_content === 'string' ? JSON.parse(q.language_content) : q.language_content;
    } catch (e) {
      jsonErrors++;
      continue;
    }

    if (!parsed || typeof parsed !== 'object') {
      jsonErrors++;
      continue;
    }

    const keys = Object.keys(parsed).sort().join('+');
    langKeyCounts[keys] = (langKeyCounts[keys] || 0) + 1;

    // Check individual languages
    for (const [lang, content] of Object.entries(parsed)) {
      const qText = content.question || content.q || content.text;
      if (!qText || String(qText).trim().length === 0) {
        emptyQuestionCount++;
      }
      if (q.question_type_id === 'single_mcq') {
        if (!Array.isArray(content.options) || content.options.length !== 4) {
          emptyOptionsCount++;
        } else {
          for (const opt of content.options) {
            if (!opt || opt.trim().length === 0) {
              emptyOptionsCount++;
            }
          }
        }
      }
    }
  }

  auditResults[boardId] = {
    totalQuestions: questions.length,
    langKeyPatterns: langKeyCounts,
    jsonErrors,
    emptyQuestions: emptyQuestionCount,
    emptyOptions: emptyOptionsCount
  };

  console.log(`Board: ${boardId}`);
  console.log(`  Total Questions: ${questions.length}`);
  console.log(`  JSON Errors: ${jsonErrors}`);
  console.log(`  Empty Questions: ${emptyQuestionCount}`);
  console.log(`  Empty Options: ${emptyOptionsCount}`);
  console.log(`  Language Combinations:`, langKeyCounts);
  console.log('--------------------------------------------------');
}

db.close();
