import type { Story } from '../service/ServiceStory'

export const productStory: Story = {
  pictures: 'product',
  heroAlt: 'A craftsman’s desk where a tiny crew and a small crane build a pottery shop’s website, beside a notebook sketch, a cardboard phone and three keys',
  lead: 'We plan your website or app with you, let you try it early, then build it and hand it over.',
  endTitle: 'From a pencil sketch to a working website.',
  endText: 'This shop and its order are samples. Yours starts with your idea and a free call.',
  load: async (canvas, maxDpr) => (await import('./productScene')).createProductScene(canvas, maxDpr),
  steps: [
    {
      id: 'sketch', label: 'Plan', title: 'First, we draw it with you.',
      text: 'What should people be able to do on your site? We sketch the main screens together before we build anything.',
      alt: 'A pencil drawing a web page in an open notebook',
    },
    {
      id: 'try', label: 'Try it', title: 'Try it early. Change your mind.',
      text: 'You get a simple version to click and share. Want a bigger button? Say so now, while changes are still cheap.',
      alt: 'A cardboard phone showing a simple shop page, with two sticky notes of feedback beside it',
    },
    {
      id: 'build', label: 'Build', title: 'Then we build the real one.',
      text: 'Piece by piece, we build it, test it and fix what is not right. You see the progress every week.',
      alt: 'A small crane lowering the last block of a pottery shop’s website into a wooden frame',
    },
    {
      id: 'keys', label: 'Handover', title: 'At the end, you get the keys.',
      text: 'We hand over the code, the hosting and the accounts. We stay available for fixes and new features.',
      alt: 'Three keys labelled Code, Hosting and Accounts on a small rack with the sign “All yours”',
    },
  ],
}
