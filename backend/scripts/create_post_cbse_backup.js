// backend/scripts/create_post_cbse_backup.js
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { getDb } = require('../db/database');

function createPostCbseBackup() {
  const db = getDb();
  console.log('Checkpointing WAL before post-CBSE backup...');
  db.pragma('wal_checkpoint(TRUNCATE)');

  const srcDb = path.resolve(__dirname, '../db/sarkari_core.db');
  const destDb = path.resolve(__dirname, '../db/sarkari_core_post_cbse.db');
  const shaFile = path.resolve(__dirname, '../db/sarkari_core_post_cbse.sha256');

  console.log(`Copying ${srcDb} -> ${destDb}...`);
  fs.copyFileSync(srcDb, destDb);

  const fileBuffer = fs.readFileSync(destDb);
  const hashSum = crypto.createHash('sha256');
  hashSum.update(fileBuffer);
  const sha256Hex = hashSum.digest('hex');

  const stats = fs.statSync(destDb);
  const sizeMB = (stats.size / (1024 * 1024)).toFixed(2);

  fs.writeFileSync(shaFile, `${sha256Hex}  sarkari_core_post_cbse.db\n`, 'utf8');

  console.log('✅ Post-CBSE Backup created successfully!');
  console.log(`  Target: ${destDb}`);
  console.log(`  Size: ${sizeMB} MB (${stats.size} bytes)`);
  console.log(`  SHA-256: ${sha256Hex}`);
  console.log(`  Checksum File: ${shaFile}`);
}

if (require.main === module) {
  createPostCbseBackup();
}

module.exports = { createPostCbseBackup };
