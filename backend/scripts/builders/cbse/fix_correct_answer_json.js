const db = require('../../../db/database').getDb();

console.log('Updating correct_answer in question_versions for CBSE MCQs to standard JSON format...');

const mapping = [
  { letter: 'A', index: 0 },
  { letter: 'B', index: 1 },
  { letter: 'C', index: 2 },
  { letter: 'D', index: 3 }
];

let total = 0;
for (const m of mapping) {
  const jsonStr = JSON.stringify({
    index: m.index,
    correct_index: m.index,
    key: m.letter,
    correct_key: m.letter
  });
  const res = db.prepare(`
    UPDATE question_versions 
    SET correct_answer = ?
    WHERE question_id LIKE 'cbse-%' AND correct_answer = ?
  `).run(jsonStr, m.letter);
  total += res.changes;
  console.log(`  Updated ${m.letter} -> index ${m.index}: ${res.changes} rows`);
}

console.log(`Total updated CBSE question_versions to standard JSON format: ${total}`);
