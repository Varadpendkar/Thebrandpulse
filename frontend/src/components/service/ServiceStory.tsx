/** Opening of a service page: a 3D scene that tells its story while you scroll. */
import type { BakedScene } from '../scene3d/bakedScene'
import { ArrowLeft, ArrowRight } from 'lucide-react'
import { Link } from 'react-router-dom'
import { scrollToId } from '../../lib/lenis'
import { useAppStore } from '../../store/useAppStore'
import type { ServiceData } from '../../data/services'
import { useScrollScene } from '../scene3d/useScrollScene'

export interface Step { id: string; label: string; title: string; text: string; alt: string }
export interface Story {
  /** Heading of the deliverables section and its button; "What we can build" when left out */
  offerTitle?: string
  /** Folder under /images with hero.webp, hero-640.webp and one picture per step */
  pictures: string
  heroAlt: string
  lead: string
  steps: Step[]
  endTitle: string
  endText: string
  /** Define this outside the component, and import the scene inside it so 3D loads only when needed */
  load: (canvas: HTMLCanvasElement, maxDpr: number) => Promise<BakedScene>
}
interface Props { service: ServiceData; story: Story }

const Poster = ({ story }: { story: Story }) => (
  <img
    src={`/images/${story.pictures}/hero.webp`}
    srcSet={`/images/${story.pictures}/hero-640.webp 640w, /images/${story.pictures}/hero.webp 1200w`}
    sizes="(min-width: 1024px) 800px, 100vw"
    width={1200}
    height={1200}
    alt={story.heroAlt}
    className="shop-poster h-full w-full object-contain"
    {...{ fetchpriority: 'high' }}
  />
)

function HeroCopy({ service, story }: Props) {
  const { openContactModal } = useAppStore()
  return (
    <>
      <p className="eyebrow mb-3 flex items-center gap-3 side:mb-5">
        <Link to="/" className="-my-3 inline-flex min-h-[44px] items-center gap-1.5 hover:text-accent-hover">
          <ArrowLeft size={14} aria-hidden="true" />
          Home
        </Link>
        <span aria-hidden="true">·</span>
        {service.name}
      </p>
      <h1 className="shop-title">{service.headline}</h1>
      <p className="lead mt-4 max-w-md side:mt-6">
        {story.lead}
      </p>
      <div className="shop-actions">
        <button onClick={openContactModal} className="btn-primary min-h-[44px]">
          Book a free call
          <ArrowRight size={16} aria-hidden="true" />
        </button>
        <button onClick={() => scrollToId(`step-${story.steps[0].id}`)} className="btn-secondary min-h-[44px]">
          How it works
        </button>
      </div>
    </>
  )
}

function StepCard({ step }: { step: Step }) {
  return (
    <div className="shop-card !pb-6">
      <p className="eyebrow">{step.label}</p>
      <h2 className="mt-3 text-[1.55rem] leading-tight md:text-[2rem]">{step.title}</h2>
      <p className="mt-3 text-[0.95rem] leading-relaxed text-body md:text-base">{step.text}</p>
    </div>
  )
}

function EndCopy({ story }: { story: Story }) {
  return (
    <>
      <h2 className="shop-title">{story.endTitle}</h2>
      <p className="mt-4 max-w-md text-base leading-relaxed md:text-lg">
        {story.endText}
      </p>
      <div className="shop-actions">
        <button onClick={() => scrollToId('build')} className="btn min-h-[44px] bg-paper text-accent-ink hover:bg-white">
          {story.offerTitle ?? 'What we can build'}
          <ArrowRight size={16} aria-hidden="true" />
        </button>
      </div>
    </>
  )
}

/** Still version for reduced motion, data saver and old devices */
function StillStory({ service, story }: Props) {
  return (
    <section aria-label="Introduction" className="pt-24 side:pt-32">
      <div className="page-container grid items-center gap-8 side:grid-cols-2">
        <div><HeroCopy service={service} story={story} /></div>
        <div><Poster story={story} /></div>
      </div>
      <div className="mt-16 bg-[#101d1a] py-16">
        <div className="page-container space-y-12">
          {story.steps.map((step) => (
            <div key={step.id} id={`step-${step.id}`} className="shop-still grid items-center gap-6 side:grid-cols-2 side:gap-12">
              <img src={`/images/${story.pictures}/${step.id}.webp`} alt={step.alt} loading="lazy" width={900} height={900} className="aspect-[4/3] w-full rounded-2xl object-cover" />
              <StepCard step={step} />
            </div>
          ))}
          <div className="shop-finale text-paper"><EndCopy story={story} /></div>
        </div>
      </div>
    </section>
  )
}

export function ServiceStory({ service, story }: Props) {
  const { still, ready, section, stage, canvas, wideFrame, closeFrame } = useScrollScene(story.load)
  if (still) return <StillStory service={service} story={story} />

  return (
    <section ref={section} aria-label="Introduction" className="service-story relative">
      <div className="pointer-events-none relative z-10">
        <div data-stop className="page-container shop-hero">
          <div className="shop-copy"><HeroCopy service={service} story={story} /></div>
        </div>
        {story.steps.map((step) => (
          <div key={step.id} id={`step-${step.id}`} data-stop className="page-container shop-panel">
            <StepCard step={step} />
          </div>
        ))}
        <div data-stop className="page-container shop-hero shop-finale">
          <div className="shop-copy text-paper"><EndCopy story={story} /></div>
        </div>
      </div>

      <div className="absolute inset-0 z-0">
        <div ref={stage} className="shop-stage">
          <div ref={wideFrame} className="shop-frame-wide">
            <div className={`h-full w-full transition-opacity duration-500 ${ready ? 'opacity-0' : 'opacity-100'}`}><Poster story={story} /></div>
          </div>
          <div ref={closeFrame} className="shop-frame-close" />
          <canvas ref={canvas} aria-hidden="true" className={`absolute inset-0 h-full w-full transition-opacity duration-500 ${ready ? 'opacity-100' : 'opacity-0'}`} />
        </div>
      </div>
    </section>
  )
}
