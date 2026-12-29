import { SITE } from '../data/site'

export interface Enquiry {
  name: string
  email: string
  company: string
  services: string[]
  budget: string
  brief: string
}

/**
 * Sends an enquiry from the contact form to the BrandPulse inbox.
 * Returns false when it could not be sent, so the form can offer email instead and nothing is lost.
 */
export async function sendEnquiry(form: Enquiry, isBot: boolean): Promise<boolean> {
  const apiUrl = import.meta.env.VITE_API_URL as string | undefined
  if (!apiUrl && !SITE.formKey) return false

  const url = apiUrl ? `${apiUrl}/api/contact` : 'https://api.web3forms.com/submit'
  const body = apiUrl
    ? form
    : {
        access_key: SITE.formKey,
        subject: `New enquiry from ${form.name}`,
        from_name: 'BrandPulse website',
        botcheck: isBot,
        name: form.name,
        // Replying to the notification goes straight to the visitor
        email: form.email,
        'Business or project': form.company || 'Not given',
        Services: form.services.join(', ') || 'Not sure yet',
        Budget: form.budget,
        message: form.brief,
      }

  try {
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(body),
      signal: AbortSignal.timeout(15000),
    })
    const data = await res.json()
    return res.ok && data.success === true
  } catch {
    return false
  }
}
