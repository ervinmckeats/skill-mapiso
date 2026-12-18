# Mapiso

[Русский](docs/ru.md) · [Download skill ZIP](docs/mapiso.zip) · [Standalone demo](skills/mapiso/assets/template.html)

Turn a technical brief, a PDF or a repository into an interactive isometric diagram. Explore the complete system, isolate a flow or select a service to see its connections. The output is a single offline HTML file with inline SVG and JavaScript.

![Search demo showing the request path and event log](docs/demo.gif)

Download the raw HTML demo and open it locally. Animation illustrates direction and timing. It does not measure live traffic.

## Install

Choose **one** destination. Download and extract [mapiso.zip](docs/mapiso.zip) into the skills directory below, or use Python 3.9+ from a checkout. The installer uses only the standard library and makes no network requests.

| Host | Personal skills directory | Command from repository root |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | ~/.agents/skills | `python3 install.py --agent codex` |
| [Claude Code](https://code.claude.com/docs/en/skills) | ~/.claude/skills | `python3 install.py --agent claude` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | ~/.gemini/skills | `python3 install.py --agent gemini` |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | ~/.copilot/skills | `python3 install.py --agent copilot` |

```sh
git clone https://github.com/ervinmckeats/skill-mapiso.git
cd skill-mapiso
python3 install.py --agent claude --dry-run
python3 install.py --agent claude
```

On Windows use `py -3` in place of `python3`. Some hosts share ~/.agents/skills. Check for an existing Mapiso copy before installing. Restart the agent or open a fresh session. Check that the selected directory contains mapiso/SKILL.md and mapiso/assets/template.html.

Other skill hosts can use `python3 install.py --dir /path/to/skills` or import the ZIP if compatible. For a chat without persistent skills, attach both extracted files with your source and request that the assistant follow SKILL.md using a copy of template.html. The host needs file generation capabilities. Browser capture and FFmpeg are needed for the documented GIF workflow.

## Try it

In Codex, invoke `$mapiso`. In Claude Code, use `/mapiso`. For automatic selection, name Mapiso in the request.

> Use Mapiso to diagram the attached specification. Start with the entire architecture, then show sign-in, storage and monitoring. Distinguish planned services from deployed ones. Deliver offline HTML and a looping GIF.

Select a node for details, select it again to reset, or use the flow buttons. The tour cycles through views. Pause stops the packets and tour. The bundled search demo uses Russian labels. Generated diagrams should use the language of the request.

## Maintenance

- Run the installer from an updated checkout with the same destination and `--update`. It replaces the Mapiso folder and prints the location of a backup ZIP. Extract that backup into an empty mapiso folder to restore.
- To uninstall, move the installed mapiso folder outside the skills directory. Keep generated documents separately.
- To package a new copy, run `python3 install.py --zip mapiso.zip`. Existing archives are never overwritten.
- See [the skill](skills/mapiso/SKILL.md) for node fields, routes and rendering. Change the template in a working copy. Review generated HTML before opening it, and keep confidential inputs out of published examples.

## Verify

```sh
python3 -m unittest discover -s tests
# Optional browser check with Chrome and Node.js installed
npm install --no-save --package-lock=false playwright-core
node tests/viewer.cjs
```

The installer tests use temporary home directories. The browser check exercises the offline demo, flow selection, node details, pause and tour. These checks do not run the four host applications.
