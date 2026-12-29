import { SERVICES, type ServiceData } from '../../data/services'

export const ZONE_IDS = ['marketing', 'ai', 'erp', 'crm', 'product', 'consulting'] as const
export type ZoneId = (typeof ZONE_IDS)[number]

export interface Zone {
  id: ZoneId
  /** Short label for the tag on the model */
  tag: string
  /** What the visitor is looking at */
  place: string
  scene: string
  /** Where the tag points, in Blender coordinates */
  anchor: [number, number, number]
  service: ServiceData
}

const service = (id: string) => SERVICES.find((s) => s.id === id)!

export const ZONES: Zone[] = [
  {
    id: 'marketing',
    tag: 'Marketing',
    place: 'The street',
    scene: 'The sign lights up and the paths to the door glow. People can find the shop, and you can see which path they took.',
    anchor: [-1.15, -1.6, 3.35],
    service: service('digital-marketing'),
  },
  {
    id: 'ai',
    tag: 'AI',
    place: 'The counter',
    scene: 'Customers ask, the assistant answers. When it is not sure, it asks the owner first.',
    anchor: [-1.2, -1.0, 0.62],
    service: service('ai-solutions'),
  },
  {
    id: 'erp',
    tag: 'ERP',
    place: 'The stockroom',
    scene: 'Scan one box. The stock count, the bill and the dashboard all update together.',
    anchor: [2.2, -0.6, 1.5],
    service: service('erp-systems'),
  },
  {
    id: 'crm',
    tag: 'CRM',
    place: 'The customer rail',
    scene: 'Every customer has a card, from first question to sale. When one waits too long, the bell rings.',
    anchor: [-0.05, -0.3, 4.42],
    service: service('crm-systems'),
  },
  {
    id: 'product',
    tag: 'Websites',
    place: 'The work desk',
    scene: 'It starts as a simple plan. Then each finished part goes on top, on laptop and on phone.',
    anchor: [-2.42, -0.1, 4.2],
    service: service('product-building'),
  },
  {
    id: 'consulting',
    tag: 'Advice',
    place: 'The drawing table',
    scene: 'The plan comes first. You see the model before you pay for the building.',
    anchor: [2.2, -0.5, 3.18],
    service: service('strategic-consulting'),
  },
]
