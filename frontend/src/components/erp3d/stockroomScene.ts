import { Vector3 } from 'three'
import { clamp01, createBakedScene, ease, pop, type Moment, type Parts, type Shot } from '../scene3d/bakedScene'
import shotsJson from './shots.json'
import pivots from './pivots.json'

const shots = shotsJson as unknown as Record<string, Shot>
const M = '/models/erp/'

/** Register, two spreadsheets, two sticky notes. The ones on top leave the desk first. */
const PAPERS = ['Paper_4', 'Paper_3', 'Paper_0', 'Paper_2', 'Paper_1']
/** Seconds: the mess waits, then one paper after another flies, then the tablet fills */
const PAPER_WAIT = 0.6, PAPER_STEP = 0.28, PAPER_FLY = 0.75
const TAB_AT = PAPER_WAIT + PAPER_STEP * 4 + PAPER_FLY - 0.05
/** A flying paper turns from lying flat to the lean of the tablet (76 degrees) */
const PAPER_TURN = 1.326
/** First scene: one paper flies, grows back at its place, then a short rest before the next */
const HERO_FLY = 1.6, HERO_GROW = 1.9, HERO_DONE = 2.5, HERO_STEP = 3.8

const CUPS = ['Cup_0', 'Cup_1']
/** Seconds after arriving at the stock stop */
const CUP_WAIT = 0.15, CUP_STEP = 0.25, CUP_FLY = 0.85
const RIDE_AT = 1.35, RIDE = 1.9, SCAN_AT = 2.1, COUNT_AT = 2.2, NEXT_AT = 2.9, LOW_AT = 3.1, STOCK_DONE = 3.5

/** The belt, along x: first and last place for a parcel's centre */
const BELT_FROM = -0.75, BELT_LENGTH = 3, BELT_SPEED = 0.35
/** Order 104 waits here for its cups, just left of the gate */
const PACK_X = -0.45
const GATE_X = 0.12
const HALF_PARCEL = 0.22

/** The bill rises along its own lean (7 degrees), in three.js coordinates */
const BILL_DOWN_Y = -0.76 * 0.9925, BILL_DOWN_Z = 0.76 * 0.1219
const PRINT_AT = 0.35, PRINT_STEPS = 5, PRINT_STEP = 0.3
const BILL_DONE = PRINT_AT + PRINT_STEPS * PRINT_STEP

/** Desk clerk, packer, bill counter. Each has one stop where the good news is theirs. */
const PEOPLE = ['P_0', 'P_1', 'P_2']

const mix = (a: number, b: number, t: number) => a + (b - a) * t
/** Smooth 0 to 1 while the scroll goes from a to b */
const between = (c: number, a: number, b: number) => ease(clamp01((c - a) / (b - a)))
/** Timer speed: waits for its stop, then always runs to the end, and runs fast once the visitor moves on */
const pace = (c: number, from: number, to: number, t: number) => (c > to ? 4 : c >= from || t > 0 ? 1 : 0)
/** Two quick happy hops, starting at second `at` */
const cheer = (t: number, at: number) => (t > at && t < at + 0.7 ? Math.abs(Math.sin(((t - at) / 0.35) * Math.PI)) * 0.08 : 0)
/** Place on the endless belt */
const along = (x: number, travel: number) => BELT_FROM + ((x - BELT_FROM + travel) % BELT_LENGTH)
/** Parcels grow at the start of the belt and shrink at its end */
const beltSize = (x: number) => ease(clamp01((x - BELT_FROM) / 0.12)) * ease(clamp01((BELT_FROM + BELT_LENGTH - x) / 0.25))

export const createStockroomScene = (canvas: HTMLCanvasElement, maxDpr: number) => createBakedScene(canvas, maxDpr, {
  files: {
    model: `${M}stockroom.glb`, day: `${M}light-day.webp`, lamps: `${M}light-lamps.webp`, pictures: `${M}pictures.webp`,
    groundDay: `${M}ground-day.webp`, groundLamps: `${M}ground-lamps.webp`,
  },
  pivots,
  stops: ['hero', 'gather', 'stock', 'bill', 'board', 'finale'].map((k) => shots[k]),
  // Desk and cabinet, then shelf and belt, then bill counter, then the owner's board
  lampsOnAt: [0.45, 1.45, 2.45, 3.45],
  lampAt: /* glsl */ `float lampAt(vec3 p) {
    float back = smoothstep(-0.3, 0.7, p.y);
    float edge = mix(-1.3, -2.05, back); // full light up to here, then it fades (the desk clerk stands in the fade)
    float desk = 1.0 - smoothstep(edge, edge + mix(0.55, 0.2, back), p.x);
    float bill = smoothstep(0.25, 0.5, p.x) * (1.0 - smoothstep(-1.3, -1.0, p.y));
    float board = smoothstep(1.08, 1.32, p.x) * smoothstep(-0.25, 0.05, p.y);
    return mix(mix(mix(uZone[1], uZone[0], desk), uZone[2], bill), uZone[3], board);
  }`,
  animate: (parts: Parts, rest: Record<string, Vector3>) => {
    const show = (name: string, k: number) => { const g = parts[name]; if (g) { g.visible = k > 0.01; g.scale.setScalar(Math.max(0.01, k)) } }

    /** A paper on its way to the tablet: u = 0 on the desk, u = 1 inside the tablet */
    const flyPaper = (name: string, u: number, size: number) => {
      const g = parts[name], from = rest[name], to = rest.Tab ?? from
      show(name, size * (1 - ease(clamp01((u - 0.4) / 0.6))))
      if (!g) return
      const e = ease(u), arc = Math.sin(e * Math.PI)
      g.position.set(mix(from.x, to.x, e), mix(from.y, to.y, e) + arc * 0.28, mix(from.z, to.z + 0.02, e) + arc * 0.12)
      g.rotation.x = PAPER_TURN * e
    }
    /** A cup on its way into the waiting parcel: u = 0 on the shelf, u = 1 inside the parcel */
    const flyCup = (name: string, u: number, size: number) => {
      const g = parts[name], from = rest[name], to = rest.Parcel_1 ?? from
      show(name, size * (1 - ease(clamp01((u - 0.6) / 0.4))))
      if (!g) return
      const e = ease(u)
      g.position.set(mix(from.x, PACK_X, e), mix(from.y, to.y + 0.23, e) + Math.sin(e * Math.PI) * 0.3, mix(from.z, to.z, e))
    }

    const next = rest.Parcel_0?.x ?? -0.62 // order 105
    const home = rest.Parcel_1?.x ?? 1.25 // order 104, after its ride

    let heroPaper = 0, heroBeat = HERO_DONE, travel = 0
    let gatherTime = 0, stockTime = 0, billTime = 0, boardTime = 0

    return ({ time, dt, current: c, near }: Moment) => {
      // Each timer only starts over when its parts are already back in their first state, so nothing jumps.
      gatherTime = c < 0.4 ? 0 : gatherTime + dt * pace(c, 0.85, 1.3, gatherTime)
      stockTime = c < 1.5 ? 0 : stockTime + dt * pace(c, 1.8, 2.35, stockTime)
      billTime = c < 2.5 ? 0 : billTime + dt * pace(c, 2.8, 3.35, billTime)
      boardTime = c < 3.5 ? 0 : boardTime + dt * pace(c, 3.8, 4.35, boardTime)
      const opening = 1 - between(c, 0.4, 0.9) // the finished stockroom of the first scene
      const stocked = between(c, 1.5, 1.7) // scrolling back undoes the scan here

      // ---------- Papers fly into the tablet ----------
      // First scene: now and then one paper goes. If the visitor scrolls on, it finishes quickly and no new one starts.
      if (c < 0.25) heroBeat += dt
      else if (heroBeat < HERO_DONE) heroBeat = Math.min(HERO_DONE, heroBeat + dt * 3)
      if (heroBeat >= HERO_STEP) { heroBeat = 0; heroPaper = (heroPaper + 1) % PAPERS.length }
      for (let i = 0; i < PAPERS.length; i++) {
        const u = clamp01((gatherTime - PAPER_WAIT - i * PAPER_STEP) / PAPER_FLY)
        // Scrolling back: a paper shrinks where it is, then grows again on the desk.
        if (gatherTime > 0 && c < 0.6) flyPaper(PAPERS[i], 0, 1 - between(c, 0.4, 0.6))
        else {
          const size = gatherTime > 0 ? between(c, 0.6, 0.8) : 1
          if (u > 0 || i !== heroPaper || heroBeat >= HERO_DONE) flyPaper(PAPERS[i], u, size)
          else if (heroBeat < HERO_FLY) flyPaper(PAPERS[i], heroBeat / HERO_FLY, size)
          else flyPaper(PAPERS[i], 0, size * ease(clamp01((heroBeat - HERO_GROW) / (HERO_DONE - HERO_GROW))))
        }
      }
      show('Tab', Math.max(opening, ease(clamp01((gatherTime - TAB_AT) / 0.35))))

      // ---------- The two sold cups go into the parcel ----------
      for (let i = 0; i < CUPS.length; i++) {
        const u = clamp01((stockTime - CUP_WAIT - i * CUP_STEP) / CUP_FLY)
        if (stockTime <= 0) flyCup(CUPS[i], 0, 1 - opening)
        else if (c < 1.6) flyCup(CUPS[i], 0, 1 - between(c, 1.5, 1.6))
        else flyCup(CUPS[i], u, between(c, 1.6, 1.7))
      }

      // ---------- Belt: a loop at both ends of the page, one ride through the gate in between ----------
      const ridden = stockTime >= STOCK_DONE
      if (c < 0.65 || (ridden && c > 4.4)) travel = (travel + dt * BELT_SPEED) % BELT_LENGTH
      else if (!ridden) travel = 0
      else if (travel > 0) {
        // Back from the last scene: the belt carries on until both parcels are at their resting places.
        travel += dt * 0.9
        if (travel >= BELT_LENGTH) travel = 0
      }
      let x0 = along(next, travel), x1 = along(home, travel), size0 = beltSize(x0), size1 = beltSize(x1)
      if (c < 0.65) {
        const loop = 1 - between(c, 0.4, 0.62)
        size0 *= loop; size1 *= loop
      } else {
        // Order 105 comes onto the belt once 104 is through the gate.
        size0 *= ease(clamp01((stockTime - NEXT_AT) / 0.5)) * stocked
        if (stockTime <= 0) { x1 = PACK_X; size1 = between(c, 0.65, 0.9) }
        else if (c < 1.6) { x1 = PACK_X; size1 = 1 - between(c, 1.5, 1.6) }
        else {
          if (!ridden) { x1 = mix(PACK_X, home, ease(clamp01((stockTime - RIDE_AT) / RIDE))); size1 = 1 }
          size1 *= between(c, 1.6, 1.7)
        }
      }
      show('Parcel_0', size0)
      show('Parcel_1', size1)
      if (parts.Parcel_0) parts.Parcel_0.position.x = x0
      if (parts.Parcel_1) {
        parts.Parcel_1.position.x = x1
        // A small squash as each cup lands
        for (let i = 0; i < CUPS.length; i++) {
          const k = clamp01((stockTime - CUP_WAIT - i * CUP_STEP - CUP_FLY + 0.1) / 0.24)
          parts.Parcel_1.scale.y *= 1 - Math.sin(k * Math.PI) * 0.06
        }
      }

      // ---------- Gate: the light line shows while a parcel passes, and lies on top of the parcel ----------
      if (parts.Beam) {
        const gap = Math.min(size0 > 0.5 ? Math.abs(x0 - GATE_X) : 9, size1 > 0.5 ? Math.abs(x1 - GATE_X) : 9)
        const on = ease(clamp01((0.42 - gap) / 0.1)), thick = 1.3 + Math.sin(time * 14) * 0.4
        parts.Beam.visible = on > 0.01
        parts.Beam.scale.set(thick, thick, Math.max(0.01, on))
        parts.Beam.position.y = rest.Beam.y + (gap < HALF_PARCEL + 0.01 ? 0.162 : 0)
      }
      show('Scan', Math.max(opening, pop(stockTime - SCAN_AT) * stocked))
      show('Count10', Math.max(opening, pop(stockTime - COUNT_AT) * stocked))
      show('Low', pop(stockTime - LOW_AT) * stocked)

      // ---------- The bill prints in short steps ----------
      if (parts.Bill) {
        const steps = Math.min(PRINT_STEPS, Math.max(0, (billTime - PRINT_AT) / PRINT_STEP)), line = Math.floor(steps)
        const printed = (line + ease(clamp01((steps - line) / 0.75))) / PRINT_STEPS
        const up = Math.max(opening, printed * between(c, 2.5, 2.75))
        parts.Bill.visible = up > 0.01
        parts.Bill.position.y = rest.Bill.y + BILL_DOWN_Y * (1 - up)
        parts.Bill.position.z = rest.Bill.z + BILL_DOWN_Z * (1 - up)
      }

      // ---------- The owner's board: the new numbers replace the old ones in one clean switch ----------
      if (parts.Board) {
        const open = Math.max(opening, ease(clamp01((boardTime - 0.5) / 0.55)) * between(c, 3.5, 3.75))
        parts.Board.visible = open > 0.5
      }

      // ---------- People: a gentle sway, a small hop now and then, and happy hops at the end ----------
      const party = near(5)
      for (let i = 0; i < PEOPLE.length; i++) {
        const g = parts[PEOPLE[i]]
        if (!g) continue
        const there = near(i + 1)
        const beat = (time * 0.35 + i * 0.37) % 1
        let hop = beat < 0.15 ? Math.sin((beat / 0.15) * Math.PI) * 0.045 * (1 - party) * (1 - there) : 0
        hop += (i === 0 ? cheer(gatherTime, TAB_AT + 0.3) : i === 1 ? cheer(stockTime, COUNT_AT + 0.15) : cheer(billTime, BILL_DONE)) * there
        hop += Math.abs(Math.sin(time * 4.6 + i * 1.1)) * 0.075 * party
        g.position.y = rest[PEOPLE[i]].y + hop
        g.rotation.z = Math.sin(time * 1.6 + i * 2.1) * 0.03
      }
    }
  },
})
