import { Vector3 } from 'three'
import { clamp01, createBakedScene, damp, ease, pop, type Moment, type Parts, type Shot } from '../scene3d/bakedScene'
import shotsJson from './shots.json'
import pivots from './pivots.json'

const shots = shotsJson as unknown as Record<string, Shot>
const M = '/models/marketing/'

/** The three roads, the same points as ROADS in 3d/marketing-street/scripts/1_build_street.py */
const DOOR = [1.35, -0.12]
const ROADS = [
  [[-3.0, -0.5], [-2.1, -0.55], [-1.0, -0.7], [0.2, -0.75], [1.1, -0.45], DOOR],
  [[-1.5, -2.45], [-1.15, -1.95], [-0.4, -1.55], [0.6, -1.25], [1.2, -0.75], DOOR],
  [[2.0, -2.45], [1.85, -1.95], [1.6, -1.4], [1.4, -0.7], DOOR],
]
const LENGTHS = ROADS.map((r) => r.slice(1).map((p, i) => Math.hypot(p[0] - r[i][0], p[1] - r[i][1])))

/** Point at 0..1 along a road, in Blender's ground coordinates */
function onRoad(r: number, t: number): [number, number] {
  const road = ROADS[r], len = LENGTHS[r]
  let d = clamp01(t) * len.reduce((a, b) => a + b, 0), i = 0
  while (i < len.length - 1 && d > len[i]) d -= len[i++]
  const f = Math.min(1, d / len[i])
  return [road[i][0] + (road[i + 1][0] - road[i][0]) * f, road[i][1] + (road[i + 1][1] - road[i][1]) * f]
}

/** Little visitors on the opening and closing scenes: which road, and when they set off */
const WALKERS = [
  { name: 'P_1', road: 0, offset: 0.35, speed: 0.045 },
  { name: 'P_2', road: 2, offset: 0.1, speed: 0.06 },
  { name: 'P_3', road: 1, offset: 0.62, speed: 0.05 },
  { name: 'P_4', road: 0, offset: 0.8, speed: 0.045 },
]
const COINS = ['Coin_2', 'Coin_1'] // these two move from Ads to Search

export const createStreetScene = (canvas: HTMLCanvasElement, maxDpr: number) => createBakedScene(canvas, maxDpr, {
  files: {
    model: `${M}street.glb`, day: `${M}light-day.webp`, lamps: `${M}light-lamps.webp`, pictures: `${M}pictures.webp`,
    groundDay: `${M}ground-day.webp`, groundLamps: `${M}ground-lamps.webp`,
  },
  pivots,
  stops: ['hero', 'post', 'search', 'visit', 'track', 'finale'].map((k) => shots[k]),
  // Street, then shop, then result board
  lampsOnAt: [0.45, 2.45, 3.45],
  lampAt: /* glsl */ `float lampAt(vec3 p) {
    float shop = smoothstep(-0.95, -0.5, p.x) * smoothstep(-1.6, -0.9, p.y);
    return mix(mix(uZone[0], max(uZone[1], uZone[0] * 0.25), shop), uZone[2], smoothstep(1.98, 2.1, p.x));
  }`,
  animate: (parts: Parts, rest: Record<string, Vector3>) => {
    const show = (name: string, k: number) => { const g = parts[name]; if (g) { g.visible = k > 0.01; g.scale.setScalar(Math.max(0.01, k)) } }
    /** Put a figure on the ground. A small hop and sway while it walks. */
    const stand = (name: string, x: number, y: number, step: number, moving: number) => {
      const g = parts[name]
      if (!g) return
      g.position.set(x, rest[name].y + Math.abs(Math.sin(step)) * 0.035 * moving, -y)
      g.rotation.z = Math.sin(step) * 0.07 * moving
    }
    const walk = WALKERS.map((w) => w.offset)
    const bars = [1, 1, 1]
    let postTime = 0, searchTime = 0, trackTime = 0, customer = 0

    return ({ time, dt, current: c, near }: Moment) => {
      const open = c < 0.5 || c > 4.5
      postTime = near(1) > 0.75 ? postTime + dt : 0
      searchTime = near(2) > 0.6 ? searchTime + dt : 0
      trackTime = near(4) > 0.7 ? trackTime + dt : 0

      // The pin over the shop drops in, then floats gently.
      const pin = c < 1 ? 1 - ease(clamp01((c - 0.3) / 0.3)) : ease(clamp01((c - 4.4) / 0.3))
      show('Pin', pin)
      if (parts.Pin) {
        const drop = c < 0.5 ? 1 - pop((time - 0.4) * 0.6) : 0
        parts.Pin.position.y = rest.Pin.y + drop * 1.2 + 0.05 + Math.sin(time * 1.8) * 0.05
        parts.Pin.rotation.y = Math.sin(time * 0.8) * 0.25
      }

      // Visitors walk along their roads and start again.
      WALKERS.forEach((w, i) => {
        if (open) walk[i] = (walk[i] + dt * w.speed) % 1
        // They are hidden in the close shots, where they would block the view.
        const [x, y] = onRoad(w.road, walk[i])
        const size = clamp01(walk[i] / 0.05) * clamp01((1 - walk[i]) / 0.05)
        const fade = c < 2.5 ? 1 - ease(clamp01((c - 0.3) / 0.2)) : ease(clamp01((c - 4.5) / 0.2))
        show(w.name, size * fade)
        stand(w.name, x, y, time * 7 + i * 2, 1)
      })

      // Our customer: waits at the phone, then takes the Search road to the door while you scroll.
      const wanted = ease(clamp01((c - 2.25) / 0.7))
      customer = c < 0.3 ? 0 : wanted
      const start = rest.P_0
      const [rx, ry] = onRoad(1, 0.06 + customer * 0.9)
      const join = ease(clamp01(customer / 0.15))
      const px = start ? start.x + (rx - start.x) * join : rx, py = start ? -start.z + (ry + start.z) * join : ry
      stand('P_0', px, py, customer * 46, customer > 0.01 && customer < 0.99 ? 1 : 0)

      // Path lights. Search lights up with the customer, the others follow at the end.
      for (let r = 0; r < 3; r++) for (let s = 0; s < 4; s++) {
        const at = r === 1 ? 2.2 + s * 0.17 : r === 0 ? 4.35 + s * 0.12 : 9
        show(`Way_${r}_${s}`, ease(clamp01((c - at) / 0.1)) * (r === 1 ? 1 + Math.sin(time * 2.4 - s * 1.2) * 0.12 : 1))
      }

      // Posts: the camera flashes and the photos land on the week board one by one.
      const flash = postTime > 0.35 ? (postTime - 0.35) % 3.4 : 9
      show('Flash', flash < 0.32 ? Math.sin((flash / 0.32) * Math.PI) * 1.1 : 0)
      for (let i = 0; i < 6; i++) show(`Photo_${i}`, c > 0.55 && c < 1.75 ? (postTime > 0 ? pop(postTime - 0.6 - i * 0.28) : 0) : 1)

      // Search: the words are typed, then the map and the pin.
      const found = c > 2.6 || c < 0.5 || searchTime > 1.1
      if (parts.Screen_0) parts.Screen_0.visible = !found
      if (parts.Screen_1) parts.Screen_1.visible = found
      const drop = c > 2.6 || c < 0.5 ? 1 : pop(searchTime - 1.4)
      show('MapPin', found ? drop : 0)
      if (parts.MapPin) parts.MapPin.position.y = rest.MapPin.y + (1 - Math.min(1, drop)) * 0.3 + Math.abs(Math.sin(time * 2)) * 0.015

      // The enquiry appears when the customer reaches the door.
      show('Enquiry', clamp01((c - 2.82) / 0.12) * (1 - ease(clamp01((c - 3.35) / 0.2))))
      if (parts.Enquiry) parts.Enquiry.rotation.z = Math.sin(time * 1.6) * 0.015

      // Results: the bars grow, then two coins hop from Ads to Search.
      for (let i = 0; i < 3; i++) {
        const goal = c < 0.6 || c > 4.4 || trackTime > 0.25 + i * 0.18 ? 1 : 0.04
        bars[i] = c > 0.6 && c < 3.3 ? 0.04 : damp(bars[i], goal, 4, dt)
        parts[`Bar_${i}`]?.scale.set(1, bars[i], 1)
      }
      COINS.forEach((name, k) => {
        const g = parts[name], from = rest[name]
        if (!g) return
        const t = c > 4.35 ? 1 : ease(clamp01((trackTime - 1.7 - k * 0.45) / 0.6))
        g.position.set(from.x - 0.36 * t, from.y + (0.441 + 0.034 * (3 + k) - from.y) * t + Math.sin(t * Math.PI) * 0.28, from.z)
        g.rotation.x = Math.sin(t * Math.PI) * 0.5
      })
    }
  },
})
