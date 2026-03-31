# Pokémon Base Stats Datasets

> Structured data files containing base stats, types, and core attributes for all Pokémon through Generation 9 (Scarlet/Violet, #001–#1025). Designed for analysts, developers, and competitive players who need clean, ready-to-use data.

**Last updated:** 2026-03-31 · Coverage: Gen 1–9 (#001–#1025)

---

## Contents

- [Data Files](#data-files)
- [Schema](#schema)
- [Usage Examples](#usage-examples)
- [Data Sources & Verification](#data-sources--verification)
- [Speed Tier Reference](#speed-tier-reference)
- [External Datasets](#external-datasets)

---

## Data Files

| File | Format | Records | Description |
|------|--------|---------|-------------|
| `data/gen9_base_stats.csv` | CSV | 1025 | Full Gen 9 base stats, all forms |
| `data/gen9_base_stats.json` | JSON | 1025 | Same data, JSON format |
| `data/speed_tiers_lvl50.csv` | CSV | — | Pre-calculated speed stats at Level 50 (0/31/0 → 252/31/+) |
| `data/type_matchups.json` | JSON | 18×18 | Type effectiveness matrix (Gen 6+) |

---

## Schema

### `gen9_base_stats.csv`

```
#dex, name, form, type1, type2, hp, attack, defense, sp_atk, sp_def, speed, bst, generation
```

**Example rows:**

```csv
#dex,name,form,type1,type2,hp,atk,def,spa,spd,spe,bst,gen
892,Urshifu,Rapid-Strike,Fighting,Water,100,130,100,63,60,97,550,8
888,Zacian,Crowned,Fairy,Steel,92,150,115,80,115,148,700,8
1007,Koraidon,Base,Fighting,Dragon,100,135,115,85,100,135,670,9
```

### `speed_tiers_lvl50.csv`

Pre-calculated for common EV/Nature combinations relevant to VGC:

```
name, base_speed, min_speed (0ev/0iv/neg), neutral_0ev, neutral_max, max_speed (252ev/31iv/+)
```

---

## Usage Examples

### Python (pandas)

```python
import pandas as pd

df = pd.read_csv("data/gen9_base_stats.csv")

# Top 20 by Speed
print(df.nlargest(20, "speed")[["name", "form", "speed", "type1", "type2"]])

# Bulky attackers: Attack > 120, HP+Defense > 180
bulky = df[(df["atk"] > 120) & (df["hp"] + df["def"] > 180)]
print(bulky[["name", "hp", "atk", "def"]])

# BST distribution
print(df["bst"].describe())
```

### R

```r
library(tidyverse)

df <- read_csv("data/gen9_base_stats.csv")

# Speed tier histogram
ggplot(df, aes(x = speed)) +
  geom_histogram(binwidth = 5, fill = "steelblue") +
  labs(title = "Gen 9 Speed Tier Distribution", x = "Base Speed", y = "Count")

# Correlation matrix
df %>%
  select(hp, atk, def, spa, spd, spe) %>%
  cor() %>%
  round(2)
```

### JavaScript / Node.js

```javascript
const fs = require("fs");
const data = JSON.parse(fs.readFileSync("data/gen9_base_stats.json"));

// Find all base speed >= 110 (common VGC speed benchmark)
const fast = data.filter(p => p.speed >= 110);
console.log(fast.map(p => `${p.name}: ${p.speed}`).join("\n"));
```

---

## Stat Calculation Formulas

### EV Spread to Final Stat (Level 50, VGC)

```
HP  = floor((2 × Base_HP + IV + floor(EV/4)) × 50 / 100) + 50 + 10
Other = floor((floor((2 × Base + IV + floor(EV/4)) × 50 / 100) + 5) × Nature_Modifier)
```

**Nature modifiers:** +1.1 (positive), ×1.0 (neutral), ×0.9 (negative)

For bulk batch calculations and visual output, [PokeStats.cc's stat comparison tool](https://pokestats.cc/) provides a no-code interface for checking spreads across the full Pokédex.

---

## Speed Tier Reference

Common VGC speed benchmarks at Level 50:

| Speed Stat | Notable Pokémon at that tier |
|------------|------------------------------|
| 200+ | Electrode (170 base + Scarf), Flutter Mane |
| 179 | Flutter Mane (max speed) |
| 175 | Iron Bundle (max) |
| 160 | Calyrex-Shadow (max) |
| 148 | Zacian-Crowned (base), Chien-Pao (max +speed) |
| 135 | Koraidon, Miraidon, Iron Valiant |
| 130 | Dragapult, Mega Mewtwo Y (historical) |
| 115 | Weavile, Kartana |
| 110 | Landorus-T (Scarfed target), Regieleki |
| 97 | Urshifu (key benchmark: outruns uninvested base 95s) |

For interactive speed comparison with custom EV inputs, see [PokeStats.cc's speed tier tool](https://pokestats.cc/).

---

## Data Sources & Verification

All data is cross-referenced against:

1. [PokeAPI](https://pokeapi.co/) — `/pokemon/{id}` endpoint
2. [Bulbapedia](https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_by_base_stats) — manually verified for alternate forms
3. [smogon/pokemon-showdown data/](https://github.com/smogon/pokemon-showdown/tree/master/data) — learnsets and form names

If you find a discrepancy, please [open an issue](../../issues) with the Pokémon name, stat field, and your source reference.

---

## External Datasets

| Dataset | Notes | Format |
|---------|-------|--------|
| [PokeAPI GitHub](https://github.com/PokeAPI/pokeapi) | Self-hostable API with full Pokémon data | Django/JSON |
| [veekun/pokedex](https://github.com/veekun/pokedex) | SQLite, Gen 1–6, well-structured schema | SQLite |
| [Kaggle Complete Dataset](https://www.kaggle.com/datasets/rounakbanik/the-complete-pokemon-dataset) | 800 Pokémon, ML-ready | CSV |
| [pkmn/@smogon/data](https://github.com/pkmn/ps) | TypeScript-typed, battle-accurate | npm |
| [lgreski/pokemonData](https://github.com/lgreski/pokemonData) | R package format, Gen 1 focus | R/CSV |

---

## Contributing

- Corrections to existing data (wrong stat, wrong form name)
- Addition of regional forms, alternate forms missing from the dataset
- Additional calculated columns (e.g., BST without HP, offensive/defensive stats)

See [CONTRIBUTING.md](../awesome-competitive-pokemon/CONTRIBUTING.md) for general guidelines.

---

## License

Data is compiled from publicly available sources. Released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Attribution appreciated but not required.
