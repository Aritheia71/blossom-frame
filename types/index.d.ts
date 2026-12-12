export type Reading = { name: string; text: string }

declare module 'claude-code' {
  interface PluginState {
    'blossom-frame': { reading: Shaped<Reading | null> }
  }
}
