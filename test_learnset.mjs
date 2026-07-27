import { Dex } from '@pkmn/dex';
import { Learnsets } from '@pkmn/data';

const dex = Dex.forGen(9, { learnsets: Learnsets });

const ls = dex.learnsets.get('bulbasaur');

console.log('Learnset object:', ls);
console.log('Keys:', ls ? Object.keys(ls) : null);
console.log('Moves:', ls?.learnset ? Object.keys(ls.learnset) : null);
