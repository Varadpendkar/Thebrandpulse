import { Vector3 } from 'three'
import { clamp01, createBakedScene, ease, pop, type Moment, type Parts, type Shot } from '../scene3d/bakedScene'
import shotsJson from './shots.json'
import pivots from './pivots.json'

const shots = shotsJson as unknown as Record<string, Shot>
const M = '/models/consulting/'

const ARROWS = ['Arrow_0', 'Arrow_1', 'Arrow_2', 'Arrow_3', 'Arrow_4']
/** Full turns and seconds for each arrow. Whole turns, so every arrow ends exactly facing the viewer. */
const TURNS = [1, -1, 2, -2, 2]
const SPIN = [1.1, 1.4, 1.7, 2.0, 2.3]
const GOAL_AT = 2.2, ASK_DONE = 3.1

const STEPS = ['Step_1', 'Step_2', 'Step_3']
/** Seconds: the tag shows the problem, the three steps shrink away, then the form grows in the free space */
const STUCK_AT = 0.6, STUCK_OFF = 1.7
const SHRINK_AT = 1.8, SHRINK_STEP = 0.13, SHRINK = 0.3
const FORM_AT = SHRINK_AT + SHRINK_STEP * 2 + SHRINK, FORM_GROW = 0.55
const TITLE_AT = FORM_AT + 0.25

/** Scale: half the beam, how far the hooks sit below its centre, and the settled tilt (the big app is heavier) */
const ARM = 0.82, HANG = 0.03, TILT = 9 * (Math.PI / 180)
const LET_GO_AT = 0.25, FITS_AT = 1.8
/** Spring speed, and how quickly the swing dies away: 1 = no swing at all */
const SWING_SPEED = 4.8, LIVELY = 0.2, CALM = 1

const FLAGS = ['Flag_0', 'Flag_1', 'Flag_2']
/** Seconds: each flag comes up as the walker lands on its step */
const FLAG_AT = [0.5, 1.25, 2.0], FLAG_GROW = 0.5
/** A flag starts this much lower, close to its step */
const FLAG_LOW = 0.42
const JUMP = 0.5, JUMP_EARLY = 0.4
/** From one step to the next */
const STEP_X = 0.94, STEP_UP = 0.32
/** First scene: seconds for one slow climb, and when the walker jumps, fades out and is gone */
const CLIMB = 5.4, CLIMB_1 = 1.4, CLIMB_2 = 2.8, CLIMB_OUT = 4.3

const KEEP_AT = 0.3
const HOP = 0.35

/** Smooth 0 to 1 while the scroll goes from a to b */
const between = (c: number, a: number, b: number) => ease(clamp01((c - a) / (b - a)))
/** Timer speed: waits for its stop, then always runs to the end, and runs fast once the visitor moves on */
const pace = (c: number, from: number, to: number, t: number) => (c > to ? 4 : c >= from || t > 0 ? 1 : 0)
/** Two quick happy hops, starting at second `at` */
const cheer = (t: number, at: number) => (t > at && t < at + HOP * 2 ? Math.abs(Math.sin(((t - at) / HOP) * Math.PI)) * 0.08 : 0)
/** Turned part of a spin: a quick start, then a long, soft slowing down */
const spin = (u: number) => 1 - (1 - u) * (1 - u) * (1 - u) * (1 + 3 * u)
/** Height while jumping up one step. It rises early, so the feet clear the edge. */
const jumpUp = (u: number) => STEP_UP * u + 1.04 * u * (1 - u)

export const createPlanroomScene = (canvas: HTMLCanvasElement, maxDpr: number) => createBakedScene(canvas, maxDpr, {
  files: {
    model: `${M}planroom.glb`, day: `${M}light-day.webp`, lamps: `${M}light-lamps.webp`, pictures: `${M}pictures.webp`,
    groundDay: `${M}ground-day.webp`, groundLamps: `${M}ground-lamps.webp`,
  },
  pivots,
  stops: ['hero', 'ask', 'process', 'fit', 'plan', 'finale'].map((k) => shots[k]),
  // Signpost, then the board, then the scale and the written plan, then the three steps
  lampsOnAt: [0.45, 1.45, 2.45, 3.45],
  lampAt: /* glsl */ `float lampAt(vec3 p) {
    float back = smoothstep(-0.32, -0.08, p.y);
    float sign = 1.0 - smoothstep(-0.93, -0.79, p.x); // the adviser at x = -0.72 belongs to the scale
    float steps = smoothstep(-0.05, 0.13, p.x);
    return mix(mix(uZone[2], uZone[0], sign), mix(uZone[1], uZone[3], steps), back);
  }`,
  animate: (parts: Parts, rest: Record<string, Vector3>) => {
    const show = (name: string, k: number) => { const g = parts[name]; if (g) { g.visible = k > 0.01; g.scale.setScalar(Math.max(0.01, k)) } }
    /** Hang a part on one end of the beam: side -1 = left, 1 = right */
    const hang = (name: string, side: number, angle: number, from: number) => {
      const g = parts[name]
      if (!g) return
      g.position.x = rest[name].x + side * ARM * (Math.cos(angle) - Math.cos(from)) + HANG * (Math.sin(angle) - Math.sin(from))
      g.position.y = rest[name].y + side * ARM * (Math.sin(angle) - Math.sin(from)) - HANG * (Math.cos(angle) - Math.cos(from))
    }

    let askTime = 0, processTime = 0, fitTime = 0, planTime = 0, keepTime = 0
    let climbTime = 0.5 // the walker is already there when the page opens
    let tilt = TILT, tiltSpeed = 0

    return ({ time, dt, current: c, near }: Moment) => {
      // Each timer only starts over when its parts are already back in their first state, so nothing jumps.
      // The arrows first finish their turn, quickly, if the visitor goes back while they spin.
      if (c < 0.4 && askTime >= ASK_DONE) askTime = 0
      else askTime += dt * (c < 0.6 && askTime > 0 ? 4 : pace(c, 0.85, 1.3, askTime))
      processTime = c < 1.5 ? 0 : processTime + dt * pace(c, 1.8, 2.35, processTime)
      fitTime = c < 2.5 ? 0 : fitTime + dt * pace(c, 2.8, 3.35, fitTime)
      planTime = c < 3.5 ? 0 : planTime + dt * pace(c, 3.8, 4.35, planTime)
      keepTime = c < 4.5 ? 0 : keepTime + dt * pace(c, 4.8, 9, keepTime)
      const party = near(5)

      // ---------- Signpost: a gentle sway at both ends of the page, a wild spin at its own stop ----------
      const sway = Math.max(1 - between(c, 0.4, 0.85), between(c, 4.3, 4.8)) * 0.09
      for (let i = 0; i < ARROWS.length; i++) {
        const g = parts[ARROWS[i]]
        if (!g) continue
        const u = clamp01(askTime / SPIN[i])
        const turned = u < 1 ? spin(u) * TURNS[i] * Math.PI * 2 : 0 // a finished whole turn is the rest pose
        g.rotation.y = turned + Math.sin(time * (0.8 + i * 0.13) + i * 1.7) * sway
      }
      show('Goal', pop(askTime - GOAL_AT) * between(c, 0.4, 0.6) * Math.max(1 - between(c, 1.4, 1.7), between(c, 4.3, 4.7))) // away in the middle, back at the end

      // ---------- Board: three steps make room for one form ----------
      // The form and the steps share one place, so one is always gone before the other grows.
      const firstForm = 1 - between(c, 0.4, 0.62)
      const stepsBack = c < 1.5 ? between(c, 0.65, 0.9) : 1 - between(c, 1.5, 1.6) // scrolling back brings them again
      for (let i = 0; i < STEPS.length; i++) {
        const left = 1 - ease(clamp01((processTime - SHRINK_AT - i * SHRINK_STEP) / SHRINK))
        show(STEPS[i], c < 1.5 ? stepsBack : Math.max(stepsBack, left))
      }
      show('Form', Math.max(firstForm, ease(clamp01((processTime - FORM_AT) / FORM_GROW)) * between(c, 1.6, 1.7)))
      show('Title', c < 0.62 || (processTime >= TITLE_AT && c >= 1.6) ? 1 : 0)
      show('Stuck', pop(processTime - STUCK_AT) * (1 - ease(clamp01((processTime - STUCK_OFF) / 0.25))) * between(c, 1.5, 1.7))

      // ---------- Scale: held level until its own stop, then let go ----------
      const free = c < 0.5 || fitTime >= LET_GO_AT
      const goal = free ? TILT + Math.sin(time * 1.1) * 0.01 : 0
      const drag = 2 * SWING_SPEED * (fitTime >= LET_GO_AT ? LIVELY : CALM)
      // Small sub-steps keep the spring steady on slow devices.
      const slices = Math.max(1, Math.ceil(Math.min(dt, 0.1) / 0.01)), h = Math.min(dt, 0.1) / slices
      for (let i = 0; i < slices; i++) {
        tiltSpeed += ((goal - tilt) * SWING_SPEED * SWING_SPEED - tiltSpeed * drag) * h
        tilt += tiltSpeed * h
      }
      if (parts.Beam) parts.Beam.rotation.z = tilt
      hang('PanL', -1, tilt, 0)
      hang('PanR', 1, tilt, 0)
      hang('Fits', 1, tilt, TILT) // the tag was modelled for the settled scale
      show('Fits', pop(fitTime - FITS_AT) * between(c, 2.5, 2.7))

      // ---------- Now, Next, Later ----------
      const firstFlags = 1 - between(c, 0.4, 0.6), flagsStay = between(c, 3.5, 3.7)
      for (let i = 0; i < FLAGS.length; i++) {
        const k = Math.max(firstFlags, pop((planTime - FLAG_AT[i]) * (0.35 / FLAG_GROW)) * flagsStay)
        show(FLAGS[i], k)
        const g = parts[FLAGS[i]]
        if (g) g.position.y = rest[FLAGS[i]].y - FLAG_LOW * (1 - k)
      }

      // ---------- The walker: a slow climb in the first scene, later one jump for each flag ----------
      const walker = parts.P_2
      if (walker) {
        let a = 0, b = 0, hop = 0, size = 1 // a and b: the jumps to the second and third step, 0 to 1
        if (c < 0.65) {
          climbTime = (climbTime + dt) % CLIMB
          a = clamp01((climbTime - CLIMB_1) / JUMP)
          b = clamp01((climbTime - CLIMB_2) / JUMP)
          size = ease(clamp01(climbTime / 0.4)) * (1 - ease(clamp01((climbTime - CLIMB_OUT) / 0.5))) * (1 - between(c, 0.4, 0.62))
        } else if (planTime <= 0) size = between(c, 0.65, 0.9)
        else if (c < 3.6) size = 1 - between(c, 3.5, 3.6) // scrolling back: shrinks above and grows again on the first step
        else {
          const first = clamp01((planTime - FLAG_AT[0] + JUMP_EARLY) / JUMP)
          hop = first * (1 - first) * 0.6
          a = clamp01((planTime - FLAG_AT[1] + JUMP_EARLY) / JUMP)
          b = clamp01((planTime - FLAG_AT[2] + JUMP_EARLY) / JUMP)
          size = between(c, 3.6, 3.7)
        }
        hop += Math.abs(Math.sin(time * 4.6 + 2.2)) * 0.075 * party
        show('P_2', size)
        walker.position.x = rest.P_2.x + STEP_X * (ease(a) + ease(b))
        walker.position.y = rest.P_2.y + jumpUp(a) + jumpUp(b) + hop
        walker.rotation.z = Math.sin(time * 1.6 + 4.2) * 0.03
      }

      show('Keep', pop(keepTime - KEEP_AT) * between(c, 4.5, 4.7))

      // ---------- The other two: a gentle sway, a small hop now and then, and happy hops at the good news ----------
      for (let i = 0; i < 2; i++) {
        const name = i === 0 ? 'P_0' : 'P_1', g = parts[name]
        if (!g) continue
        const there = near(i + 1)
        const beat = (time * 0.35 + i * 0.37) % 1
        let hop = beat < 0.15 ? Math.sin((beat / 0.15) * Math.PI) * 0.045 * (1 - party) * (1 - there) : 0
        hop += (i === 0 ? cheer(askTime, GOAL_AT + 0.15) : cheer(processTime, TITLE_AT + 0.1)) * there
        hop += Math.abs(Math.sin(time * 4.6 + i * 1.1)) * 0.075 * party
        g.position.y = rest[name].y + hop
        g.rotation.z = Math.sin(time * 1.6 + i * 2.1) * 0.03
      }
    }
  },
})
