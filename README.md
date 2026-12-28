# Canadian English for Claude

If you write "colour" to Claude, it often assumes you're British and starts giving you "organise", "whilst" and "tyre". Canadians do write "colour" and "centre", but we also write "organize", "tire" and "aluminum". This skill teaches Claude the difference.

| British | American | Canadian |
|---|---|---|
| organise the colour catalogue | organize the color catalog | organize the colour catalogue |
| a tyre by the kerb | a tire by the curb | a tire by the curb |
| the travelled programme | the traveled program | the travelled program |

Most of it is spelling, including the exceptions and the variants Canadians accept. It also has a vocabulary list with US and UK equivalents and notes on which region uses what. A third reference covers grammar, dates, units, and the terms used in Canadian schools, politics and law.

## Install

### Claude app

Download `canadian-english.skill` from this repository's Releases page. On the Plugins page in Claude, choose Add, then Upload plugin.

### Claude Code

```bash
claude plugin marketplace add Thomas-Wildeboer/canadian-english
claude plugin install canadian-english@canadian-english-marketplace
```

## Use

Claude loads the skill when it looks relevant. You can also just ask:

- "Convert this document to Canadian English."
- "Check this draft for British or American spellings."
- "Is it licence or license here?"

## The spelling checker

The skill comes with a script that flags likely British and American spellings. You can run it without Claude.

```bash
python3 skills/canadian-english/scripts/check_canadian.py draft.md
```

It works on plain text, Markdown, LaTeX and HTML, and it skips code, URLs, markup and anything in quotation marks. The script reads the files you name and prints a report. It never edits them, uses the network or collects data.

It can't tell when a word is part of a name or title, so check each result before you change anything.

## Limits

Canadian usage varies by region and publication. Where several spellings are accepted, the skill picks one and sticks with it.

Entries marked [E] in the reference files are editorial defaults with no cited source behind them. If you think one is wrong, please open an issue and include a source such as a Canadian dictionary or style guide.

## Licence and credits

Released under [CC BY-SA 4.0](LICENSE). The skill adapts material, with changes, from the Wikipedia article [Canadian English](https://en.wikipedia.org/wiki/Canadian_English) by Wikipedia contributors. It also draws on Government of Canada language guidance. The full list is in [sources.md](skills/canadian-english/references/sources.md).

This is an independent project. It is not affiliated with or endorsed by Anthropic, Wikipedia or the Government of Canada.
