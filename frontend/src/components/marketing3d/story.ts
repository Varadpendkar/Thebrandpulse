import type { Story } from '../service/ServiceStory'

export const marketingStory: Story = {
  pictures: 'marketing',
  heroAlt: 'A miniature pottery shop on a small street, with three paths marked Posts, Search and Ads leading to its door',
  lead: 'Posts, search and ads are roads to your shop. We build them, then show you which ones bring people.',
  endTitle: 'More roads to your door. Less money wasted.',
  endText: 'This shop and its numbers are samples. Your plan starts with your customers and your budget.',
  load: async (canvas, maxDpr) => (await import('./streetScene')).createStreetScene(canvas, maxDpr),
  steps: [
    {
      id: 'post', label: 'Posts', title: 'Show people what you make.',
      text: 'One good photo becomes a post. We plan the week, so your page never goes quiet.',
      alt: 'A camera photographing a blue cup in front of a board with six planned posts',
    },
    {
      id: 'search', label: 'Search', title: 'Be there when they look for you.',
      text: 'Someone nearby types “blue cup near me”. Your name, place and opening hours should come up.',
      alt: 'A large phone showing a map with a pin on the pottery shop',
    },
    {
      id: 'visit', label: 'Your page', title: 'Make it easy to ask.',
      text: 'They land on a clear page with one offer and one button. Their question reaches you straight away.',
      alt: 'A customer at the shop door, with the offer in the window and a new enquiry above',
    },
    {
      id: 'track', label: 'Results', title: 'See which road worked.',
      text: 'In this sample, Search brought the most people. So the next coins go there.',
      alt: 'A board with three bars for Posts, Search and Ads, and stacks of coins in front',
    },
  ],
}
