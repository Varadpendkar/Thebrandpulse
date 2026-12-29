import { ServicePage } from '../components/service/ServicePage'
import { marketingStory } from '../components/marketing3d/story'
import { getServiceBySlug } from '../data/services'

const service = getServiceBySlug('digital-marketing')!

const PICTURES = [
  { src: '/images/marketing/build-social.webp', alt: 'A phone showing a shop post, with three printed photos and a blue cup' },
  { src: '/images/marketing/build-search.webp', alt: 'A map with a large pin, a magnifying glass and a stack of coins' },
  { src: '/images/marketing/build-page.webp', alt: 'A simple web page for blue cups, with two envelopes beside it' },
]

const QUESTIONS = [
  { q: 'How much do I need to spend on ads?', a: 'You decide. We can start with a small test, and you set the limit before anything runs. Posts and your Google profile can start without any ad money.' },
  { q: 'Can you promise a number of customers?', a: 'No, and be careful with anyone who does. We can promise clear tracking and an honest monthly report, so you see early whether it is working.' },
  { q: 'What do you need from me?', a: 'A little time to explain your customers and your offer, photos or access to your products, and a quick yes before posts go out.' },
  { q: 'When does it start?', a: 'The first two weeks go into your audience, profiles, tracking and pages. Small campaigns start in weeks three and four.' },
]

export function DigitalMarketingPage() {
  return (
    <ServicePage
      service={service}
      story={marketingStory}
      objects={PICTURES}
      startTitle="Basics first, ad money later"
      startText="We set up your profiles, pages and tracking before you spend anything on ads."
      questions={QUESTIONS}
    />
  )
}
