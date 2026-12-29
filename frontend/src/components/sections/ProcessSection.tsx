const STEPS = [
  { title: 'Understand your goal', duration: 'Week 1', text: 'A free call about your idea, your customers and your budget.' },
  { title: 'Clear plan and quote', duration: 'Weeks 1–2', text: 'You get the scope, timeline and price in writing before work starts.' },
  { title: 'Build in short steps', duration: 'Weeks 2–6', text: 'You see progress every week and tell us what to change.' },
  { title: 'Launch and support', duration: 'Ongoing', text: 'We launch it, train you and stay available to fix and improve it.' },
]

export function ProcessSection() {
  return (
    <section id="process" aria-label="How we work" className="section border-y border-line bg-sand">
      <div className="page-container">
        <h2 className="section-title max-w-2xl">A simple process, with no surprises</h2>
        <ol className="mt-12 grid grid-cols-1 gap-x-8 gap-y-10 sm:grid-cols-2 lg:grid-cols-4">
          {STEPS.map((step) => (
            <li key={step.title} className="border-t-2 border-accent pt-5">
              <p className="text-sm font-medium text-accent">{step.duration}</p>
              <h3 className="mt-2 text-xl">{step.title}</h3>
              <p className="mt-3 text-[0.95rem] leading-relaxed text-body">{step.text}</p>
            </li>
          ))}
        </ol>
      </div>
    </section>
  )
}
