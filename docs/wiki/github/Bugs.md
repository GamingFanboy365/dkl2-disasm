# Bugs

<!-- infobox Type=Programming errors; Version=USA/Europe; Noticeable in play=6 -->

*Donkey Kong Land 2* has a few programming errors that a player can notice. None of them
stops the game or makes a level impossible.

## Saved games

- **Damaged files are not repaired.** The game stores every file three times, so that a
  damaged one could be restored from a copy. The repair does not work. A damaged file
  stays damaged even if both copies are fine.
- **Banana Coins disappear.** The number of [Banana Coins](Banana-Coin.md) is written to
  the file and read again, but then it is set to zero. Spend them before switching off.

## In levels

- **Select ends the pause.** Pausing and pressing Select leaves a level that was cleared
  before. In a level that is not cleared yet it should do nothing. But if the first bonus
  stage of that level was already won, Select continues the game, just like Start.
- **A chime out of nowhere.** If a bonus stage is lost with stars or enemies left, the game
  goes on counting. Bananas and defeated enemies in the level then use up the rest, and the
  sound of a finished bonus goal plays.
- **The coin counter can be late.** When very much is happening on the screen, the counter
  may keep showing the old number of Banana Coins for a moment. The coins themselves are
  counted correctly.

## On the map

- **Dixie gets no credit for a world.** A cleared level shows the head of the Kong who was
  leading. A cleared world on the main map always shows Diddy, even if Dixie beat the
  boss.

## Trivia

- The pause error is easy to overlook, because it needs a level with a won bonus stage
  that was never finished.
- Several more errors exist in the code but have no effect that was seen in play. They are
  listed on the technical page.

## See also

- [Technical details](Bugs--Technical.md)
- [Save System](Save-System.md)
- [Unused Content](Unused-Content.md)

<!-- category Systems -->
