import { Vector3 } from 'three'
import { clamp01, createBakedScene, damp, ease, pop, type Parts, type Moment, type Shot } from '../scene3d/bakedScene'
import shotsJson from './shots.json'
import pivots from './pivots.json'
import { ZONES, ZONE_IDS } from './zones'

const shots = shotsJson as unknown as Record<string, Shot>
const lidNormal = new Vector3(0, 0.225, 0.974)

const lampAt = /* glsl */ `
  float lampAt(vec3 p) {
    float street = 1.0 - smoothstep(-1.75, -1.15, p.y);
    float up = smoothstep(2.5, 2.75, p.z);
    float r = smoothstep(0.8, 1.05, p.x);
    float a = smoothstep(-2.0, -0.75, p.x), b = smoothstep(0.8, 1.9, p.x);
    float inside = mix(mix(uZone[1], uZone[2], r), mix(mix(uZone[4], uZone[3], a), uZone[5], b), up);
    return mix(inside, uZone[0], street);
  }`

export const createShopScene = (canvas: HTMLCanvasElement, maxDpr: number) => createBakedScene(canvas, maxDpr, {
  files: {
    model: '/models/shop.glb', day: '/models/light-day.webp', lamps: '/models/light-lamps.webp', pictures: '/models/pictures.webp',
    groundDay: '/models/ground-day.webp', groundLamps: '/models/ground-lamps.webp',
  },
  pivots,
  // Camera stops while scrolling: hero, six areas, whole shop at night
  stops: ['hero', ...ZONE_IDS, 'finale'].map((k) => shots[k]),
  lampsOnAt: [0.55, 1.55, 2.55, 3.55, 4.55, 5.55],
  lampAt,
  anchors: ZONES.map((z) => z.anchor),
  animate: (parts: Parts, rest: Record<string, Vector3>) => {
    const bell = { t: 99, armed: true }

    let look = 0
    const setPart = (name: string, k: number) => { const g = parts[name]; if (g) { g.visible = k > 0.01; g.scale.setScalar(Math.max(0.01, k)) } }

    return ({ time, dt, current, near }: Moment) => {
      // AI: a question pops up, the robot looks at it, then answers. The third one goes to the owner.
      const ai = ease(Math.min(1, near(2) * 1.4))
      const turn = Math.floor(time / 4.6) % 3, beat = time % 4.6
      for (let i = 0; i < 3; i++) {
        const on = i === turn ? 1 : 0
        const q = pop(beat - 0.15) * (1 - ease(clamp01((beat - 4.15) / 0.35)))
        const an = pop(beat - 1.35) * (1 - ease(clamp01((beat - 4.2) / 0.35)))
        setPart(`Bubble_Q${i}`, on * q * ai)
        setPart(`Bubble_A${i}`, on * an * ai)
      }
      if (parts.Bot_Head) {
        look = damp(look, ai * (beat < 1.35 ? -0.34 : beat < 4 ? 0.2 : 0), 6, dt)
        parts.Bot_Head.rotation.set(Math.sin(time * 1.3) * 0.02, look + Math.sin(time * 0.7) * 0.05, Math.sin(time * 0.9) * 0.025 + look * 0.18)
      }
      if (parts.Bot_ArmR) parts.Bot_ArmR.rotation.z = Math.sin(time * 5) * 0.1 * Math.max(1 - Math.min(1, current), ai * (beat > 1.35 && beat < 2.6 ? 1 : 0.15))
      // ERP: the beam sweeps the label, then the dashboard changes and the bill prints
      const erp = near(3), scan = time % 5, done = scan > 1.5 && scan < 4.7
      const beam = parts.ScanBeam
      if (beam) { beam.position.copy(rest.ScanBeam); beam.position.y += erp * (scan < 1.5 ? Math.sin(scan * 6.3) * 0.055 : 0); beam.visible = erp < 0.3 || scan < 1.5 }
      if (parts.ERP_B) parts.ERP_B.visible = current > 3.5 || (erp > 0.5 && done)
      if (parts.ERP_Bill) parts.ERP_Bill.position.y = rest.ERP_Bill.y - erp * 0.16 * (1 - (done ? ease(clamp01((scan - 1.6) / 0.8)) : 0))
      // CRM: cards sway, one steps forward when the bell rings
      const crm = near(4)
      if (crm > 0.75 && bell.armed) { bell.t = 0; bell.armed = false }
      if (crm < 0.2) bell.armed = true
      bell.t += dt
      if (bell.t > 5 && crm > 0.75) bell.t = 0
      const ring = Math.exp(-bell.t * 1.5)
      if (parts.Bell) parts.Bell.rotation.z = Math.sin(bell.t * 17) * 0.45 * ring
      const forward = crm * Math.min(1, bell.t * 2.2) * (1 - ease(Math.min(1, Math.max(0, bell.t - 3.4))))
      for (let i = 0; i < 7; i++) {
        const g = parts[`Card_${i}`]
        if (!g) continue
        g.rotation.x = Math.sin(time * 1.1 + i * 0.7) * 0.035 + (i === 4 ? -forward * 0.42 : 0)
        const s = 1 + (i === 4 ? forward * 0.16 : 0)
        g.scale.setScalar(s)
      }
      // Websites: the finished parts lift off the screen and show the plan underneath
      const lift = ease(clamp01(near(5) * 1.25)) * (0.62 + 0.38 * Math.sin(time * 0.9 - 0.6))
      for (let i = 0; i < 8; i++) {
        const g = parts[`UI_${i}`]
        if (g) g.position.copy(rest[`UI_${i}`]).addScaledVector(lidNormal, lift * (0.07 + ((i * 5) % 8) * 0.021))
      }
      // Advice: the model is put together floor by floor
      const build = current > 6 || current < 1 ? 1 : near(6)
      for (let i = 1; i < 4; i++) {
        const g = parts[`Model_${i}`]
        if (!g) continue
        const t = ease(clamp01(build * 2.1 - 0.3 - i * 0.24))
        const hover = near(6) > 0.97 ? Math.max(0, Math.sin(time * 0.75 - 1.2)) * 0.05 * i : 0
        g.position.copy(rest[`Model_${i}`]); g.position.y += (1 - t) * 0.22 * i + hover
        g.visible = t > 0.01
        g.scale.setScalar(0.6 + 0.4 * t)
      }
      if (parts.Fan_ground) parts.Fan_ground.rotation.y = time * 1.6
    }
  },
})
