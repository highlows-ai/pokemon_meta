import { Dex } from '@pkmn/dex';
import { Learnsets } from '@pkmn/data';

const dex = Dex.forGen(9, { learnsets: Learnsets });

const learnsets = {};

for (const id of Object.keys(dex.data.Species)) {
  const ls = await dex.learnsets.get(id);   // <-- THIS is the fix

  const moves = ls?.learnset ? Object.keys(ls.learnset) : [];
  learnsets[id] = moves;
}

console.log(JSON.stringify(learnsets));
