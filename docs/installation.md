# Installation

Personal Shopper is an [Agent Skill](https://agentskills.io): a folder with a `SKILL.md` file and one reference file. Installing it means putting that folder where your Claude product looks for skills. Pick the section for the product you use.

| You use | Go to |
|---|---|
| Claude on the web or the desktop app | [Claude apps](#claude-apps) |
| Claude Code, and you want updates with one command | [Claude Code: plugin](#claude-code-plugin) |
| Claude Code, and you want a plain folder you can edit | [Claude Code: plain folder](#claude-code-plain-folder) |
| Another agent that reads Agent Skills | [Other agents](#other-agents) |

## What you need

- A Claude product that supports skills.
- **Web search switched on.** The skill researches live prices, stores and reviews. Without web access it has nothing to work from.

## Claude apps

1. Download [`personal-shopper.zip`](https://github.com/MstrPxl/personal-shopper/releases/latest/download/personal-shopper.zip) from the [latest release](https://github.com/MstrPxl/personal-shopper/releases/latest). Do not unzip it.
2. Make sure code execution is on. On Free, Pro and Max plans this is **Settings → Capabilities → Code execution and file creation**. On Team and Enterprise plans an owner enables it, together with Skills, in the organization settings.
3. Open **Customize → Skills**, click **+**, then **Create skill**, then **Upload a skill**, and choose the zip.
4. Check that Personal Shopper is toggled on in the list.

Anthropic changes these menus from time to time. If the labels differ, follow the official article: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

**Update:** download the new zip and upload it the same way. If the app does not offer to replace the existing skill, delete the old one first.

**Remove:** delete the skill from **Customize → Skills**.

According to the same article, skills enabled in your Claude account also load in Claude Code when you sign in there with the same account. If that covers you, you do not need to install it in Claude Code separately.

## Claude Code: plugin

This repository is also a Claude Code plugin marketplace with one plugin in it. Inside a Claude Code session:

```text
/plugin marketplace add MstrPxl/personal-shopper
/plugin install personal-shopper@mstrpxl-personal-shopper
```

Or from your shell:

```bash
claude plugin marketplace add MstrPxl/personal-shopper
claude plugin install personal-shopper@mstrpxl-personal-shopper
```

Plugin skills carry the plugin's name as a prefix, so the skill is called `/personal-shopper:personal-shopper`. Claude also starts it by itself when you ask about a purchase.

**Update:** Claude Code does not update third-party marketplaces automatically unless you turn that on (in `/plugin`, under **Marketplaces**, select this marketplace). To update by hand:

```bash
claude plugin marketplace update mstrpxl-personal-shopper
claude plugin update personal-shopper@mstrpxl-personal-shopper
```

**Remove:**

```bash
claude plugin marketplace remove mstrpxl-personal-shopper
```

Removing the marketplace also uninstalls its plugin.

## Claude Code: plain folder

Copy the skill folder into your personal skills directory. It is then available in every project as `/personal-shopper`.

macOS and Linux:

```bash
git clone https://github.com/MstrPxl/personal-shopper.git
mkdir -p ~/.claude/skills
cp -r personal-shopper/skills/personal-shopper ~/.claude/skills/
```

Windows PowerShell:

```powershell
git clone https://github.com/MstrPxl/personal-shopper.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse personal-shopper\skills\personal-shopper "$HOME\.claude\skills\"
```

**One project only:** copy the folder to `<project>/.claude/skills/personal-shopper/` instead.

**Update:** run `git pull` in the clone and copy the folder again, replacing the old one.

**Remove:** delete the `personal-shopper` folder from the skills directory.

This is the install to choose if you want to [change the skill](customizing.md), because the files you edit are the files Claude reads.

## Other agents

The skill follows the open Agent Skills format and lives at `skills/personal-shopper/`, the standard place installers look. With the open-source [`skills` CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add MstrPxl/personal-shopper
```

Add `-g` to install for all your projects instead of the current one, and `-a <agent>` to choose the agent (for example `-a claude-code`). The CLI collects anonymous usage data; set `DO_NOT_TRACK=1` to turn that off.

Whichever agent you use, it needs a web search tool for the skill to be of use.

## Check that it works

Ask a purchase question, for example:

```text
Which wireless earbuds should I get for running?
```

The skill is working if Claude starts by asking short multiple-choice questions (budget, must-haves, country, urgency) and then says which depth mode it chose, quick-pick or deep-dive, before it researches.

## If something goes wrong

| What you see | What to do |
|---|---|
| Claude answers from general knowledge, with no opening questions | Call the skill by name (`/personal-shopper`, or as a plugin `/personal-shopper:personal-shopper`), and check that it is toggled on. |
| Claude says it cannot look anything up | Turn on web search for the conversation. |
| The upload is rejected | The zip must contain one folder named `personal-shopper` with `SKILL.md` inside it. Use the zip from the release as it is; if you zip the folder yourself, compress the folder, not the files inside it. |
| `/plugin install` cannot find the plugin | The id is `personal-shopper@mstrpxl-personal-shopper`: plugin name, `@`, marketplace name. Run `/plugin marketplace add MstrPxl/personal-shopper` first. |
| The skill does not appear in Claude Code after copying | The path must be `~/.claude/skills/personal-shopper/SKILL.md`, with no extra folder level in between. Start a new session. |
