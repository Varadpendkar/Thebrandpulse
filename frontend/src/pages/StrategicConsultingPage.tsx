import { ServicePage } from '../components/service/ServicePage'
import { consultingStory } from '../components/consulting3d/story'
import { getServiceBySlug } from '../data/services'

const service = getServiceBySlug('strategic-consulting')!

const PICTURES = [
  { src: '/images/consulting/build-workshop.webp', alt: 'A drawing of an idea in three screens, with a pencil and two notes saying “Must have” and “Can wait”' },
  { src: '/images/consulting/build-advice.webp', alt: 'A tablet comparing a big app and a website, beside a small brass scale' },
  { src: '/images/consulting/build-process.webp', alt: 'A board showing an order going from a phone call to one order form to a bill, with two brass gears' },
]

const QUESTIONS = [
  { q: 'Is the first talk really free? Do I have to build with you?', a: 'The first conversation is free. You can talk through your idea or problem at no cost. If we go on to write a plan for you, it is yours to keep, whether or not you build with us.' },
  { q: 'What exactly do I get?', a: 'A written plan in plain language: what to do first, what can wait, rough costs and next steps. We aim to have it ready in week two or three. If you are planning a website or app, we can also draw its main screens, so any developer can build from them.' },
  { q: 'What if I do not need software at all?', a: 'Then we will tell you. Sometimes the fix is a better way of working. We look at how work moves through your business today, find where it gets stuck and suggest practical changes.' },
  { q: 'Can you check a quote another vendor gave me?', a: 'Yes. Bring the quote, and we will go through it with you in plain words. We look at whether it fits your stage and budget, and compare it with other options, including ready-made tools.' },
]

export function StrategicConsultingPage() {
  return (
    <ServicePage
      service={service}
      story={consultingStory}
      objects={PICTURES}
      startTitle="We listen before we advise"
      startText="We learn what you want to fix and look at what you already use. Then we write a plan you can follow."
      questions={QUESTIONS}
    />
  )
}
