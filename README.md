# Poke-Champs

**A terminal simulator for Pokemon VGC double battles, with weather, terrain, speed control and Mega Evolution, written in plain Python.**

![A double battle in the terminal](docs/battle.png)

## Features

- **2v2 battles** in the VGC format: pick 4 of your 6 Pokemon, all at Level 50
- **Four team types** (Sun, Rain, Trick Room, Sandstorm), plus a random draft
- **Computer opponent** that chooses its own moves and targets
- **Weather, terrain and speed control:** Drought, Drizzle, Sand Stream, Psychic Surge, Tailwind and Trick Room
- **Abilities** such as Intimidate, Protosynthesis, Unseen Fist, Storm Drain and Supreme Overlord
- **Mega Evolution** in the middle of a battle
- **Status conditions:** burn and paralysis
- **Match summary** with damage dealt, knockouts and an MVP

## Tech stack

Python standard library only. There is nothing to install.

## How to run

You need Python 3.8 or newer.

```bash
git clone https://github.com/Shy4n7/Poke-Champs.git
cd Poke-Champs
python -m PokemonVGC
```

Choose a team, pick four Pokemon, then select moves by number.

## Turn order

1. Switches happen first.
2. Moves with higher priority go next, such as Protect, Sucker Punch and Aqua Jet.
3. Remaining moves go by Speed. Trick Room reverses this.
4. Weather and status effects apply at the end of the turn.

## Teams

<details>
<summary>Full roster</summary>

### Sun Team (Sun & Protosynthesis Offense)
- **Charizard** (Fire/Flying) + *Mega Stone (Charizardite Y)*: Activates Drought on Mega Evolution.
- **Venusaur** (Grass/Poison) + *Chlorophyll*: Fast sweeper in Sun, utilizes *Weather Ball* changes.
- **Torkoal** (Fire) + *Drought*: Sets sun immediately on entry, utilizes high-power *Eruption*.
- **Whimsicott** (Grass/Fairy) + *Prankster*: Priority *Tailwind* speed control.
- **Roaring Moon** (Dragon/Dark) + *Protosynthesis*: Physical powerhouse boosted by Sun.
- **Great Tusk** (Ground/Fighting) + *Protosynthesis*: High Defense physical attacker.
- **Flutter Mane** (Ghost/Fairy) + *Protosynthesis*: Blazing fast special attacker.

### Rain Team (Rain & Swift Swim Control)
- **Politoed** (Water) + *Drizzle*: Sets rain on entry.
- **Kingdra** (Water/Dragon) + *Swift Swim*: Fast special sweep under rain.
- **Archaludon** (Steel/Dragon) + *Stamina*: Steel tank that fires instant *Electro Shots* in rain.
- **Ludicolo** (Water/Grass) + *Swift Swim*: Rain sweeper with *Hydro Pump* and *Giga Drain*.
- **Pelipper** (Water/Flying) + *Drizzle*: Alternative rain setter and Tailwind controller.
- **Urshifu-Rapid** (Water/Fighting) + *Unseen Fist*: Contact moves bypass *Protect*, strikes hard with *Surging Strikes* and *Aqua Jet*.

### Trick Room Team (Slow, High-Bulk Heavy Hitters)
- **Porygon2** (Normal) + *Download* + *Eviolite*: Ultra bulky, sets up *Trick Room*.
- **Indeedee-F** (Psychic/Normal) + *Psychic Surge*: Activates Psychic Terrain, supports allies with *Helping Hand*.
- **Ursaluna** (Ground/Normal) + *Guts* + *Flame Orb*: Heavy-hitting attacker utilizing boosted *Facade*.
- **Armarouge** (Fire/Psychic) + *Flash Fire*: Sweeps with terrain-boosted *Expanding Force*.
- **Kingambit** (Dark/Steel) + *Supreme Overlord*: Late-game cleaner with *Kowtow Cleave* and *Sucker Punch*.
- **Incineroar** (Fire/Dark) + *Intimidate*: Cycles *Intimidate* and *Snarl* to lower foe offensive threat.

### Sandstorm Team (Sand Stream & Rock/Steel Synergy)
- **Tyranitar** (Rock/Dark) + *Sand Stream*: Sets Sandstorm on entry, gains 1.5x Special Defense boost.
- **Excadrill** (Ground/Steel) + *Sand Rush*: Doubles speed under Sandstorm.
- **Garchomp** (Dragon/Ground) + *Rough Skin*: High speed dragon with area damage *Earthquake*.
- **Gastrodon** (Water/Ground) + *Storm Drain*: Immune to water moves, redirects opponent's Water-type attacks.
- **Corviknight** (Flying/Steel) + *Mirror Armor*: Deflects stat drops, uses *Brave Bird* and *Roost*.
- **Gholdengo** (Steel/Ghost) + *Good as Gold*: Immune to status moves, attacks with *Make It Rain*.

</details>

## What I learned

- Turn-based rules interact constantly, so the order in which effects resolve matters as much as the effects.
- Storing types, moves and Pokemon as data makes it easier to add new ones without touching the battle logic.
- A computer opponent needs to weigh damage, speed and field effects together to feel like a real opponent.

## License

[MIT](LICENSE) for the code. This is an unofficial fan project. Pokemon names belong to Nintendo, Game Freak and The Pokemon Company.
