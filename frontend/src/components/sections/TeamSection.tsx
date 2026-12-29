import { ArrowUpRight } from 'lucide-react'
import { TEAM } from '../../data/team'

const PROMISES = [
  { title: 'Talk to the founders', text: 'The people you talk to are the people who build your project.' },
  { title: 'Built around your budget', text: 'We plan the work around what you need and can spend.' },
  { title: 'See it working early', text: 'For most product projects, we aim for a first working version in about two weeks.' },
]

export function TeamSection() {
  return (
    <section id="team" aria-label="Team" className="section">
      <div className="page-container">
        <h2 className="section-title max-w-2xl">Three founders. Your project gets all of us.</h2>
        <p className="lead mt-4 max-w-xl">We are a young team from Pune, taking on our first clients.</p>

        <ul className="mt-10 grid grid-cols-1 gap-6 md:grid-cols-3 md:gap-8">
          {PROMISES.map((promise) => (
            <li key={promise.title}>
              <h3 className="text-lg">{promise.title}</h3>
              <p className="mt-1.5 text-[0.95rem] leading-relaxed text-body">{promise.text}</p>
            </li>
          ))}
        </ul>

        <ul className="mt-12 grid grid-cols-1 gap-5 lg:grid-cols-3">
          {TEAM.map((member) => (
            <li key={member.id} className="card flex flex-col p-6 sm:p-7">
              <div className="flex items-center gap-5">
                {/* Clay name stamp. A portrait of the same size can replace it later. */}
                <img src={`/images/team/${member.id}.webp`} alt="" width={360} height={360} loading="lazy" className="h-28 w-28 shrink-0" />
                <div>
                  <h3 className="text-2xl">{member.name}</h3>
                  <p className="mt-1 text-sm text-muted">{member.role}</p>
                </div>
              </div>

              <p className="mt-6 text-lg leading-snug text-ink">
                Ask me about <span className="text-accent">{member.askAbout}</span>
              </p>

              <div className="mt-6 flex-1 border-t border-line pt-5">
                <p className="font-medium text-ink">{member.project.name}</p>
                <p className="mt-2 text-[0.95rem] leading-relaxed text-body">{member.project.text}</p>
                <p className="mt-2 text-sm text-muted">{member.project.context}</p>
              </div>

              <div className="mt-5 flex flex-wrap gap-x-5">
                {member.links.map((link) => (
                  <a
                    key={link.href}
                    href={link.href}
                    target="_blank"
                    rel="noreferrer"
                    aria-label={`${member.name} on ${link.label}`}
                    className="inline-flex min-h-[44px] items-center gap-1 text-sm font-medium text-accent hover:underline"
                  >
                    {link.label}
                    <ArrowUpRight size={14} aria-hidden="true" />
                  </a>
                ))}
              </div>
            </li>
          ))}
        </ul>
      </div>
    </section>
  )
}
