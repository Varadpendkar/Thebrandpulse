import type { Story } from '../service/ServiceStory'

export const erpStory: Story = {
  pictures: 'erp',
  heroAlt: 'A miniature pottery shop’s stockroom with a desk of old registers, a shelf with live counts, a packing belt, a bill printer and the owner’s board',
  lead: 'Stock, orders, bills and staff in one simple system. When one thing changes, the rest updates by itself.',
  endTitle: 'One order in. Every number up to date.',
  endText: 'This shop, its orders and its numbers are samples. Yours starts with a free call about how you work today.',
  load: async (canvas, maxDpr) => (await import('./stockroomScene')).createStockroomScene(canvas, maxDpr),
  steps: [
    {
      id: 'gather', label: 'One place', title: 'Bring your numbers together.',
      text: 'Today they sit in registers, Excel sheets and sticky notes. We move them into one system, so everyone sees the same numbers.',
      alt: 'A desk with a stock register, two spreadsheets and sticky notes in front of a tablet',
    },
    {
      id: 'stock', label: 'Stock', title: 'Scan once. The stock updates.',
      text: 'Two cups are packed and scanned, so the count goes from 12 to 10. The bowls are running low, and you know before they run out.',
      alt: 'A stockroom shelf showing 10 blue cups left and a “Running low” alert above the rice bowls, with a parcel belt in front',
    },
    {
      id: 'bill', label: 'Billing', title: 'The bill comes from the order.',
      text: 'The items and prices are already there, so nobody types them twice. The bill is ready to print.',
      alt: 'A small printer with a printed bill for two blue cups',
    },
    {
      id: 'board', label: 'Your board', title: 'See the whole business at once.',
      text: 'Today’s sales, orders, money to collect and stock are on one screen. No calling around to ask.',
      alt: 'The owner’s board showing today’s sales, orders, money to collect and stock',
    },
  ],
}
