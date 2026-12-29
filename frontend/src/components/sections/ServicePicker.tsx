import { useState } from 'react'
import { ArrowRight } from 'lucide-react'
import { Link } from 'react-router-dom'
import { SERVICES } from '../../data/services'

interface Problem {
  label: string
  /** Where we would start */
  service: string
  /** What we would look at after that */
  next?: string
  answer: string
  /** A still from that service's 3D scene */
  image: string
  alt: string
}

const PROBLEMS: Problem[] = [
  {
    label: 'Customers cannot find us',
    service: 'digital-marketing',
    next: 'product-building',
    answer: 'We set up your posts, search and ads, then show you which one brings people to your door.',
    image: '/images/marketing/search.webp',
    alt: 'A phone showing a sample pottery shop on a map, with the route to its door',
  },
  {
    label: 'We answer the same questions all day',
    service: 'ai-solutions',
    answer: 'An assistant answers the common ones from your own information. When it is not sure, it asks you first.',
    image: '/images/ai/answer.webp',
    alt: 'A small robot at a shop counter answering a customer question on a phone',
  },
  {
    label: 'Stock and billing never match',
    service: 'erp-systems',
    answer: 'One system for both. Scan a box, and the stock count and the bill update together.',
    image: '/images/erp/stock.webp',
    alt: 'A stockroom where a box is scanned and the counts on the shelf update',
  },
  {
    label: 'We forget to follow up',
    service: 'crm-systems',
    next: 'ai-solutions',
    answer: 'Every enquiry gets a card and a reminder, so you know who is still waiting for a reply.',
    image: '/images/crm/follow.webp',
    alt: 'A desk bell with a reminder to follow up, next to a sample customer chat',
  },
  {
    label: 'I have an idea but no product',
    service: 'product-building',
    next: 'strategic-consulting',
    answer: 'We start with a simple sketch, then build a first version you can try and change.',
    image: '/images/product/sketch.webp',
    alt: 'A pencil drawing the plan of a website on a large sketch pad',
  },
  {
    label: 'I am not sure what I need',
    service: 'strategic-consulting',
    answer: 'We look at how you work today, then write down what to do now, what comes next and what can wait.',
    image: '/images/consulting/plan.webp',
    alt: 'Three steps marked now, next and later, from one order form up to an app',
  },
]

const find = (id: string) => SERVICES.find((s) => s.id === id)!

export function ServicePicker() {
  const [picked, setPicked] = useState(0)
  const problem = PROBLEMS[picked]
  const service = find(problem.service)
  const next = problem.next ? find(problem.next) : null

  return (
    <section id="services" aria-label="Services" className="section">
      <div className="page-container">
        <h2 className="section-title max-w-2xl">What is slowing you down?</h2>
        <p className="lead mt-4 max-w-xl">Pick the one that sounds like you and we will point to where we would start.</p>

        <div className="mt-10 grid grid-cols-1 gap-6 lg:grid-cols-12 lg:gap-10">
          <div role="group" aria-label="Pick a problem" className="flex flex-wrap content-start gap-2.5 lg:col-span-4 lg:flex-col lg:flex-nowrap lg:justify-between lg:gap-0 lg:border-t lg:border-line-strong">
            {PROBLEMS.map((item, i) => (
              <button
                key={item.label}
                aria-pressed={picked === i}
                onClick={() => setPicked(i)}
                className={`min-h-[44px] rounded-full border px-4 py-2 text-left text-[0.95rem] transition-colors lg:flex lg:flex-1 lg:items-center lg:justify-between lg:gap-4 lg:rounded-none lg:border-0 lg:border-b lg:border-line-strong lg:bg-transparent lg:px-0 lg:text-base ${
                  picked === i ? 'border-accent bg-accent text-white lg:font-medium lg:text-accent' : 'border-line-strong bg-card text-ink hover:border-accent lg:hover:text-accent'
                }`}
              >
                {item.label}
                <ArrowRight size={18} aria-hidden="true" className={`hidden shrink-0 transition-opacity lg:block ${picked === i ? 'opacity-100' : 'opacity-0'}`} />
              </button>
            ))}
          </div>

          <div className="grid overflow-hidden rounded-2xl bg-[#101d1a] sm:grid-cols-2 lg:col-span-8">
            <div role="status" className="flex flex-col justify-center p-7 sm:p-9">
              <p className="text-sm text-white/70">We would start with</p>
              <h3 className="mt-2 text-[1.75rem] leading-tight !text-white">{service.name}</h3>
              <p className="mt-4 text-base leading-relaxed text-white/85">{problem.answer}</p>
              <Link to={`/services/${service.slug}`} className="btn mt-7 min-h-[44px] self-start bg-white text-accent-ink hover:bg-paper">
                See how it works
                <ArrowRight size={16} aria-hidden="true" />
              </Link>
              {next && (
                <p className="mt-5 text-sm text-white/70">
                  Then, if you need it:{' '}
                  <Link to={`/services/${next.slug}`} className="text-white underline underline-offset-4">
                    {next.name}
                  </Link>
                </p>
              )}
            </div>
            <img key={problem.image} src={problem.image} alt={problem.alt} width={900} height={900} loading="lazy" className="aspect-[4/3] w-full object-cover [mask-image:linear-gradient(to_bottom,transparent,#000_18%)] sm:aspect-square sm:h-full sm:[mask-image:linear-gradient(to_right,transparent,#000_22%)]" />
          </div>
        </div>

        <p className="mt-8 text-[0.95rem] text-body">We work with startups, business owners, students and individuals.</p>
      </div>
    </section>
  )
}
