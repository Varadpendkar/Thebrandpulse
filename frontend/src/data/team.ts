export const TEAM = [
  {
    id: "varad",
    number: "01",
    domain: "SYSTEMS",
    name: "Varad",
    tag: "The Builder",
    role: "AI / ML Engineer",
    bio: "B.Tech in AI & ML from GHRCEM Pune, with 15+ projects across NLP, computer vision, web apps and MLOps.",
    skills: ["Machine Learning", "NLP & LLMs", "Computer Vision", "FastAPI & Docker"],
    askAbout: "AI and smart tools",
    project: {
      name: "AutoEDA: LLM-Powered Data Analysis",
      text: "Cleans a raw dataset, runs the analysis and explains the findings in plain language.",
      context: "Personal project",
    },
    links: [
      { label: "Portfolio", href: "https://varadpendkar.vercel.app" },
      { label: "LinkedIn", href: "https://linkedin.com/in/varad-pendkar-0b4974253" },
      { label: "GitHub", href: "https://github.com/Varadpendkar" },
    ],
  },
  {
    id: "abhijeet",
    number: "02",
    domain: "STRATEGY",
    name: "Abhijeet",
    tag: "The Strategist",
    role: "Business + Technology",
    bio: "Experience at EY (technology consulting for Government of Maharashtra) and Bajaj Finance. Turns business problems into clear requirements, workflows and working software.",
    skills: ["Business Analysis", "Process Mapping", "Figma Prototyping", "React & Flask"],
    askAbout: "planning your idea",
    project: {
      name: "Agri Awards FPO Rating Tool",
      text: "Turned complex evaluation rules into a seven-step application form, with a prototype to test it before development.",
      context: "EY internship, Department of Agriculture, Government of Maharashtra",
    },
    links: [
      { label: "Portfolio", href: "https://abhijeet-warale.vercel.app" },
      { label: "GitHub", href: "https://github.com/abhijeet2028" },
    ],
  },
  {
    id: "atharva",
    number: "03",
    domain: "INTELLIGENCE",
    name: "Atharva",
    tag: "The Analyst",
    role: "Data Science + Automation",
    bio: "Former Data Science intern at NullClass and co-founder of Quagster. Led a 40+ member college coding club as Secretary & PR Lead.",
    skills: ["Python & ML", "LangChain & Hugging Face", "n8n Automation", "Power BI & Tableau"],
    askAbout: "data and automation",
    project: {
      name: "Social Media Marketing Automation Tool",
      text: "Schedules posts, predicts engagement and shows the results on a dashboard.",
      context: "Personal project",
    },
    links: [
      { label: "Portfolio", href: "https://atharvakulkarniport.netlify.app" },
      { label: "LinkedIn", href: "https://linkedin.com/in/atharva-kulkarni-049750271/" },
      { label: "GitHub", href: "https://github.com/Atharva-Kulkarni-694" },
    ],
  },
] as const

export type TeamMember = (typeof TEAM)[number]
