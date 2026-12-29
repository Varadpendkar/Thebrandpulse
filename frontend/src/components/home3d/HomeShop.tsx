import { ArrowRight } from 'lucide-react'
import { Link } from 'react-router-dom'
import { scrollToId } from '../../lib/lenis'
import { useAppStore } from '../../store/useAppStore'
import { ZONES, type Zone } from './zones'
import { useScrollScene } from '../scene3d/useScrollScene'

const loadShop = async (canvas: HTMLCanvasElement, maxDpr: number) => (await import('./shopScene')).createShopScene(canvas, maxDpr)

function HeroCopy() {
  const { openContactModal } = useAppStore()
  return (
    <>
      <p className="eyebrow mb-3 side:mb-5">Technology and growth partner · Pune</p>
      <h1 className="shop-title">Your business, upgraded one room at a time.</h1>
      <p className="lead mt-4 max-w-md side:mt-6">
        We build websites, software and AI for growing businesses, and explain every step in plain language.
      </p>
      <div className="shop-actions">
        <button onClick={openContactModal} className="btn-primary min-h-[44px]">
          Book a free call
          <ArrowRight size={16} aria-hidden="true" />
        </button>
        <button onClick={() => scrollToId('zone-marketing')} className="btn-secondary min-h-[44px]">
          Look inside
        </button>
      </div>
    </>
  )
}

function ZoneCard({ zone }: { zone: Zone }) {
  return (
    <div className="shop-card">
      <p className="eyebrow">{zone.service.name}</p>
      <h2 className="mt-3 text-[1.55rem] leading-tight md:text-[2rem]">{zone.service.headline}</h2>
      <p className="mt-3 text-[0.95rem] leading-relaxed text-body md:text-base">{zone.scene}</p>
      <Link
        to={`/services/${zone.service.slug}`}
        className="mt-4 inline-flex min-h-[44px] items-center gap-2 text-sm font-medium text-accent hover:text-accent-hover"
      >
        See {zone.service.name}
        <ArrowRight size={16} aria-hidden="true" />
      </Link>
    </div>
  )
}

function FinaleCopy() {
  const { openContactModal } = useAppStore()
  return (
    <>
      <h2 className="shop-title">Same shop. Six upgrades.</h2>
      <p className="mt-4 max-w-md text-base leading-relaxed md:text-lg">
        You do not need all six. Tell us what is slowing you down and we will start there.
      </p>
      <div className="shop-actions">
        <button onClick={openContactModal} className="btn min-h-[44px] bg-paper text-accent-ink hover:bg-white">
          Book a free call
          <ArrowRight size={16} aria-hidden="true" />
        </button>
      </div>
    </>
  )
}

const poster = (
  <img
    src="/images/home/hero.webp"
    srcSet="/images/home/hero-640.webp 640w, /images/home/hero.webp 1200w"
    sizes="(min-width: 1024px) 800px, 100vw"
    width={1200}
    height={1200}
    alt="A miniature two-storey Pune shop with a tiled roof, a counter, a stockroom and a work floor upstairs"
    className="shop-poster h-full w-full object-contain"
    {...{ fetchpriority: 'high' }}
  />
)

/** Still version: the same story as a normal page. */
function StillShop() {
  return (
    <section id="hero" aria-label="Introduction" className="pt-24 side:pt-32">
      <div className="page-container grid items-center gap-8 side:grid-cols-2">
        <div>
          <HeroCopy />
        </div>
        <div>{poster}</div>
      </div>
      <div className="mt-16 bg-[#101d1a] py-16">
        <div className="page-container space-y-12">
          {ZONES.map((zone) => (
            <div key={zone.id} id={`zone-${zone.id}`} className="shop-still grid items-center gap-6 side:grid-cols-2 side:gap-12">
              <img src={`/images/home/${zone.id}.webp`} alt={`${zone.place} of the miniature shop, lit up`} loading="lazy" width={900} height={900} className="aspect-[4/3] w-full rounded-2xl object-cover" />
              <ZoneCard zone={zone} />
            </div>
          ))}
          <div className="grid items-center gap-6 text-paper side:grid-cols-2 side:gap-12">
            <img src="/images/home/finale.webp" alt="The whole miniature shop at night with every room lit" loading="lazy" width={900} height={900} className="w-full" />
            <div className="shop-finale">
              <FinaleCopy />
            </div>
          </div>
        </div>
      </div>
    </section>
  )
}

export function HomeShop() {
  const { still, ready, section, stage, canvas, wideFrame, closeFrame, tags } = useScrollScene(loadShop)

  if (still) return <StillShop />

  return (
    <section ref={section} id="hero" aria-label="Introduction" className="relative">
      <div className="pointer-events-none relative z-10">
        <div data-stop className="page-container shop-hero">
          <div className="shop-copy">
            <HeroCopy />
          </div>
        </div>

        {ZONES.map((zone) => (
          <div key={zone.id} id={`zone-${zone.id}`} data-stop className="page-container shop-panel">
            <ZoneCard zone={zone} />
          </div>
        ))}

        <div data-stop className="page-container shop-hero shop-finale">
          <div className="shop-copy text-paper">
            <FinaleCopy />
          </div>
        </div>
      </div>

      <div className="absolute inset-0 z-0">
        <div ref={stage} className="shop-stage">
          <div ref={wideFrame} className="shop-frame-wide">
            <div className={`h-full w-full transition-opacity duration-500 ${ready ? 'opacity-0' : 'opacity-100'}`}>{poster}</div>
          </div>
          <div ref={closeFrame} className="shop-frame-close" />
          <canvas ref={canvas} aria-hidden="true" className={`absolute inset-0 h-full w-full transition-opacity duration-500 ${ready ? 'opacity-100' : 'opacity-0'}`} />
          <nav ref={tags} aria-label="Rooms of the shop" data-on="false" className={`shop-tags ${ready ? '' : 'invisible'}`}>
            {ZONES.map((zone) => (
              <Link key={zone.id} to={`/services/${zone.service.slug}`} aria-label={`${zone.service.name}, ${zone.place.toLowerCase()}`}>
                <span>{zone.tag}</span>
              </Link>
            ))}
          </nav>
        </div>
      </div>
    </section>
  )
}
