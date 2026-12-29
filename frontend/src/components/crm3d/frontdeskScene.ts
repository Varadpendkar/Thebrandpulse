import { Vector3 } from 'three'
import { clamp01, createBakedScene, ease, pop, type Moment, type Parts, type Shot } from '../scene3d/bakedScene'
import shotsJson from './shots.json'
import pivots from './pivots.json'

const shots = shotsJson as unknown as Record<string, Shot>
const M = '/models/crm/'

const MESSAGES = ['Msg_0', 'Msg_1', 'Msg_2', 'Msg_3']
/** Heights of a message card's centre: under the channel sign, touching the slot, hidden inside the box */
const TOP = 1.95, SLOT = 0.975, INSIDE = 0.68
/** Seconds: the messages wait, then drop one after another. Each falls, settles at the slot and goes in. */
const DROP_WAIT = 0.3, DROP_STEP = 0.42, FALL = 0.38, SETTLE = 0.2, GO_IN = 0.22
const COUNT_AT = DROP_WAIT + DROP_STEP * 3 + FALL + SETTLE + GO_IN
/** First and last scene: seconds for one message to go all the way round */
const LOOP = 7.2

const LINES = ['Line_0', 'Line_1', 'Line_2']
const LINE_WAIT = 0.35, LINE_STEP = 0.4, LINE_SLIDE = 0.5
const LINES_DONE = LINE_WAIT + LINE_STEP * 2 + LINE_SLIDE
/** A note starts this far to the left. It also starts small, so it never leaves the card. */
const LINE_SHIFT = 0.3

const RING_AT = 0.5, RING = 2.4, REMIND_AT = 0.6, QUOTE_AT = 1.6, YES_AT = 2.8

/** Width of one column on the board */
const COLUMN = 295.5 * (3.3 / 1200)
/** Seconds: the deal lifts, makes three moves with a pause after each, settles, then turns into "Won" */
const LIFT_AT = 0.3, LIFT = 0.25, MOVE_AT = 0.55, MOVE_STEP = 0.8, MOVE = 0.5
const LAND_AT = MOVE_AT + MOVE_STEP * 2 + MOVE + 0.1
const WON_AT = LAND_AT + LIFT + 0.05
const LIFT_HEIGHT = 0.1

/** Staff at the inbox, Meera, staff at the board */
const PEOPLE = ['P_0', 'P_1', 'P_2']
const HOP = 0.35

const mix = (a: number, b: number, t: number) => a + (b - a) * t
/** Smooth 0 to 1 while the scroll goes from a to b */
const between = (c: number, a: number, b: number) => ease(clamp01((c - a) / (b - a)))
/** Timer speed: waits for its stop, then always runs to the end, and runs fast once the visitor moves on */
const pace = (c: number, from: number, to: number, t: number) => (c > to ? 4 : c >= from || t > 0 ? 1 : 0)
/** Quick happy hops, starting at second `at` */
const cheer = (t: number, at: number, count: number) => (t > at && t < at + HOP * count ? Math.abs(Math.sin(((t - at) / HOP) * Math.PI)) * 0.08 : 0)
/** 0 to 1 and back to 0, starting at second `at` */
const bump = (t: number, at: number, length: number) => Math.sin(clamp01((t - at) / length) * Math.PI)

/** Height of a message, t seconds after it lets go */
const dropHeight = (t: number) => {
  if (t <= 0) return TOP
  if (t < FALL) return mix(TOP, SLOT, (t / FALL) * (t / FALL))
  if (t < FALL + SETTLE) return SLOT + bump(t, FALL, SETTLE) * 0.03
  return mix(SLOT, INSIDE, ease(clamp01((t - FALL - SETTLE) / GO_IN)))
}
/** Height of a message in the slow loop, u = 0 to 1: a calm slide, a short rest at the slot, then in */
const loopHeight = (u: number) => (u < 0.86 ? mix(TOP, SLOT, ease(clamp01((u - 0.08) / 0.75))) : mix(SLOT, INSIDE, ease(clamp01((u - 0.86) / 0.08))))
/** A lively swing that dies away */
const ring = (t: number) => (t > 0 && t < RING ? Math.sin(t * 13) * 0.4 * Math.exp(-t * 1.8) * (1 - t / RING) : 0)

export const createFrontdeskScene = (canvas: HTMLCanvasElement, maxDpr: number) => createBakedScene(canvas, maxDpr, {
  files: {
    model: `${M}frontdesk.glb`, day: `${M}light-day.webp`, lamps: `${M}light-lamps.webp`, pictures: `${M}pictures.webp`,
    groundDay: `${M}ground-day.webp`, groundLamps: `${M}ground-lamps.webp`,
  },
  pivots,
  stops: ['hero', 'catch', 'card', 'follow', 'board', 'finale'].map((k) => shots[k]),
  // Inbox, then Meera's card, then bell and phone, then the board
  lampsOnAt: [0.45, 1.45, 2.45, 3.45],
  lampAt: /* glsl */ `float lampAt(vec3 p) {
    float inbox = 1.0 - smoothstep(-0.75, -0.5, p.x); // the staff member at x = -0.82 belongs to the inbox
    float follow = smoothstep(0.85, 1.2, p.x) * (1.0 - smoothstep(-0.7, -0.3, p.y));
    float board = smoothstep(-0.3, 0.1, p.y);
    return mix(mix(mix(uZone[1], uZone[0], inbox), uZone[2], follow), uZone[3], board);
  }`,
  animate: (parts: Parts, rest: Record<string, Vector3>) => {
    const show = (name: string, k: number) => { const g = parts[name]; if (g) { g.visible = k > 0.01; g.scale.setScalar(Math.max(0.01, k)) } }

    let loopTime = 0, catchTime = 0, cardTime = 0, followTime = 0, boardTime = 0

    return ({ time, dt, current: c, near }: Moment) => {
      // Each timer only starts over when its parts are already back in their first state, so nothing jumps.
      catchTime = c < 0.4 ? 0 : catchTime + dt * pace(c, 0.85, 1.3, catchTime)
      cardTime = c < 1.5 ? 0 : cardTime + dt * pace(c, 1.8, 2.35, cardTime)
      followTime = c < 2.5 ? 0 : followTime + dt * pace(c, 2.8, 3.35, followTime)
      boardTime = c < 3.5 ? 0 : boardTime + dt * pace(c, 3.8, 4.35, boardTime)
      const opening = 1 - between(c, 0.4, 0.9) // the finished desk of the first scene
      const noted = between(c, 1.5, 1.7), followed = between(c, 2.5, 2.75) // scrolling back undoes these stops here

      // ---------- Messages: a slow loop at both ends of the page, one drop each in between ----------
      const looping = c < 0.65 || c > 4.4
      if (looping) loopTime = (loopTime + dt) % LOOP
      const loopSize = c < 0.65 ? 1 - between(c, 0.4, 0.62) : between(c, 4.4, 4.7)
      const dropSize = between(c, 0.65, 0.85) * (1 - between(c, 4.2, 4.4))
      for (let i = 0; i < MESSAGES.length; i++) {
        const u = (loopTime / LOOP + i * 0.25) % 1
        const y = looping ? loopHeight(u) : dropHeight(catchTime - DROP_WAIT - i * DROP_STEP)
        const size = looping ? loopSize * ease(clamp01(u / 0.08)) : dropSize
        show(MESSAGES[i], y > INSIDE + 0.001 ? size : 0) // out of sight once it is in the box
        const g = parts[MESSAGES[i]]
        if (g) g.position.y = y
      }
      // The count changes from 0 to 4 in one clean switch, with a tiny bounce.
      show('Inbox', looping || catchTime >= COUNT_AT ? 1 + bump(catchTime, COUNT_AT, 0.3) * 0.045 : 0)

      // ---------- Three notes fill in on Meera's card ----------
      for (let i = 0; i < LINES.length; i++) {
        const k = Math.max(opening, ease(clamp01((cardTime - LINE_WAIT - i * LINE_STEP) / LINE_SLIDE)) * noted)
        show(LINES[i], k)
        const g = parts[LINES[i]]
        if (g) g.position.x = rest[LINES[i]].x - LINE_SHIFT * (1 - k)
      }

      // ---------- Bell, reminder and chat ----------
      if (parts.Bell) {
        // It swings right-and-front to left-and-back, so it stays clear of its post and the phone.
        const swing = Math.sin(time * 1.7) * 0.015 + ring(followTime - RING_AT) * followed
        parts.Bell.rotation.z = swing
        parts.Bell.rotation.x = -swing
      }
      show('Remind', pop(followTime - REMIND_AT) * followed * (1 - between(c, 3.4, 3.7)))
      show('Bubble_0', Math.max(opening, followed)) // her question is there before the visitor arrives
      show('Bubble_1', Math.max(opening, pop(followTime - QUOTE_AT) * followed))
      show('Bubble_2', Math.max(opening, pop(followTime - YES_AT) * followed))

      // ---------- Meera's deal: "Won" in the first scene, back to "New", then across the board ----------
      let column = 0, size = 1, lift = 0, won = false
      if (c < 0.65) { column = 3; size = 1 - between(c, 0.4, 0.6); won = true }
      else if (boardTime <= 0) size = between(c, 0.65, 0.9)
      else if (c < 3.6) size = 1 - between(c, 3.5, 3.6) // scrolling back: it shrinks in "Won" and grows again in "New"
      else {
        for (let i = 0; i < 3; i++) column += ease(clamp01((boardTime - MOVE_AT - i * MOVE_STEP) / MOVE))
        lift = LIFT_HEIGHT * ease(clamp01((boardTime - LIFT_AT) / LIFT)) * (1 - ease(clamp01((boardTime - LAND_AT) / LIFT)))
        won = boardTime >= WON_AT
        size = between(c, 3.6, 3.75) * (1 + bump(boardTime, WON_AT, 0.35) * 0.08)
      }
      const shiftX = (column - 3) * COLUMN
      show('Deal', size)
      show('DealWon', won ? size : 0)
      if (parts.Deal) { parts.Deal.position.x = rest.Deal.x + shiftX; parts.Deal.position.z = rest.Deal.z + lift }
      if (parts.DealWon) { parts.DealWon.position.x = rest.DealWon.x + shiftX; parts.DealWon.position.z = rest.DealWon.z + lift }

      // ---------- People: a gentle sway, a small hop now and then, and happy hops at the good news ----------
      const party = near(5)
      for (let i = 0; i < PEOPLE.length; i++) {
        const g = parts[PEOPLE[i]]
        if (!g) continue
        const there = i === 0 ? near(1) : i === 1 ? Math.max(near(2), near(3)) : near(4)
        const beat = (time * 0.35 + i * 0.37) % 1
        let hop = beat < 0.15 ? Math.sin((beat / 0.15) * Math.PI) * 0.045 * (1 - party) * (1 - there) : 0
        if (i === 0) hop += cheer(catchTime, COUNT_AT + 0.1, 2) * near(1)
        else if (i === 1) hop += cheer(cardTime, LINES_DONE + 0.05, 1) * near(2) + cheer(followTime, YES_AT + 0.15, 2) * near(3)
        else hop += cheer(boardTime, WON_AT + 0.1, 2) * near(4)
        hop += Math.abs(Math.sin(time * 4.6 + i * 1.1)) * 0.075 * party
        g.position.y = rest[PEOPLE[i]].y + hop
        g.rotation.z = Math.sin(time * 1.6 + i * 2.1) * 0.03
      }
    }
  },
})
