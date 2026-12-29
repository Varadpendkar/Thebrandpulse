import type { Story } from '../service/ServiceStory'

export const consultingStory: Story = {
  pictures: 'consulting',
  offerTitle: 'What we can help with',
  heroAlt: 'A miniature planning room with a signpost of choices, a board showing how an order moves, a brass scale, three rising steps and a clipboard titled “Your plan”',
  lead: 'Not sure what to build, or if you need to build at all? We help you find out and plan it.',
  endTitle: 'One big question becomes a clear plan.',
  endText: 'This shop and its plan are samples. Yours starts with a free call, and the plan is yours to keep, whether or not you build with us.',
  load: async (canvas, maxDpr) => (await import('./planroomScene')).createPlanroomScene(canvas, maxDpr),
  steps: [
    {
      id: 'ask', label: 'Your goal', title: 'Start with the problem, not the tool.',
      text: 'An app, AI, a website, or just Excel? It is hard to choose. So first we ask what you are trying to fix.',
      alt: 'A signpost with arrows for an app, AI, a website, new software and Excel, above a card asking “What are you trying to fix?”',
    },
    {
      id: 'process', label: 'How you work', title: 'Sometimes you do not need new software.',
      text: 'Here, one order is written down once and typed twice. One order form replaces all three steps. A better way of working can be enough.',
      alt: 'A board where an order goes from a phone call to one order form to a bill',
    },
    {
      id: 'fit', label: 'What fits', title: 'Find the right size for now.',
      text: 'A big app can be more than you need today. We compare the options and costs, then tell you what fits your stage and budget.',
      alt: 'A brass scale where a big app with piles of coins sinks and a simple website with two coins rises, tagged “Right size for now”',
    },
    {
      id: 'plan', label: 'Your plan', title: 'Know what comes first and what can wait.',
      text: 'You get a written plan with priorities, rough costs and next steps. If an app can wait, the plan will say so.',
      alt: 'Three rising steps with signs: Now, one order form; Next, a simple website; Later, an app, only if you need it',
    },
  ],
}
