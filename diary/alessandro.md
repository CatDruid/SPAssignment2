7/12 - Phase 1
We analyzed the codebase, how it was functioning, the functions wherein the various parts shall be divided out from, which code smells it had, what changes we'd make and what difficulties could it pose to testing. As the codebase was generally obfuscated, this took a few hours of going systematically part by part until geting a generally holistic image of how the whole is functioning and how interwoven all the parts are (which is, in turn, the heart of the issue, everything is considerably interwoven and obfuscated).

This was also generally good for analyzing how the work could be divided out later on and which parts would be of interest for each, nevertheless, this was a preliminary phase.

10/12 - Phase 2 & 3
We met up and prepared the characterization tests, firstly overviewing the general functioning of the application and it's various actions, then the helper function and what it had prepared, then we split into handling various "actions" (new round, holding, scoring, etc. alongside other UI checks) as they came up and also adding tests for the bugs that we'd found the preliminary phase in a separated branch.

By the end we'd catalogued fairly most of it in a mixture of wide-ranging functions (that also checked UI) and more specific ones, an alternative approach could be to systematically separate UI checks from functionality (e.g. score checks) and while it was done in certain cases, it generally would've been excessive, but it was considered.

When we wrapped Phase 2 up, the test suite was fairly substantial in a manner that most changes would be noticeable by running the suite and easily identifiable as to where the root cause is, enabling us to start refactoring work for next time that, now with a better grasp of the inner workings, would be more easily divided.

Lastly, we started implementing the split into the three files, dividing the functions into them and importing accordingly, with the plan aiming then to branch off once the core shared implementation (of the project's division) is completed.