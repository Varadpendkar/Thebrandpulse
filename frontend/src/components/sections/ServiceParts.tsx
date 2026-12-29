import { Link } from 'react-router-dom'
import { ArrowRight, ArrowUpRight } from 'lucide-react'
import { SERVICES, type ServiceData } from '../../data/services'
import { useAppStore } from '../../store/useAppStore'

/** A project from the team's own work. Not a client case study, and it says so. */
export function TeamProof({ service }: { service: ServiceData }) {
  return (
    <section className="section border-y border-line bg-card">
      <div className="page-container">
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 lg:gap-16">
          <div className="lg:col-span-5">
            <p className="eyebrow mb-4">From our own work</p>
            <h2 className="section-title">What we have built</h2>
            <p className="mt-5 text-[0.95rem] leading-relaxed text-muted">
              BrandPulse is a new company taking on its first clients. This is a project from our team's own work that shows the skills behind this service.
            </p>
          </div>

          <article className="card bg-paper p-7 sm:p-9 lg:col-span-7">
            <p className="text-xs font-medium uppercase tracking-[0.12em] text-muted">{service.teamProof.context}</p>
            <h3 className="mt-3 text-2xl">{service.teamProof.project}</h3>
            <dl className="mt-6 space-y-5">
              <div>
                <dt className="text-sm font-medium text-ink">The problem</dt>
                <dd className="mt-1.5 text-[0.95rem] leading-relaxed text-body">{service.teamProof.problem}</dd>
              </div>
              <div>
                <dt className="text-sm font-medium text-ink">What was built</dt>
                <dd className="mt-1.5 text-[0.95rem] leading-relaxed text-body">{service.teamProof.approach}</dd>
              </div>
              <div>
                <dt className="text-sm font-medium text-ink">Why it matters for you</dt>
                <dd className="mt-1.5 text-[0.95rem] leading-relaxed text-body">{service.teamProof.relevance}</dd>
              </div>
            </dl>
            <div className="mt-7 flex flex-wrap items-center justify-between gap-4 border-t border-line pt-5">
              <span className="text-sm text-muted">
                Built by <span className="font-medium text-ink">{service.teamProof.builtBy}</span>
              </span>
              {service.teamProof.link && (
                <a
                  href={service.teamProof.link.href}
                  target="_blank"
                  rel="noreferrer"
                  className="inline-flex items-center gap-1 text-sm font-medium text-accent hover:underline"
                >
                  {service.teamProof.link.label}
                  <ArrowUpRight size={15} aria-hidden="true" />
                </a>
              )}
            </div>
          </article>
        </div>
      </div>
    </section>
  )
}

/** Closing call to action with links to the other services */
export function ServiceCta({ service }: { service: ServiceData }) {
  const { openContactModal } = useAppStore()
  const otherServices = SERVICES.filter((s) => s.id !== service.id)
  return (
    <section className="section">
      <div className="page-container">
        <div className="rounded-2xl bg-accent px-6 py-14 text-center sm:px-12 md:py-16">
          <h2 className="mx-auto max-w-2xl text-[2rem] leading-tight !text-white sm:text-[2.5rem]">{service.ctaHeadline}</h2>
          <p className="mx-auto mt-5 max-w-xl text-base leading-relaxed text-accent-soft">{service.ctaSubhead}</p>
          <button onClick={openContactModal} className="btn mt-8 bg-white text-accent-ink hover:bg-paper">
            Book a free call
            <ArrowRight size={16} aria-hidden="true" />
          </button>
        </div>

        <div className="mt-16">
          <p className="text-sm font-medium text-ink">Other services</p>
          <ul className="mt-4 flex flex-wrap gap-2">
            {otherServices.map((s) => (
              <li key={s.id}>
                <Link to={`/services/${s.slug}`} className="btn-secondary py-2">
                  {s.name}
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </section>
  )
}
