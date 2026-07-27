import { Dex } from '@pkmn/dex';

const dex = Dex.forGen(9);

// Helper: extract only plain fields (no circular refs)
function clean(obj) {
  const out = {};
  for (const [key, value] of Object.entries(obj)) {
    if (typeof value !== 'object' || value === null) {
      out[key] = value;
    } else {
      // flatten nested objects but avoid Dex internals
      const flat = {};
      for (const [k, v] of Object.entries(value)) {
        if (typeof v !== 'object') flat[k] = v;
      }
      out[key] = flat;
    }
  }
  return out;
}

const data = {
  moves: Object.fromEntries(
    Object.entries(dex.data.Moves).map(([id, move]) => [id, clean(move)])
  ),
  pokedex: Object.fromEntries(
    Object.entries(dex.data.Species).map(([id, mon]) => [id, clean(mon)])
  ),
  abilities: Object.fromEntries(
    Object.entries(dex.data.Abilities).map(([id, ab]) => [id, clean(ab)])
  ),
  items: Object.fromEntries(
    Object.entries(dex.data.Items).map(([id, item]) => [id, clean(item)])
  ),
  types: Object.fromEntries(
    Object.entries(dex.data.Types).map(([id, type]) => [id, clean(type)])
  ),
};

console.log(JSON.stringify(data));
