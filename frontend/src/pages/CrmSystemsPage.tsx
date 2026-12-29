import { ServicePage } from '../components/service/ServicePage'
import { crmStory } from '../components/crm3d/story'
import { getServiceBySlug } from '../data/services'

const service = getServiceBySlug('crm-systems')!

const PICTURES = [
  { src: '/images/crm/build-pipeline.webp', alt: 'A board with customer cards in four columns' },
  { src: '/images/crm/build-inbox.webp', alt: 'A phone chat beside a tablet showing one customer’s WhatsApp, call and email messages' },
  { src: '/images/crm/build-followup.webp', alt: 'A brass bell, a calendar page and a note to a customer' },
]

const QUESTIONS = [
  { q: 'What is a CRM?', a: 'It is one place that remembers every customer: who asked, what they said, what they bought and what to do next. The letters stand for customer relationship management.' },
  { q: 'Can we keep using WhatsApp?', a: 'Yes. Your customers can keep messaging you on WhatsApp. We connect WhatsApp Business to the system, so those chats sit beside your emails and call notes. You choose which messages go out by themselves.' },
  { q: 'Do I need to buy a new tool?', a: 'Not always. We can build a system for you, or set one up on a tool like Zoho or HubSpot. First we look at how enquiries reach you and where they get lost, and that review is free.' },
  { q: 'How long does it take, and will my team use it?', a: 'A standard setup with WhatsApp and email usually takes three to four weeks. We build it around the way you already sell, train your team, and adjust it based on how they use it.' },
]

export function CrmSystemsPage() {
  return (
    <ServicePage
      service={service}
      story={crmStory}
      objects={PICTURES}
      startTitle="Your way of selling comes first"
      startText="We learn how a new enquiry becomes a customer in your business, then set up the system around that."
      questions={QUESTIONS}
    />
  )
}
