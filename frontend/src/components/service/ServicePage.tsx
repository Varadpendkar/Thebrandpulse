import { useEffect } from 'react'
import { Check, Plus } from 'lucide-react'
import { ServiceCta, TeamProof } from '../sections/ServiceParts'
import type { ServiceData } from '../../data/services'
import { ServiceStory, type Story } from './ServiceStory'

interface Props {
  service: ServiceData
  story: Story
  /** One picture per deliverable, in the same order as in services.ts */
  objects: { src: string; alt: string }[]
  startTitle: string
  startText: string
  questions: { q: string; a: string }[]
}

/** The service page: 3D story, what we build, how we start, questions, own work, free call */
export function ServicePage({ service, story, objects, startTitle, startText, questions }: Props) {
  useEffect(() => {
    window.scrollTo({ top: 0, behavior: 'instant' as ScrollBehavior })
  }, [service.slug])

  return (
    <main>
      <ServiceStory service={service} story={story} />

      <section id="build" className="section scroll-mt-16">
        <div className="page-container">
          <h2 className="section-title max-w-2xl">{story.offerTitle ?? 'What we can build'}</h2>
          <div className="mt-12 grid grid-cols-1 gap-x-8 gap-y-14 md:grid-cols-3">
            {service.deliverables.map((item, i) => (
              <article key={item.title}>
                <img {...objects[i]} loading="lazy" width={1000} height={750} className="aspect-[4/3] w-full rounded-2xl bg-sand object-cover" />
                <h3 className="mt-6 text-xl">{item.title}</h3>
                <p className="mt-3 text-[0.95rem] leading-relaxed text-body">{item.description}</p>
                <ul className="mt-5 space-y-2">
                  {item.details.map((detail) => (
                    <li key={detail} className="flex items-start gap-2 text-sm text-body">
                      <Check size={16} aria-hidden="true" className="mt-0.5 shrink-0 text-accent" />
                      {detail}
                    </li>
                  ))}
                </ul>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="section border-y border-line bg-sand">
        <div className="page-container">
          <h2 className="section-title max-w-2xl">{startTitle}</h2>
          <p className="lead mt-5 max-w-xl">{startText}</p>
          <ol className="mt-12 grid grid-cols-1 gap-x-8 gap-y-10 sm:grid-cols-2 lg:grid-cols-4">
            {service.processSteps.map((step) => (
              <li key={step.number} className="border-t-2 border-accent pt-5">
                <p className="text-sm font-medium text-accent">{step.duration}</p>
                <h3 className="mt-2 text-xl">{step.title}</h3>
                <p className="mt-3 text-[0.95rem] leading-relaxed text-body">{step.description}</p>
              </li>
            ))}
          </ol>
        </div>
      </section>

      <section className="section">
        <div className="page-container grid grid-cols-1 gap-10 lg:grid-cols-12 lg:gap-16">
          <h2 className="section-title lg:col-span-4">Fair questions</h2>
          <div className="divide-y divide-line border-y border-line lg:col-span-8">
            {questions.map(({ q, a }) => (
              <details key={q} className="group">
                <summary className="flex min-h-[44px] cursor-pointer list-none items-center justify-between gap-6 py-5 text-lg font-medium text-ink [&::-webkit-details-marker]:hidden">
                  {q}
                  <Plus size={20} aria-hidden="true" className="shrink-0 text-accent transition-transform duration-200 group-open:rotate-45" />
                </summary>
                <p className="max-w-2xl pb-6 text-[0.95rem] leading-relaxed text-body">{a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      <TeamProof service={service} />
      <ServiceCta service={service} />
    </main>
  )
}
