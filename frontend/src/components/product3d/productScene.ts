import { Vector3 } from 'three'
import { clamp01, createBakedScene, damp, ease, pop, type Moment, type Parts, type Shot } from '../scene3d/bakedScene'
import shotsJson from './shots.json'
import pivots from './pivots.json'

const shots = shotsJson as unknown as Record<string, Shot>
const M = '/models/product/'

/** The website's blocks in building order: nav, picture, headline, text, three cards, green button */
const BLOCKS = [0, 1, 2, 3, 4, 5, 6, 7].map((i) => `Block_${i}`)
/** Half the height of each block. The hook holds a block by its top edge. */
const HALF = [0.1075, 0.45, 0.2375, 0.0825, 0.3075, 0.3075, 0.3075, 0.1]
const BUTTON = 7
/** Scroll positions where the crane starts and has placed the last block */
const BUILD_FROM = 2.35, SLOT = (2.94 - BUILD_FROM) / BLOCKS.length
/** Hook height when the crane waits, just under its arm and clear of the website */
const PARK = 2.55
/** The cable ends this far above the hook's own origin */
const HOOK_TOP = 0.25
/** A carried block hangs a little in front, so it does not cut through blocks already placed */
const FORWARD = 0.07

/** The sketch: nav, left text, picture, cards. Width and height of each on the notebook page. */
const SKETCH = [
  { name: 'Sketch_0', w: 1.4, h: 0.168 },
  { name: 'Sketch_1', w: 0.7, h: 0.462 },
  { name: 'Sketch_2', w: 0.7, h: 0.462 },
  { name: 'Sketch_3', w: 1.4, h: 0.35 },
]
/** Seconds: wait, time per part, and how much of that is drawing (the rest is moving to the next part) */
const DRAW_WAIT = 0.2, DRAW_STEP = 0.55, DRAW = 0.42
/** "Up" along the leaning page (32 degrees), in three.js coordinates */
const PAGE_UP_Y = 0.848, PAGE_UP_Z = -0.53

const KEYS = ['Key_0', 'Key_1', 'Key_2']
const FALL = 0.32 // seconds a key falls
/** One visitor who tries the prototype, two of the crew */
const PEOPLE = ['P_0', 'P_1', 'P_2']

const mix = (a: number, b: number, t: number) => a + (b - a) * t
/** Smooth 0 to 1 while the scroll goes from a to b */
const between = (c: number, a: number, b: number) => ease(clamp01((c - a) / (b - a)))
/** Timer speed: stopped before a stop, normal at it, fast after it, so skipped moments still finish */
const pace = (c: number, from: number, to: number) => (c < from ? 0 : c > to ? 4 : 1)

export const createProductScene = (canvas: HTMLCanvasElement, maxDpr: number) => createBakedScene(canvas, maxDpr, {
  files: {
    model: `${M}desk.glb`, day: `${M}light-day.webp`, lamps: `${M}light-lamps.webp`, pictures: `${M}pictures.webp`,
    groundDay: `${M}ground-day.webp`, groundLamps: `${M}ground-lamps.webp`,
  },
  pivots,
  stops: ['hero', 'sketch', 'try', 'build', 'keys', 'finale'].map((k) => shots[k]),
  // Left side of the desk, then website and crane, then key rack
  lampsOnAt: [0.45, 2.45, 3.45],
  lampAt: /* glsl */ `float lampAt(vec3 p) {
    float site = smoothstep(-1.15, -0.65, p.x) * smoothstep(-1.55, -1.05, p.y);
    float keys = smoothstep(1.5, 1.85, p.x) * (1.0 - smoothstep(-1.0, -0.6, p.y));
    return mix(mix(uZone[0], uZone[1], site), uZone[2], keys);
  }`,
  animate: (parts: Parts, rest: Record<string, Vector3>) => {
    const show = (name: string, k: number) => { const g = parts[name]; if (g) { g.visible = k > 0.01; g.scale.setScalar(Math.max(0.01, k)) } }
    const stand = (name: string, hop: number, tilt: number) => {
      const g = parts[name]
      if (!g) return
      g.position.y = rest[name].y + hop
      g.rotation.z = tilt
    }

    // Where the hook must be when each block is in place
    const hookX = rest.Hook?.x ?? 0
    const blockX = BLOCKS.map((name) => rest[name]?.x ?? hookX)
    const blockTop = BLOCKS.map((name, i) => (rest[name]?.y ?? PARK - HALF[i]) + HALF[i])

    /** Hang a block from height top, or set it in the frame when top is its own place */
    const hang = (i: number, size: number, top: number) => {
      const name = BLOCKS[i], g = parts[name]
      show(name, size)
      if (!g) return
      g.position.y = top - HALF[i] * size
      g.position.z = rest[name].z + FORWARD * ease(clamp01((top - blockTop[i]) / 0.1))
    }
    /** Shrink or grow a block where it stands */
    const place = (i: number, size: number) => {
      const name = BLOCKS[i], g = parts[name]
      show(name, size)
      if (g) g.position.copy(rest[name])
    }

    // The pencil tip glides after its goal, so it lifts neatly from one part to the next.
    const tip = new Vector3()
    if (rest.Pencil) tip.copy(rest.Pencil)
    let sketchTime = 0, tryTime = 0, keysTime = 0, orderTime = 0

    return ({ time, dt, current: c, near }: Moment) => {
      // Each timer only starts over while its parts are out of the story, so nothing jumps when scrolling back.
      sketchTime = c < 0.4 ? 0 : sketchTime + dt * pace(c, 0.75, 1.3)
      tryTime = c < 1.5 ? 0 : tryTime + dt * pace(c, 1.7, 2.35)
      keysTime = c < 2.6 ? 0 : keysTime + dt * pace(c, 3.7, 4.35)
      orderTime = c < 4.4 ? 0 : orderTime + dt * pace(c, 4.6, 9)
      const opening = 1 - between(c, 0.4, 0.65) // the finished desk of the first scene

      // ---------- Crane and website ----------
      let x = hookX, y = PARK
      if (c < 1.5) {
        // Opening: the green button is lowered into place and lifted again. Then the site is cleared for the story.
        const beat = (time % 8) / 8
        const lift = 0.45 * (1 - ease(clamp01((beat - 0.08) / 0.34)) + ease(clamp01((beat - 0.64) / 0.34)))
        y = blockTop[BUTTON] + lift
        for (let i = 0; i < BUTTON; i++) place(i, 1 - between(c, 0.4 + (BUTTON - i) * 0.035, 0.6 + (BUTTON - i) * 0.035))
        hang(BUTTON, 1 - between(c, 0.4, 0.6), y)
        y = mix(y, PARK, between(c, 0.6, 0.9))
      } else {
        // Building: one block per step of scroll. The hook goes up, moves over, and lowers the next block.
        const steps = Math.max(0, (c - BUILD_FROM) / SLOT)
        const now = Math.min(BLOCKS.length, Math.floor(steps)), u = Math.min(1, steps - now)
        if (now > 0) { x = blockX[now - 1]; y = mix(blockTop[now - 1], PARK, ease(clamp01(u / 0.3))) }
        if (now < BLOCKS.length) {
          x = mix(x, blockX[now], ease(clamp01((u - 0.15) / 0.3)))
          y = mix(y, blockTop[now], ease(clamp01((u - 0.55) / 0.45)))
        }
        for (let i = 0; i < BLOCKS.length; i++) {
          if (i === now) hang(i, ease(clamp01((u - 0.42) / 0.13)), y)
          else place(i, i < now ? 1 : 0)
        }
        // Work done: the empty hook waits above the site and bobs a little.
        y -= between(c, 3, 3.2) * (0.02 + Math.sin(time * 1.5) * 0.02)
      }
      if (parts.Trolley) parts.Trolley.position.x = x
      if (parts.Hook) { parts.Hook.position.x = x; parts.Hook.position.y = y }
      if (parts.Cable) {
        parts.Cable.position.x = x
        parts.Cable.scale.y = Math.max(0.01, rest.Cable.y - y - HOOK_TOP)
      }

      // ---------- Sketch: each part is drawn from left to right under the pencil ----------
      const t = sketchTime - DRAW_WAIT
      for (let i = 0; i < SKETCH.length; i++) {
        const { name, w } = SKETCH[i], g = parts[name]
        if (!g) continue
        const k = Math.max(opening, ease(clamp01((t - i * DRAW_STEP) / DRAW)))
        g.visible = k > 0.01
        g.scale.x = Math.max(0.01, k)
        g.position.x = rest[name].x - (w / 2) * (1 - k)
      }
      if (parts.Pencil) {
        let gx = rest.Pencil.x, gy = rest.Pencil.y, gz = rest.Pencil.z
        let part = Math.max(0, Math.floor(t / DRAW_STEP)), k = clamp01((t - part * DRAW_STEP) / DRAW)
        if (k >= 1) { part++; k = 0 } // on its way to the next part
        const s = sketchTime > 0 && part < SKETCH.length ? SKETCH[part] : undefined
        const from = s && rest[s.name]
        if (s && from) {
          const up = Math.cos(k * Math.PI * 7) * s.h * 0.38 // small strokes up and down
          gx = from.x + s.w * (ease(k) - 0.5)
          gy = from.y + up * PAGE_UP_Y + 0.005
          gz = from.z + up * PAGE_UP_Z + 0.008
        }
        const follow = s ? 22 : 6
        tip.set(damp(tip.x, gx, follow, dt), damp(tip.y, gy, follow, dt), damp(tip.z, gz, follow, dt))
        parts.Pencil.position.copy(tip)
      }

      // ---------- Prototype: a small button, a note, then a big button and a happy note ----------
      const improved = c < 1.5 || tryTime > 2
      if (parts.Proto_0) parts.Proto_0.visible = !improved
      if (parts.Proto_1) parts.Proto_1.visible = improved
      const notes = between(c, 1.5, 1.7)
      show('Note_0', pop(tryTime - 0.7) * notes)
      show('Note_1', pop(tryTime - 2.25) * notes)

      // ---------- Keys drop onto their hooks, swing and settle ----------
      const kept = between(c, 2.6, 2.9)
      for (let i = 0; i < KEYS.length; i++) {
        const name = KEYS[i], g = parts[name]
        const age = keysTime - 0.25 - i * 0.45, landed = Math.max(0, age - FALL)
        const fall = clamp01(age / FALL)
        show(name, Math.max(opening, clamp01(age / 0.12) * kept))
        if (!g) continue
        g.position.y = rest[name].y + (keysTime > 0 ? 0.45 * (1 - fall * fall) : 0)
        g.rotation.z = Math.sin(landed * 9) * 0.3 * Math.exp(-landed * 2.4) + Math.sin(time * 2 + i * 1.3) * (0.012 + 0.05 * near(5))
      }

      // ---------- The first order arrives ----------
      show('Order', pop(orderTime - 0.35) * between(c, 4.4, 4.6))
      if (parts.Order) {
        parts.Order.position.y = rest.Order.y + Math.sin(time * 1.8) * 0.015
        parts.Order.rotation.z = Math.sin(time * 1.4) * 0.015
      }

      // ---------- People: a gentle sway, a small hop now and then, and happy hops at the end ----------
      const party = near(5)
      for (let i = 0; i < 3; i++) {
        const beat = (time * 0.35 + i * 0.37) % 1
        let hop = beat < 0.15 ? Math.sin((beat / 0.15) * Math.PI) * 0.045 * (1 - party) : 0
        let tilt = Math.sin(time * 1.6 + i * 2.1) * 0.03
        hop += Math.abs(Math.sin(time * 4.6 + i * 1.1)) * 0.075 * party
        if (i === 0) {
          // He taps the prototype twice, then hops when the button gets better.
          const there = near(2)
          const tap = tryTime > 0.15 && tryTime < 0.75 ? Math.abs(Math.sin(((tryTime - 0.15) / 0.3) * Math.PI)) : 0
          const glad = tryTime > 2.35 && tryTime < 3.15 ? Math.abs(Math.sin(((tryTime - 2.35) / 0.4) * Math.PI)) : 0
          hop = hop * (1 - there) + (tap * 0.05 + glad * 0.08) * there
          tilt += tap * 0.12 * there // leans towards the phone
        }
        stand(PEOPLE[i], hop, tilt)
      }
    }
  },
})
