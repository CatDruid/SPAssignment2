# Assignment 2: Group 42

<!--
The group's report: 1–2 pages, in your own words. Keep the headings, and replace each comment with your text.
Write as you go: notes from each phase are much easier to turn into a report than memory. PLAYBOOK.md says what
each phase asks you to note down.
-->

| Member | Part |
|---|---|
| Dag Sandström | *scoring, game or app* [not decided yet] |
| David Charlier |[not decided yet] |
| Alessandro Pretti Marin | [not decided yet]|

## What we found

<!--
Phase 1. The code as you got it: the four layers (scoring, dice, state, user interface) and where in the code each
one is, the smells you found (by name, with the line), what makes the code hard to test, and
the bugs you found by playing and by reading.
-->
Dice: action_roll, line - 149, action_hold, - 166 \
Scoring: calc - 177, action_score - 238  \
State: end_screen (action_new) - 76, new_game - 136, init - 98, action_score - 238 \
User interface: end_screen (compose) - 57, Compose - 107, on_mount - 119, show - 286, on_data_table_row_selected? - 283 \

The code smells being
- Comments are hardly used and when they are they often would simply explain cleaner code [12]
- Mysterious name [13, v and b in compose 57, d, h, r, sc in init 98, t, c in 119, n and v in 177, t, c, u, x 238, t, u in 286]
- Suppressed warnings [177, 238, 286]
- Magic Number [58, 61, 64, 154, 156, 168, various values in 177, various values in 238, various values in 286]
- Repeated Conditionals [58, 177]
- Duplicated Code [98 - 136]
- Long Function [177, 238, 286, 149]
- Deprecated Code [344]

Additionally
- Calc, show and action_score are too complex
- New_game which should be state has the .show() handling UI where action_new_game which is UI should handle it [136, 146]
- On the other hand action_score, a UI function, handles state [238]

Testing issues:
- Long functions make knowing the various conditions that must be tested be complex.
- Functions access the state all the time rather than accepting it as parameters, therefore a complex state must be simulated currently; Methods are far from Pure Functions.

Bugs: 
- Holding all dice allows you to still roll new.
- Pressing q in game over doesn't quit. There's no action_quit in EndScreen.
- Holding one pair with two pairs available chooses the lowest one.
- Two pairs accepts it as a four of a kind.
- Under scandinavian rules you cannot use a Yatzy as a full house.
- Upper bonus should be >= 63 rather than > 63 [279, 281, 325]

"Would be nice to have"-s:
- Config / Rulebook dictionary for various Yatzee values rather than utilizing magic values 
- A set_message function could replace the msg handling and centralize the alterations

## How we worked

<!--
Phases 2–4, in short: the characterisation tests, how you split the code into three parts and what the boundaries
between them are (the names of the functions and the data they pass), and what each of you did with your part.
Refer to commits where it helps. Say which bugs you fixed, and how the test came first.
-->

## The numbers before and after

<!--
Phase 6. The measurements at the tags before and after (and extra, if you did phase 7), in a table: cyclomatic and
cognitive complexity (the average, and the worst function), maintainability index, lines of code, number of
functions, number of tests and coverage. Say how to repeat them: the tags and the command. Then say what the numbers
show, and what they do not.
-->

| Measure | `before` | `after` |
|---|---|---|
| | | |

## The new feature

<!-- Phase 5. What it does, why you chose it, and how TDD went: the first test, and what the tests drove. -->

## Extra improvement (optional)

<!--
Phase 7, if you did it. What you changed to improve the metrics further, the numbers at the tag extra, and whether
the code got better or only the numbers did. Delete this section if you did not do phase 7.
-->

## What we take with us

<!-- What you learned as a group: what worked, what you would do differently, and what surprised you. -->
