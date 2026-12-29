import { ServicePage } from '../components/service/ServicePage'
import { productStory } from '../components/product3d/story'
import { getServiceBySlug } from '../data/services'

const service = getServiceBySlug('product-building')!

const PICTURES = [
  { src: '/images/product/build-site.webp', alt: 'A laptop and a phone showing the same pottery shop website' },
  { src: '/images/product/build-app.webp', alt: 'A screen with an orders dashboard, beside a padlock and a key' },
  { src: '/images/product/build-mvp.webp', alt: 'A cardboard phone prototype with a sticky note on it' },
]

const QUESTIONS = [
  { q: 'How much will it cost?', a: 'It depends on what you need. A simple website is less work than an app with logins and payments. We talk it through on the free call and suggest the simplest way to get a first version live.' },
  { q: 'How long does it take?', a: 'For most projects, we aim to show you something you can click within two weeks. The full build usually runs from week three to week six.' },
  { q: 'Who holds the code and accounts at the end?', a: 'You do. We hand over the source code, the hosting and the accounts. The code is kept clean and organised, so another developer can pick it up later.' },
  { q: 'Can I change things after launch?', a: 'Yes. We stay available for fixes and new features, and we build it so that adding things later is straightforward.' },
]

export function ProductBuildingPage() {
  return (
    <ServicePage
      service={service}
      story={productStory}
      objects={PICTURES}
      startTitle="You try it before we build it"
      startText="We start with sketches and a version you can click. The full build comes after your feedback."
      questions={QUESTIONS}
    />
  )
}
