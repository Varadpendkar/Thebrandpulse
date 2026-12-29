// Single source for contact details used across the site, the contact form fallback and the chatbot.
export const SITE = {
  name: 'BrandPulse',
  location: 'Pune, India',
  // Shared inbox until BrandPulse has its own domain email.
  // Do not use brandpulse.in: that domain belongs to an unrelated agency.
  email: 'thebrandpulse01@gmail.com',
  // Web3Forms key: delivers the contact form to the inbox above. It is public by design, not a secret.
  // While it is empty, the form offers to send the enquiry by email instead.
  formKey: '' as string,
} as const

export function gmailComposeUrl(to: string, subject = '', body = ''): string {
  return `https://mail.google.com/mail/?view=cm&fs=1&to=${encodeURIComponent(to)}&su=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`
}

export function mailtoUrl(to: string, subject = '', body = ''): string {
  return `mailto:${to}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`
}
