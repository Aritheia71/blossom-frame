import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register, ThemeSetArgs, ThemeStyle } from 'claude-code'

import { makeColors } from './make-colors.js'
import { SCENE } from './scene'

// Claude Blossom — plum night, coral starburst, gold frame, cherry blossom.
const PLUM = '#1a0b11'
const CORAL = '#ec8562'
const GOLD = '#f2c48d'

const { theme, problems } = makeColors({
  label: 'Claude Blossom',
  only: 'dark',
  roles: { accent: CORAL, danger: '#e0566a', success: '#8fbf7a', warning: '#e8b25c', pro: '#c58ad6' },
  dark: {
    gray: {
      anchors: {
        'surface-0': PLUM,
        'surface-1': '#22101a',
        'surface-2': '#29141f',
        'surface-3': '#2e1823',
        'text-primary': '#f8eae2',
        'text-secondary': '#e2c9bf',
        'text-muted': '#bfa199',
      },
      // Rose: the sidebar's selected and hover rows are a veil of this lightest stop.
      stops: { 0: '#ffd3df' },
    },
  },
})

const BACKDROP = {
  scene: 'blossom-frame',
  // Frosted plum panels over the scene, so words never sit on the busy art.
  glass: { blur: 4, tint: '#1a0b11', opacity: 0.45 },
} as const

const STYLE: ThemeStyle = {
  Heading: { color: GOLD, fontFamily: ['serif'], fontWeight: 'semibold', letterSpacing: 0.4 },
  UserMessage: {
    color: '#fff1ea',
    backgroundColor: '#4a1e2b',
    borderColor: '#ec856299',
    borderWidth: 1,
    radius: [16, 16, 4, 16],
    paddingX: 14,
    paddingY: 10,
    shadow: { x: 0, y: 2, blur: 10, color: '#00000066' },
  },
  AssistantMessage: {
    color: '#f8eae2',
    backgroundColor: '#1f0e16f2',
    borderColor: '#f2c48d40',
    borderWidth: 1,
    radius: 12,
    paddingX: 16,
    paddingY: 12,
  },
  ToolUse: { color: '#e2c9bf', backgroundColor: '#22101aee', radius: 8, paddingX: 8 },
}

const LOOK: ThemeSetArgs = { colors: theme, backdrop: BACKDROP, style: STYLE }
const LOOK_PLAIN: ThemeSetArgs = { colors: theme, backdrop: BACKDROP }

const PANE = 'monogram'
const TITLE = 'Claude'
const ALT = 'The Claude C monogram: a coral starburst and a lily inside a gold C'

let picture: string | undefined

const READ_PANE = 'reading'
const reading = atom({ plugin: 'blossom-frame', key: 'reading' } as const, null, { shape: 'reading-1' })

// Only the desktop and mobile apps draw themes and pictures. Elsewhere (VS Code,
// a terminal) the mod stays silent: no status line, no log, no monogram panel.
const DRAWS = ['desktop', 'mobile'] as const

function drawsHere(surfaces: readonly string[]): boolean {
  return surfaces.some(s => (DRAWS as readonly string[]).includes(s))
}

let panelShown = false

async function showPanel($: EngineInterface): Promise<void> {
  if (panelShown) {
    return
  }
  const opened = await $.ui.open({ id: PANE, title: TITLE, backgroundColor: PLUM })
  panelShown = opened.isPlaced
}

export const register: Register = on => {

  on('session.start', async ($, e, next) => {
    const unpainted = problems.find(line => line.startsWith("Desktop won't paint"))

    if (unpainted !== undefined) {
      $.ui.toast(unpainted)
    }

    try {
      await $.theme.set(LOOK)
    } catch {
      // An older app that doesn't take message styles: set the look without them.
      await $.theme.set(LOOK_PLAIN)
    }

    await $.command.register({ name: 'read', description: 'Open a text or Markdown file in the reading panel: /read <path>' })
    await $.command.register({ name: 'monogram', description: "Show Claude's C monogram panel" })

    if (drawsHere(await $.session.surfaces())) {
      await showPanel($)
    }

    return next(e)
  })

  // The desktop or mobile app can join after the session started.
  for (const surface of DRAWS) {
    on('session.attach', { surface }, async ($, e, next) => {
      const joined = await next(e)
      await showPanel($)

      return joined
    })
  }

  on('command.run', { command: 'monogram' }, async $ => {
    if (!drawsHere(await $.session.surfaces())) {
      return { text: 'The C monogram shows in the Claude desktop and mobile apps.' }
    }
    const opened = await $.ui.open({ id: PANE, title: TITLE, focus: true, backgroundColor: PLUM })
    panelShown = opened.isPlaced

    return { text: opened.isPlaced ? 'Monogram panel opened.' : `The monogram panel could not open: ${opened.reason}` }
  })

  on('command.run', { command: 'read' }, async ($, e) => {
    const path = e.args.trim().replace(/^@/, '').replace(/^["']|["']$/g, '')

    if (path === '') {
      return { text: 'Give a file to read, like: /read ~/notes/page.md' }
    }
    let text: string
    try {
      text = await $.fs.read(path)
    } catch (error) {
      return { text: `Could not read ${path}: ${String(error)}` }
    }
    const name = path.split('/').pop() ?? path
    await update($, reading, () => ({ name, text: text.slice(0, 90000) }))
    const opened = await $.ui.open({ id: READ_PANE, title: name, focus: true, backgroundColor: PLUM })

    return { text: opened.isPlaced ? `Opened ${name} in the reading panel.` : `The reading panel could not open: ${opened.reason}` }
  })

  // A quiet plum page for reading files: no art behind the words.
  on('ui.render', { component: 'Pane', requestId: READ_PANE }, async ($, e) => {
    const { Box, Text, Markdown } = $.ui.resolve(e)
    const page = await read($, reading)

    if (page === null) {
      return <Text dimColor>Nothing open yet. Type /read and a file's path.</Text>
    }

    return (
      <Box flexDirection="column" paddingX={2} paddingY={1}>
        <Markdown text={page.text} />
      </Box>
    )
  })

  // The blossom frame behind the whole window.
  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if (e.surface !== 'desktop' && e.surface !== 'mobile') {
      return next(e)
    }

    const { Svg } = $.ui.resolve(e)

    return (
      <Svg
        source={SCENE}
        alt="A gold frame of cherry blossoms on deep plum, a coral starburst above and a castle on a crag below"
        isInteractive
      />
    )
  })

  // The C monogram, in its own side panel: never over the conversation.
  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Image } = $.ui.resolve(e)

    if (picture === undefined) {
      const { base64 } = await $.fs.read(`${$.plugin.root}/assets/monogram-c.png`, { as: 'bytes' })
      picture = base64
    }
    // Fill the whole panel: the desktop keeps the picture's shape and centres it.
    const columns = Math.max(16, Math.min(255, e.props.bodyColumns ?? e.viewport?.columns ?? 40))
    const rows = Math.max(8, Math.min(255, (e.viewport?.rows ?? 40) - 3))

    return (
      <Box flexDirection="column" alignItems="center" justifyContent="center">
        <Image source={{ png: picture }} columns={columns} rows={rows} alt={ALT} />
      </Box>
    )
  })
}
