import { ServicePage } from '../components/service/ServicePage'
import { erpStory } from '../components/erp3d/story'
import { getServiceBySlug } from '../data/services'

const service = getServiceBySlug('erp-systems')!

const PICTURES = [
  { src: '/images/erp/build-system.webp', alt: 'A screen with the owner’s board, beside a phone showing stock' },
  { src: '/images/erp/build-stock.webp', alt: 'Cartons with an order label, a barcode scanner and a stock count sign' },
  { src: '/images/erp/build-billing.webp', alt: 'A bill printer with a printed bill, beside some coins' },
]

const QUESTIONS = [
  { q: 'What is an ERP?', a: 'It is one system that keeps your stock, orders, bills and staff records together. When an order comes in, the stock and the bill update by themselves.' },
  { q: 'Will my work stop while we change over?', a: 'We plan it so that it does not. We start with one area, such as stock or billing, and fix problems there first. That first part usually runs in weeks five to seven, and the rest follows from about week eight.' },
  { q: 'What happens to my old Excel sheets and registers?', a: 'We go through every sheet and register with your team, then move the records you need into the new system. You do not have to start from zero.' },
  { q: 'Will my staff be able to use it?', a: 'That is what we design for. The screens follow the way your team already works, and each person gets access to suit their role. We train your staff hands-on and stay on for support.' },
]

export function ErpSystemsPage() {
  return (
    <ServicePage
      service={service}
      story={erpStory}
      objects={PICTURES}
      startTitle="One area first, then the rest"
      startText="We learn how you work today, try the system in one area, and move the rest over step by step."
      questions={QUESTIONS}
    />
  )
}
