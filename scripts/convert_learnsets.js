// convert_learnsets.js
const fs = require('fs');
const path = require('path');

// Path to the compiled Showdown learnsets.js
const learnsetsPath = path.join(__dirname, '..', 'data_raw', 'learnsets.js');

// Import the Learnsets object from Showdown
const { Learnsets } = require(learnsetsPath);

// Output path for JSON
const outputPath = path.join(__dirname, '..', 'data_json', 'learnsets.json');

// Write JSON file
fs.writeFileSync(outputPath, JSON.stringify(Learnsets, null, 2));

console.log("✓ learnsets.json generated successfully.");
