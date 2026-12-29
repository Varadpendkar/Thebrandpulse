import {
  CustomBlending, Group, LinearFilter, LinearMipmapLinearFilter, Mesh, NeutralToneMapping, NoColorSpace,
  OneFactor, OneMinusSrcAlphaFactor, PerspectiveCamera, Scene, ShaderMaterial, SRGBColorSpace, Texture, TextureLoader, Vector3, WebGLRenderer,
} from 'three'
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js'

/** A 3D scene with its light baked in Blender. The home page and the service pages share this file;
    each page brings its own model, camera shots, lamp areas and movement. */
export type Vec = [number, number, number]
export interface Shot { pos: Vec; target: Vec; fov: number }
export type Parts = Record<string, Group>
export interface Moment { time: number; dt: number; current: number; /** 1 at stop i, 0 one stop away */ near(i: number): number }
export interface SceneConfig {
  files: { model: string; day: string; lamps: string; pictures: string; groundDay: string; groundLamps: string }
  pivots: Record<string, number[]>
  /** First and last fill the wide frame, the others fill the close frame */
  stops: Shot[]
  /** Scroll position at which each lamp area switches on (up to six) */
  lampsOnAt: number[]
  /** GLSL function float lampAt(vec3 p): which uZone lights this point, in Blender coordinates */
  lampAt: string
  anchors?: Vec[]
  animate(parts: Parts, rest: Record<string, Vector3>): (m: Moment) => void
}

/** Blender (Z up) to three.js (Y up) */
const toThree = (v: number[], out = new Vector3()) => out.set(v[0], v[2], -v[1])

/** The square on screen that a shot fills, in CSS pixels relative to the canvas */
export interface Frame { cx: number; cy: number; size: number }

const vertex = /* glsl */ `
  attribute vec3 color;
  attribute vec2 uv1;
  varying vec3 vCol; varying vec2 vUv; varying float vKind; varying vec2 vPic; varying vec3 vN; varying vec3 vW;
  void main() {
    // uv1 holds the material number, or for printed things (screens, cards) the place on the picture sheet
    vCol = color; vUv = uv; vPic = vec2(uv1.x * 2.0 - 1.0, uv1.y); vKind = uv1.x >= 0.5 ? 9.0 : floor(uv1.x * 16.0);
    vec4 w = modelMatrix * vec4(position, 1.0);
    vW = vec3(w.x, -w.z, w.y);
    vN = normalize(mat3(modelMatrix) * normal);
    gl_Position = projectionMatrix * viewMatrix * w;
  }`

/* Light comes from two baked textures (day, lamps). Colour comes from the vertices, so edges stay crisp. */
const fragment = (lampAt: string) => /* glsl */ `
  uniform sampler2D uDay; uniform sampler2D uLamps; uniform sampler2D uPics;
  uniform float uNight; uniform float uTime; uniform float uZone[6];
  varying vec3 vCol; varying vec2 vUv; varying float vKind; varying vec2 vPic; varying vec3 vN; varying vec3 vW;

  ${lampAt}

  void main() {
    vec3 n = normalize(gl_FrontFacing ? vN : -vN);
    vec3 v = normalize(cameraPosition - vec3(vW.x, vW.z, -vW.y));
    vec3 day = texture2D(uDay, vUv).rgb; day *= day * 1.7;
    vec3 lamps = texture2D(uLamps, vUv).rgb; lamps *= lamps * 3.0;
    lamps = mix(vec3(dot(lamps, vec3(0.3, 0.6, 0.1))), lamps, 0.72) * vec3(0.98, 1.0, 1.06); // less orange, closer to white paper
    float lamp = 0.14 + 0.86 * lampAt(vW); // rooms that are not switched on yet still catch a little light
    vec3 light = day * mix(vec3(1.0), vec3(0.085, 0.12, 0.18), uNight) + lamps * lamp * uNight * 1.25;

    vec3 r = reflect(-v, n);
    float lum = dot(light, vec3(0.3, 0.55, 0.15));
    float soft = smoothstep(0.45, 0.95, dot(r, normalize(vec3(-0.45, 0.62, 0.64))));
    vec3 env = mix(vec3(0.34, 0.27, 0.2), vec3(0.95, 0.97, 1.0), smoothstep(-0.5, 0.8, r.y)) + soft * 1.6;
    vec3 envNight = vec3(0.05, 0.07, 0.1) + vec3(1.0, 0.66, 0.34) * lamp * (0.18 + smoothstep(0.1, 0.95, r.y) * 1.5);
    env = mix(env, envNight, uNight);
    float seen = clamp(lum * 1.7, 0.0, 1.0);
    float fres = pow(1.0 - max(dot(n, v), 0.0), 4.0);

    vec3 c = vCol * light;
    if (vKind > 8.0) {
      vec3 pic = texture2D(uPics, vPic).rgb;
      c = vPic.y < 0.6016 ? pic * mix(1.0, 0.25 + 0.72 * lamp, uNight) : pic * light * 1.12;
    } else if (vKind > 3.5) {
      float wave = vW.z < 0.25 && vW.y < -1.9 ? 0.5 + 0.9 * pow(0.5 + 0.5 * sin(uTime * 2.6 + vW.y * 3.4 - abs(vW.x + 1.0) * -1.7), 3.0) : 1.0;
      c = vCol * mix(0.95, 0.12 + lamp * 1.75 * wave, uNight);
    } else if (vKind > 2.5) {
      c = vCol * (env * (0.25 + 0.75 * seen) + light * 0.3);
    } else if (vKind > 1.5) {
      c += env * seen * (0.04 + 0.14 * fres);
    } else if (vKind > 0.5) {
      c += env * seen * (0.018 + 0.08 * fres);
    }
    float g = dot(c, vec3(0.2126, 0.7152, 0.0722));
    if (vKind < 8.0) c = max(mix(vec3(g), c, 1.04), 0.0) * mix(1.12, 1.12, uNight);
    gl_FragColor = vec4(c, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }`

const groundFragment = /* glsl */ `
  uniform sampler2D uDay; uniform sampler2D uLamps; uniform float uNight; uniform float uZone[6];
  varying vec2 vUv; varying vec3 vW;
  void main() {
    float d = texture2D(uDay, vUv).g; d = d * d * 1.7;
    vec3 l = texture2D(uLamps, vUv).rgb; l = max(l * l * 3.0 - 0.016, 0.0);
    float fade = 1.0 - smoothstep(5.5, 9.5, length(vec2(vW.x, vW.y + 0.75)));
    float shade = clamp(1.0 - d / 1.22, 0.0, 1.0) * fade * 0.62;
    vec3 glow = l * uZone[0] * uNight * fade * 0.7;
    float grain = (fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453) - 0.5) / 160.0;
    gl_FragColor = vec4(vec3(0.12, 0.085, 0.05) * shade * (1.0 - uNight) + max(glow + grain * step(0.004, glow.r), 0.0), shade * mix(1.0, 0.85, uNight));
  }`

export const damp = (a: number, b: number, k: number, dt: number) => a + (b - a) * (1 - Math.exp(-k * dt))
export const ease = (t: number) => t * t * (3 - 2 * t)
export const clamp01 = (t: number) => Math.min(1, Math.max(0, t))
/** 0 to 1 in 0.35 s with a small overshoot */
export const pop = (t: number) => { const k = clamp01(t / 0.35) - 1; return t <= 0 ? 0 : 1 + 2.4 * k * k * k + 1.4 * k * k }

export interface BakedScene {
  /** 0 = first stop, 1 = second stop, and so on */
  setProgress(p: number): void
  setPointer(x: number, y: number): void
  layout(width: number, height: number, wide: Frame, close: Frame): void
  /** Advance and draw one frame. Returns the night amount, 0 to 1. */
  tick(dt: number): number
  /** Screen position of each area's tag */
  tags(): { x: number; y: number }[]
  dispose(): void
}

export async function createBakedScene(canvas: HTMLCanvasElement, maxDpr: number, config: SceneConfig): Promise<BakedScene> {
  const { files, pivots, stops: STOPS } = config
  const LAST = STOPS.length - 1
  const renderer = new WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'high-performance' })
  renderer.toneMapping = NeutralToneMapping
  renderer.toneMappingExposure = 1
  renderer.outputColorSpace = SRGBColorSpace
  let dpr = Math.min(window.devicePixelRatio || 1, maxDpr)

  const textures = new TextureLoader()
  const load = (url: string) =>
    textures.loadAsync(url).then((t: Texture) => {
      t.flipY = false
      t.colorSpace = NoColorSpace
      t.minFilter = LinearMipmapLinearFilter
      t.magFilter = LinearFilter
      t.anisotropy = 4
      return t
    })
  const gltfLoader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)

  let gltf, day: Texture, lamps: Texture, pics: Texture, groundDay: Texture, groundLamps: Texture
  try {
    ;[gltf, day, lamps, pics, groundDay, groundLamps] = await Promise.all([
      gltfLoader.loadAsync(files.model),
      load(files.day),
      load(files.lamps),
      load(files.pictures).then((t) => { t.colorSpace = SRGBColorSpace; t.anisotropy = 8; return t }),
      load(files.groundDay),
      load(files.groundLamps),
    ])
  } catch (err) {
    renderer.dispose()
    throw err
  }

  const zone = [0, 0, 0, 0, 0, 0]
  const shared = { uNight: { value: 0 }, uTime: { value: 0 }, uZone: { value: zone } }
  const shopMat = new ShaderMaterial({ vertexShader: vertex, fragmentShader: fragment(config.lampAt), uniforms: { ...shared, uDay: { value: day }, uLamps: { value: lamps }, uPics: { value: pics } } })
  const groundMat = new ShaderMaterial({
    vertexShader: vertex, fragmentShader: groundFragment, uniforms: { ...shared, uDay: { value: groundDay }, uLamps: { value: groundLamps } },
    transparent: true, depthWrite: false, blending: CustomBlending, blendSrc: OneFactor, blendDst: OneMinusSrcAlphaFactor,
  })

  const scene = new Scene()
  scene.add(gltf.scene)
  gltf.scene.updateMatrixWorld(true)
  const meshes: Mesh[] = []
  gltf.scene.traverse((o) => { if ((o as Mesh).isMesh) meshes.push(o as Mesh) })
  const nameOf = (m: Mesh) => (m.name in pivots || m.name === 'Ground' ? m.name : m.parent?.name ?? m.name)

  // Compression moves each part's centre, so hang the moving parts on their real pivots.
  const parts: Parts = {}
  const rest: Record<string, Vector3> = {}
  for (const mesh of meshes) {
    const name = nameOf(mesh)
    mesh.material = name === 'Ground' ? groundMat : shopMat
    const p = pivots[name]
    if (!p) continue
    const pivot = new Group()
    rest[name] = toThree(p)
    pivot.position.copy(rest[name])
    scene.add(pivot)
    pivot.updateMatrixWorld()
    pivot.attach(mesh)
    parts[name] = pivot
  }

  const camera = new PerspectiveCamera(28, 1, 0.5, 80)
  const pos = new Vector3(), tgt = new Vector3(), a = new Vector3(), side = new Vector3(), up = new Vector3(0, 1, 0), v = new Vector3()
  let target = 0, current = 0, px = 0, py = 0, mx = 0, my = 0, time = 0
  let W = 1, H = 1, wide: Frame = { cx: 0, cy: 0, size: 1 }, close: Frame = wide
  const anchors = (config.anchors ?? []).map((p) => toThree(p))
  const screen = anchors.map(() => ({ x: 0, y: 0 }))
  let slow = 0, frames = 0

  const near = (i: number) => Math.max(0, 1 - Math.abs(current - i))
  const animate = config.animate(parts, rest)

  const api: BakedScene = {
    setProgress(p) { target = Math.min(LAST, Math.max(0, p)) },
    setPointer(x, y) { px = x; py = y },
    layout(w, h, wideFrame, closeFrame) {
      W = w; H = h; wide = wideFrame; close = closeFrame
      renderer.setPixelRatio(dpr)
      renderer.setSize(w, h, false)
    },
    tick(rawDt) {
      const dt = Math.min(rawDt, 0.05)
      time += dt
      shared.uTime.value = time
      current = damp(current, target, 5, dt)
      if (Math.abs(current - target) < 0.0005) current = target
      mx = damp(mx, px, 3, dt); my = damp(my, py, 3, dt)

      const i = Math.min(LAST - 1, Math.floor(current)), f = ease(current - i)
      const s0 = STOPS[i], s1 = STOPS[i + 1]
      toThree(s0.pos, pos).lerp(toThree(s1.pos, a), f)
      toThree(s0.target, tgt).lerp(toThree(s1.target, a), f)
      // Pull back a little in the middle of each move, so the camera never brushes the furniture.
      if (i > 0 && i < LAST - 1) pos.z += Math.sin(f * Math.PI) * 1.1
      const dist = pos.distanceTo(tgt)
      side.subVectors(tgt, pos).cross(up).normalize()
      pos.addScaledVector(side, mx * dist * 0.03).addScaledVector(up, my * dist * 0.018)
      camera.position.copy(pos)
      camera.lookAt(tgt)
      camera.fov = s0.fov + (s1.fov - s0.fov) * f

      const k = ease(Math.min(1, current)) * (1 - ease(Math.max(0, current - (LAST - 1))))
      const size = wide.size + (close.size - wide.size) * k
      const cx = wide.cx + (close.cx - wide.cx) * k, cy = wide.cy + (close.cy - wide.cy) * k
      camera.aspect = 1
      camera.setViewOffset(size, size, size / 2 - cx, size / 2 - cy, W, H)

      const night = ease(Math.min(1, Math.max(0, (current - 0.1) / 0.75)))
      shared.uNight.value = night
      config.lampsOnAt.forEach((at, z) => { zone[z] = damp(zone[z], target >= at ? 1 : 0, 3.2, dt) })

      animate({ time, dt, current, near })
      renderer.render(scene, camera)

      // Drop the resolution once if this device struggles.
      if (document.visibilityState === 'visible' && rawDt < 0.5) {
        frames++; if (rawDt > 0.026) slow++
        if (frames === 90) { if (slow > 45 && dpr > 1) { dpr = 1; renderer.setPixelRatio(1); renderer.setSize(W, H, false) } frames = 0; slow = 0 }
      }
      return night
    },
    tags() {
      anchors.forEach((p, i) => { v.copy(p).project(camera); screen[i].x = (v.x * 0.5 + 0.5) * W; screen[i].y = (-v.y * 0.5 + 0.5) * H })
      return screen
    },
    dispose() {
      meshes.forEach((m) => m.geometry.dispose())
      ;[day, lamps, pics, groundDay, groundLamps].forEach((t) => t.dispose())
      shopMat.dispose(); groundMat.dispose(); renderer.dispose()
    },
  }
  return api
}
