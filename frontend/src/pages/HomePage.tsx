import React from 'react'
import { HomeShop } from '../components/home3d/HomeShop'
import { ServicePicker } from '../components/sections/ServicePicker'
import { ProcessSection } from '../components/sections/ProcessSection'
import { TeamSection } from '../components/sections/TeamSection'
import { CtaSection } from '../components/sections/CtaSection'

export const HomePage: React.FC = () => {
  return (
    <main>
      {/* 1. The 3D shop: hero, six rooms, whole shop at night */}
      <HomeShop />

      {/* 2. Your problem: pick one, see where we would start */}
      <ServicePicker />

      {/* 3. How we work: four short steps */}
      <ProcessSection />

      {/* 4. Team: three promises, then the founders with one real project each */}
      <TeamSection />

      {/* 5. Let's talk */}
      <CtaSection />
    </main>
  )
}
