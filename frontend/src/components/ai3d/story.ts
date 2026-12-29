import type { Story } from '../service/ServiceStory'

export const aiStory: Story = {
  pictures: 'ai',
  heroAlt: 'A miniature shop counter where a friendly robot answers customer messages that travel along a brass wire',
  lead: 'We build assistants that answer your customers, and tools that take over the repeat work.',
  endTitle: 'Routine goes through. Decisions stay with you.',
  endText: 'This is a sample conversation. Yours would use your own products, prices and rules.',
  load: async (canvas, maxDpr) => (await import('./counterScene')).createCounterScene(canvas, maxDpr),
  steps: [
    {
      id: 'ask', label: 'A question comes in', title: 'A customer asks, at any hour.',
      text: 'It can come from your website or WhatsApp. This customer wants to know about a blue cup.',
      alt: 'A customer message hanging from a brass wire beside the robot shopkeeper',
    },
    {
      id: 'check', label: 'It checks', title: 'It looks in your own records.',
      text: 'Your price list, your stock, your shop rules. It is built to answer from your facts, not to guess.',
      alt: 'The robot behind an open price list and a drawer of stock cards',
    },
    {
      id: 'answer', label: 'It answers', title: 'The reply goes straight back.',
      text: 'Four left, ₹240 each. Nobody had to stop what they were doing.',
      alt: 'A green answer on the wire and the same answer on the customer’s phone',
    },
    {
      id: 'owner', label: 'When it is not sure', title: 'It rings your bell and waits.',
      text: 'A price for 200 pieces is your decision. You answer once, and it passes your words on.',
      alt: 'The owner’s desk with a brass bell and an amber message waiting above it',
    },
  ],
}
