import { Dex } from '@pkmn/dex';

// Import the raw learnset data directly
import * as RawLearnsets from '@pkmn/dex/build/learnsets.min.js';

const dex = Dex.forFormat('gen9ou');

// Inject learnsets manually
dex.learnsets = RawLearnsets.Learnsets;

console.log('Learnsets keys:', Object.keys(dex.learnsets).length);

const bulba = dex.species.get('Bulbasaur');
console.log('Bulbasaur entry:', dex.learnsets[bulba.id]);
