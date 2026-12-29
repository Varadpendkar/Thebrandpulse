import { ServicePage } from '../components/service/ServicePage'
import { aiStory } from '../components/ai3d/story'
import { getServiceBySlug } from '../data/services'

const service = getServiceBySlug('ai-solutions')!

const PICTURES = [
  { src: '/images/ai/build-chat.webp', alt: 'A phone with a sample chat next to a small robot' },
  { src: '/images/ai/build-flow.webp', alt: 'Three blocks joined by brass pipes: form, sheet and email' },
  { src: '/images/ai/build-data.webp', alt: 'A bar chart made of blocks beside a small screen' },
]

const QUESTIONS = [
  { q: 'What if it gives a wrong answer?', a: 'Any AI can make mistakes. So we keep it to your own content, test it on your real questions first, and set it to pass anything unclear to a person.' },
  { q: 'My records are a mess. Is that a problem?', a: 'No, that is normal. Cleaning and organising your information is part of the work.' },
  { q: 'Where can the assistant work?', a: 'On your website, on WhatsApp, or only inside your team.' },
  { q: 'How long does the first version take?', a: 'Usually two to four weeks for one focused task. We tell you the exact plan after the free call.' },
]

export function AiSolutionsPage() {
  return (
    <ServicePage
      service={service}
      story={aiStory}
      objects={PICTURES}
      startTitle="We start with one task"
      startText="Try it on one job first. If it helps, we add the next one. If it does not, we stop there."
      questions={QUESTIONS}
    />
  )
}
