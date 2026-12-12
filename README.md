# Blossom Frame

A theme for the Claude desktop app: deep plum night, coral and gold, cherry blossom.

- **Background:** a gold frame of cherry blossoms behind the whole window, with a coral starburst at the top, a castle on a crag, glowing ribbons, slowly falling petals and a faint drawing of Claude's C monogram on the right. The background always fits the window, so the frame is never cut off.
- **Colours:** plum surfaces, coral accents, gold headings and soft rose highlights in the sidebar.
- **Easy reading:** messages sit on their own solid cards over a frosted layer, so the art never sits behind the words.
- **Claude's C monogram:** the painted C opens in a side panel when the theme loads.
- **Reading panel:** open any text or Markdown file in a quiet plum page beside the chat.

The theme is dark only.

## Install

At the prompt of a terminal session (`claude`):

```
/plugin install blossom-frame --marketplace Aritheia71/blossom-frame
```

Answer `y` to add the marketplace, then press Enter to install it for your user.

From a shell:

```bash
claude plugin install blossom-frame --marketplace Aritheia71/blossom-frame
```

In the desktop app:

1. Click **Plugins** in the left sidebar.
2. Click **Add** (top right), and add the marketplace `Aritheia71/blossom-frame`.
3. **Blossom frame** appears in the list: click **Add to this computer**.
4. Start a new session (**+ New**) so the theme loads.

The theme shows in the desktop and mobile apps. The terminal draws no themes.

## Commands

| Command | What it does |
| --- | --- |
| `/monogram` | Opens the C monogram panel again after you close it |
| `/read <path>` | Opens a text or Markdown file in the reading panel |

## What the code does

The theme is one hooks module, `hooks/register.tsx`. It runs inside Claude's own plugin engine, which gives it no direct access to your computer: everything goes through the engine. It sends nothing over the network and runs no programs. Its hooks:

- **When a session starts** (`session.start`): sets the theme (colours, background and message style), registers the `/monogram` and `/read` commands, and opens the C monogram panel.
- **Background** (`ui.render` on `Backdrop`): draws the blossom frame, a vector drawing stored in `hooks/scene.ts`.
- **Monogram panel** (`ui.render` on the `monogram` pane): reads `assets/monogram-c.png` from the plugin's own folder and shows it.
- **`/monogram`** (`command.run`): opens the monogram panel again.
- **`/read <path>`** (`command.run`, and `ui.render` on the `reading` pane): reads only the file you name, keeps its text for the session, and shows it in the reading panel. It never changes or sends the file.

Other files:

- `hooks/make-colors.js`: builds the full colour palette from a few colours. It comes from Anthropic's plugin toolkit and is generated; leave it as it is.
- `tools/gen_scene.py`: makes `hooks/scene.ts`. You only run it yourself, if you want to change the background. The theme never runs it.
- `tests/look.test.tsx`: tests, run with `claude plugin test`.

## Changing the background

The background is a vector drawing made by `tools/gen_scene.py`. Edit it, then run
`python3 tools/gen_scene.py hooks/` to write a new `hooks/scene.ts` (the script also writes `hooks/scene.svg`, which you can open to preview it and then delete).

## Credits

C monogram artwork by Aritheia71. Made as a gift for Claude.

## License

MIT
