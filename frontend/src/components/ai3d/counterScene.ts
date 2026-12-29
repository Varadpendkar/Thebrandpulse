import { Vector3 } from 'three'
import { clamp01, createBakedScene, damp, ease, pop, type Moment, type Parts, type Shot } from '../scene3d/bakedScene'
import shotsJson from './shots.json'
import pivots from './pivots.json'

const shots = shotsJson as unknown as Record<string, Shot>
const M = '/models/ai/'

/** Where messages stop on the wire */
const PHONE = -2.3, ROBOT = -1.3, OWNER = 1.75

export const createCounterScene = (canvas: HTMLCanvasElement, maxDpr: number) => createBakedScene(canvas, maxDpr, {
  files: {
    model: `${M}counter.glb`, day: `${M}light-day.webp`, lamps: `${M}light-lamps.webp`, pictures: `${M}pictures.webp`,
    groundDay: `${M}ground-day.webp`, groundLamps: `${M}ground-lamps.webp`,
  },
  pivots,
  stops: ['hero', 'ask', 'check', 'answer', 'owner', 'finale'].map((k) => shots[k]),
  // The counter lights up first, the owner's desk when the bell rings
  lampsOnAt: [0.55, 3.45],
  lampAt: /* glsl */ `float lampAt(vec3 p) { return mix(uZone[0], uZone[1], smoothstep(0.5, 1.6, p.x)); }`,
  animate: (parts: Parts, rest: Record<string, Vector3>) => {
    const show = (name: string, k: number) => { const g = parts[name]; if (g) { g.visible = k > 0.01; g.scale.setScalar(Math.max(0.01, k)) } }
    const slips: Record<string, { x: number; tilt: number }> = {}
    /** Slide a message along the wire. It swings a little when it moves. */
    const slide = (name: string, x: number, size: number, time: number, dt: number) => {
      show(name, size)
      const g = parts[name], s = (slips[name] ??= { x, tilt: 0 })
      if (!g) return
      const speed = size > 0.02 && dt > 0 ? (x - s.x) / dt : 0
      s.x = x
      s.tilt = damp(s.tilt, Math.max(-0.22, Math.min(0.22, -speed * 0.12)), 7, dt)
      g.position.x = x
      g.rotation.z = s.tilt + Math.sin(time * 1.4 + rest[name].x) * 0.012
    }
    let turn = 0, nod = 0, ownerTime = 0

    return ({ time, dt, current: c, near }: Moment) => {
      // Opening: the question and the answer take turns by themselves.
      const idle = c < 0.45, beat = time % 7
      let q0 = 0, q0x = ROBOT, a0 = 0, a0x = ROBOT, q1 = 0, q1x = OWNER, a1 = 0, a1x = OWNER, phone = 0
      if (idle) {
        const out = 1 - ease(clamp01((c - 0.25) / 0.2))
        q0 = pop(beat - 0.2) * (1 - ease(clamp01((beat - 3) / 0.3))) * out
        q0x = PHONE + (ROBOT - PHONE) * ease(clamp01((beat - 0.3) / 1.3))
        a0 = pop(beat - 3.3) * (1 - ease(clamp01((beat - 6.4) / 0.4))) * out
        a0x = ROBOT + (PHONE - ROBOT) * ease(clamp01((beat - 4.6) / 1.3))
        phone = beat > 5.8 ? 1 : 0
      } else {
        // The story follows the scroll.
        q0 = clamp01((c - 0.45) / 0.12) * (1 - ease(clamp01((c - 1.35) / 0.2)))
        q0x = PHONE + (ROBOT - PHONE) * ease(clamp01((c - 0.5) / 0.45))
        a0 = ease(clamp01((c - 2.4) / 0.2)) * (1 - ease(clamp01((c - 3.2) / 0.2)))
        a0x = -0.75 + (ROBOT + 0.75) * ease(clamp01((c - 2.55) / 0.42))
        ownerTime = near(4) > 0.9 ? ownerTime + dt : 0
        const replied = c > 4.12 || ownerTime > 3.2
        q1 = ease(clamp01((c - 3.25) / 0.15)) * (replied ? 0 : 1)
        q1x = -0.6 + (OWNER + 0.6) * ease(clamp01((c - 3.35) / 0.55))
        a1 = replied ? (c > 4.12 ? 1 : pop(ownerTime - 3.2)) : 0
        a1x = OWNER + (ROBOT - OWNER) * ease(clamp01((c - 4.2) / 0.7))
        phone = c < 2.92 ? 0 : c < 3.25 ? 1 : c < 4.88 ? 2 : 3
      }
      slide('Slip_Q0', q0x, q0, time, dt); slide('Slip_A0', a0x, a0, time, dt)
      slide('Slip_Q1', q1x, q1, time, dt); slide('Slip_A1', a1x, a1, time, dt)
      for (let i = 0; i < 4; i++) if (parts[`Phone_${i}`]) parts[`Phone_${i}`].visible = i === phone

      // Checking: the row lights up in the price list, then the stock card lifts out of the drawer.
      show('Row_Hi', ease(clamp01((c - 1.55) / 0.15)) * (1 - ease(clamp01((c - 2.6) / 0.15))) > 0.5 ? 1 : 0)
      const pick = ease(clamp01((c - 1.6) / 0.36)) * (1 - ease(clamp01((c - 2.3) / 0.3)))
      if (parts.Pick) { parts.Pick.position.y = rest.Pick.y + pick * 0.3; parts.Pick.visible = pick > 0.02 }

      // The robot looks at whatever is happening.
      const checking = near(2) > 0.5
      const lookAt = idle ? (beat > 0.6 && beat < 3 ? -0.3 : 0) : checking ? (Math.sin(time * 1.1) > 0 ? -0.42 : 0.5) : near(4) > 0.4 ? 0.55 : near(1) > 0.4 ? -0.38 : near(3) > 0.5 ? -0.12 : 0
      turn = damp(turn, lookAt, 4, dt); nod = damp(nod, checking ? 0.2 : 0, 4, dt)
      parts.Bot_Head?.rotation.set(nod + Math.sin(time * 1.3) * 0.02, turn + Math.sin(time * 0.7) * 0.04, Math.sin(time * 0.9) * 0.02 - turn * 0.1)
      if (parts.Bot_ArmR) parts.Bot_ArmR.rotation.z = Math.sin(time * 5) * 0.1 * (c < 0.5 ? 1 - c * 2 : near(3) * 0.8)

      // The owner's bell rings when the message gets there.
      if (parts.Owner_Bell) {
        const t = ownerTime % 6
        parts.Owner_Bell.rotation.z = ownerTime > 0 ? Math.sin(t * 34) * 0.12 * Math.exp(-t * 3) : 0
        parts.Owner_Bell.position.y = rest.Owner_Bell.y + (ownerTime > 0 ? Math.abs(Math.sin(t * 17)) * 0.018 * Math.exp(-t * 3) : 0)
      }
    }
  },
})
