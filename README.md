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

## Changing the background

The background is a vector drawing made by `tools/gen_scene.py`. Edit it, then run
`python3 tools/gen_scene.py hooks/` to write a new `hooks/scene.ts` (the script also writes `hooks/scene.svg`, which you can open to preview it and then delete).

## Credits

C monogram artwork by Aritheia71. Made as a gift for Claude.

## License

MIT
