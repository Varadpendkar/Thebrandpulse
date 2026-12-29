import { useEffect, useRef, useState } from 'react'
import { gsap } from '../../lib/gsap'
import type { BakedScene, Frame } from './bakedScene'

const PAPER = [247, 245, 240]
const DUSK = [16, 29, 26]

/** Reduced motion, data saver and browsers without WebGL 2 get still pictures instead. */
function canRun3D() {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return false
  if ((navigator as Navigator & { connection?: { saveData?: boolean } }).connection?.saveData) return false
  try {
    const gl = document.createElement('canvas').getContext('webgl2')
    gl?.getExtension('WEBGL_lose_context')?.loseContext()
    return !!gl
  } catch {
    return false
  }
}

/** Runs a baked 3D scene on a sticky stage, moved by the page scroll. Every element with data-stop is one camera stop.
    `create` must be defined outside the component, so the scene starts only once. */
export function useScrollScene(create: (canvas: HTMLCanvasElement, maxDpr: number) => Promise<BakedScene>) {
  const [still, setStill] = useState(() => !canRun3D())
  const [ready, setReady] = useState(false)
  const section = useRef<HTMLElement>(null)
  const stage = useRef<HTMLDivElement>(null)
  const canvas = useRef<HTMLCanvasElement>(null)
  const wideFrame = useRef<HTMLDivElement>(null)
  const closeFrame = useRef<HTMLDivElement>(null)
  const tags = useRef<HTMLElement>(null)

  useEffect(() => {
    if (still) return
    const root = section.current!, box = stage.current!, cv = canvas.current!
    const wideEl = wideFrame.current!, closeEl = closeFrame.current! // kept, because refs empty before the clean-up runs
    let shop: BakedScene | null = null
    let dead = false
    let visible = true
    let stops: number[] = []

    const rect = (el: HTMLElement): Frame => {
      const r = el.getBoundingClientRect(), b = box.getBoundingClientRect()
      return { cx: r.left - b.left + r.width / 2, cy: r.top - b.top + r.height / 2, size: r.width }
    }
    const layout = () => {
      const top = root.getBoundingClientRect().top + window.scrollY
      const vh = box.clientHeight
      stops = Array.from(root.querySelectorAll<HTMLElement>('[data-stop]')).map((el) => top + el.offsetTop + el.offsetHeight / 2 - vh / 2)
      shop?.layout(box.clientWidth, vh, rect(wideEl), rect(closeEl))
    }

    const progress = () => {
      const y = window.scrollY
      if (y <= stops[0]) return 0
      for (let i = 0; i < stops.length - 1; i++) {
        if (y < stops[i + 1]) {
          const t = (y - stops[i]) / (stops[i + 1] - stops[i])
          return i + Math.min(1, Math.max(0, (t - 0.18) / 0.64)) // rest on each room, then move
        }
      }
      return stops.length - 1
    }


    const frame = (_time: number, deltaMs: number) => {
      if (!shop || !visible || document.hidden) return
      const p = progress()
      shop.setProgress(p)
      const night = shop.tick(deltaMs / 1000)
      box.style.backgroundColor = `rgb(${PAPER.map((c, i) => Math.round(c + (DUSK[i] - c) * night)).join(',')})`
      const nav = tags.current
      if (!nav) return
      const showTags = p < 0.12 || p > stops.length - 1.1
      if (nav.dataset.on !== String(showTags)) { nav.dataset.on = String(showTags); nav.inert = !showTags }
      if (showTags) shop.tags().forEach((s, i) => { (nav.children[i] as HTMLElement).style.transform = `translate(${s.x.toFixed(1)}px, ${s.y.toFixed(1)}px) translate(-50%, -50%)` })
    }

    const onPointer = (e: PointerEvent) => {
      if (e.pointerType === 'mouse') shop?.setPointer((e.clientX / window.innerWidth) * 2 - 1, (e.clientY / window.innerHeight) * -2 + 1)
    }
    const onLost = (e: Event) => { e.preventDefault(); setStill(true) }

    const start = async () => {
      try {
        const scene = await create(cv, window.innerWidth < 1024 ? 1.5 : 1.75)
        if (dead) return scene.dispose()
        shop = scene
        layout()
        gsap.ticker.add(frame)
        setReady(true)
      } catch (err) {
        console.error('The 3D scene could not load, showing pictures instead.', err)
        if (!dead) setStill(true)
      }
    }

    const io = new IntersectionObserver(([e]) => { visible = e.isIntersecting })
    io.observe(root)
    const ro = new ResizeObserver(layout)
    ro.observe(box); ro.observe(root)
    window.addEventListener('pointermove', onPointer, { passive: true })
    cv.addEventListener('webglcontextlost', onLost)
    layout()
    // Text first, 3D after it.
    const timer = window.setTimeout(start, 150)

    return () => {
      dead = true
      clearTimeout(timer)
      io.disconnect(); ro.disconnect()
      window.removeEventListener('pointermove', onPointer)
      cv.removeEventListener('webglcontextlost', onLost)
      gsap.ticker.remove(frame)
      shop?.dispose()
    }
  }, [still, create])

  return { still, ready, section, stage, canvas, wideFrame, closeFrame, tags }
}
