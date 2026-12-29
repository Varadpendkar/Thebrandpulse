import type { Story } from '../service/ServiceStory'

export const crmStory: Story = {
  pictures: 'crm',
  heroAlt: 'A miniature pottery shop’s front desk with a green box for messages, a customer card on an easel, a brass bell beside a phone, and a board of customers',
  lead: 'Every enquiry, chat and follow-up in one simple system, so you always know who to get back to.',
  endTitle: 'Every customer remembered. Every next step clear.',
  endText: 'This shop, Meera and the messages are samples. Yours starts with a free call about how customers reach you today.',
  load: async (canvas, maxDpr) => (await import('./frontdeskScene')).createFrontdeskScene(canvas, maxDpr),
  steps: [
    {
      id: 'catch', label: 'One place', title: 'Every enquiry lands in one place.',
      text: 'WhatsApp, calls, email and your website all lead to the same box. Four people asked today, and all four are on your list.',
      alt: 'Message cards from WhatsApp, calls, email and a website above one green box',
    },
    {
      id: 'card', label: 'Customer card', title: 'Know the whole story.',
      text: 'Meera runs a small café. What she asked for and what she bought before are on one card, so anyone on your team can help her.',
      alt: 'A large card for Meera, who runs a small café, showing her past order and what she said on WhatsApp, a call and email',
    },
    {
      id: 'follow', label: 'Follow-up', title: 'Get reminded at the right time.',
      text: 'The bell rings, Meera gets her quote, and she says yes. Routine messages can go out by themselves, and you choose which ones.',
      alt: 'A brass bell with a reminder to follow up with Meera, beside a phone where she replies “Yes please!” to her quote',
    },
    {
      id: 'board', label: 'Your board', title: 'See where every customer stands.',
      text: 'Meera’s card moves from New to Talking, Quote sent and Won. One look at the board shows who needs you next.',
      alt: 'A board with four columns, New, Talking, Quote sent and Won, with Meera’s card under Won',
    },
  ],
}
