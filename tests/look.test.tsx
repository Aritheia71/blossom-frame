import { expect, test } from 'claude-code/testing'

import { makeColors } from '../hooks/make-colors.js'

test('the palette paints on Desktop', async () => {
  const { problems } = makeColors({
    label: 'Claude Blossom',
    only: 'dark',
    roles: { accent: '#ec8562', danger: '#e0566a', success: '#8fbf7a', warning: '#e8b25c', pro: '#c58ad6' },
    dark: {
      gray: {
        anchors: {
          'surface-0': '#1a0b11',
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
  expect(problems.filter(line => line.startsWith("Desktop won't paint"))).toEqual([])
})

test('the monogram panel draws the C', async ($, on) => {
  const PIXEL = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=='
  const asked: string[] = []
  on('fs.read', (_, e) => {
    asked.push(String((e as { path?: string }).path))
    return { value: { base64: PIXEL } } as never
  })
  const ui = await $.ui.mount({ plugin: 'blossom-frame', surface: 'desktop', component: 'Pane', requestId: 'monogram',
    props: { title: 'Claude', isFocused: false, bodyColumns: 40, placement: 'dock' } } as never)
  expect(await ui.find({ type: 'Image' })).toBeDefined()
  expect(asked.some(path => path.endsWith('/assets/monogram-c.png'))).toBe(true)
  await ui.unmount()
})


test('/read shows a file in the reading panel', async ($, on) => {
  on('fs.read', () => ({ value: '# Templates\n\nTwo files per task.' }) as never)
  on('ui.open', () => ({ value: { isPlaced: true } }) as never)
  const ran = await $.command.run({ command: 'read', args: '@"/tmp/templates.md"' } as never)
  expect(JSON.stringify(ran)).toContain('templates.md')
  const ui = await $.ui.mount({ plugin: 'blossom-frame', surface: 'desktop', component: 'Pane', requestId: 'reading',
    props: { title: 'templates.md', isFocused: true, bodyColumns: 60, placement: 'dock' } } as never)
  const md = await ui.find({ type: 'Markdown' })
  expect(JSON.stringify(md)).toContain('Two files per task.')
  await ui.unmount()
})

async function startIn($: any, on: any, surfaces: string[]) {
  const opened: string[] = []
  const said: string[] = []
  on('session.surfaces', () => ({ value: surfaces }) as never)
  on('theme.set', () => ({ value: { isDrawn: false, reason: 'no app draws themes here' } }) as never)
  on('command.register', () => ({ value: {} }) as never)
  on('ui.open', (_: unknown, e: { id: string }) => {
    opened.push(e.id)
    return { value: { isPlaced: true } } as never
  })
  on('ui.status', (_: unknown, e: unknown) => {
    said.push(JSON.stringify(e))
    return { value: {} } as never
  })
  on('ui.log', (_: unknown, e: unknown) => {
    said.push(JSON.stringify(e))
    return { value: {} } as never
  })
  on('session.start', (_: unknown, e: { cwd: string }) => ({ cwd: e.cwd }))
  await $.session.start({ cwd: '/', surface: surfaces[0], isInteractive: true })
  return { opened, said }
}

test('in VS Code the theme stays silent and opens no panel', async ($, on) => {
  const { opened, said } = await startIn($, on, ['vscode'])
  expect(opened).toEqual([])
  expect(said).toEqual([])
})

test('in the desktop app the monogram panel opens', async ($, on) => {
  const { opened, said } = await startIn($, on, ['desktop'])
  expect(opened).toEqual(['monogram'])
  expect(said).toEqual([])
})
