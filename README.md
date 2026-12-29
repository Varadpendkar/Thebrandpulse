<div align="center">

<a href="https://thebrandpulse.vercel.app">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/readme/logo-dark.svg">
    <img src="docs/readme/logo-light.svg" alt="BrandPulse" width="420">
  </picture>
</a>

<br><br>

**Your business, upgraded one room at a time.**

Websites, software, AI, marketing, ERP and CRM for growing businesses.<br>
Built by three founders in Pune, India.

[**Visit the site**](https://thebrandpulse.vercel.app) &nbsp;·&nbsp; [Email us](mailto:thebrandpulse01@gmail.com) &nbsp;·&nbsp; [Run it locally](#run-it-locally)

[![CI](https://github.com/Varadpendkar/Thebrandpulse/actions/workflows/ci.yml/badge.svg)](https://github.com/Varadpendkar/Thebrandpulse/actions/workflows/ci.yml)

<a href="https://thebrandpulse.vercel.app"><img src="docs/readme/home.webp" alt="The BrandPulse home page: a 3D shop with a room for each service" width="100%"></a>

</div>

## The idea

Most agency sites list their services. This one shows them. The home page is a small 3D shop, and each room is something we build. Every service then has its own scene, set in a sample pottery shop called Mitti & Co., and scrolling tells the story step by step.

| | | |
|:---:|:---:|:---:|
| [<img src="docs/readme/ai.webp" alt="AI Solutions page">](https://thebrandpulse.vercel.app/services/ai-solutions) | [<img src="docs/readme/marketing.webp" alt="Digital Marketing page">](https://thebrandpulse.vercel.app/services/digital-marketing) | [<img src="docs/readme/product.webp" alt="Product Building page">](https://thebrandpulse.vercel.app/services/product-building) |
| **AI Solutions**<br>The counter | **Digital Marketing**<br>The street | **Product Building**<br>The work desk |
| [<img src="docs/readme/erp.webp" alt="ERP Systems page">](https://thebrandpulse.vercel.app/services/erp-systems) | [<img src="docs/readme/crm.webp" alt="CRM Systems page">](https://thebrandpulse.vercel.app/services/crm-systems) | [<img src="docs/readme/consulting.webp" alt="Strategic Consulting page">](https://thebrandpulse.vercel.app/services/strategic-consulting) |
| **ERP Systems**<br>The stockroom | **CRM Systems**<br>The front desk | **Strategic Consulting**<br>The planning room |

Mitti & Co., its customers and its numbers are samples, not a real client.

## How it is built

| Part | Tools |
|---|---|
| Site | React 18, TypeScript, Vite, Tailwind CSS |
| 3D scenes | three.js, loaded only when needed |
| 3D models | Built from Python scripts in Blender, with light and shadow saved into the textures |
| Scrolling | Lenis and GSAP |
| Contact form | Web3Forms once its key is set, with email as the backup |
| Hosting | Vercel |

The scenes adapt to phone, tablet and desktop. Visitors who prefer reduced motion get still pictures instead.

## Run it locally

You need Node.js 20.

```bash
git clone https://github.com/Varadpendkar/Thebrandpulse.git
cd Thebrandpulse/frontend
npm install
npm run dev
```

Then open http://localhost:5173.

| Command | What it does |
|---|---|
| `npm run dev` | Starts the site with live reload |
| `npm run type-check` | Checks the code for type errors |
| `npm run build` | Makes the production build in `dist/` |
| `npm run preview` | Serves that build on your computer |

## Where things are

```text
frontend/
  src/pages/              Home and the six service pages
  src/components/*3d/     One folder per scene: camera stops, story text, movement
  src/components/scene3d/ Code shared by all scenes
  src/components/sections Problem picker, process, team, contact form
  src/data/               Services, team, contact details, chatbot answers
  public/models/          3D models used by the site
3d/                       Blender scripts and artwork that make those models
backend/                  Optional FastAPI server, not used by the live site
```

**Common edits**

| To change | Edit |
|---|---|
| Email address or form key | `frontend/src/data/site.ts` |
| Founders and their projects | `frontend/src/data/team.ts` |
| Service details | `frontend/src/data/services.ts` |
| Chatbot answers | `frontend/src/data/chatbot-faq.json` |
| Colours and fonts | `frontend/tailwind.config.js` |

<details>
<summary><b>Contact form</b></summary>
<br>

The form can send enquiries straight to our inbox through [Web3Forms](https://web3forms.com). To turn that on, set `formKey` in `frontend/src/data/site.ts`. The key is public by design and can only deliver to the inbox it was made for.

If the key is empty or sending fails, the form offers to send the same details by email, so an enquiry is not lost.

To use the FastAPI server instead, set `VITE_API_URL` to its address before building.

</details>

<details>
<summary><b>Rebuilding a 3D scene</b></summary>
<br>

Each folder in `3d/` has a README with its own steps. In short, the numbered scripts build the model, bake the light, render the still pictures and package everything for the site. You need Blender 5.

Rendered images and `.blend` files are not in this repository because the scripts recreate them.

</details>

<details>
<summary><b>Running the optional backend</b></summary>
<br>

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Settings such as `RESEND_API_KEY` and `NOTIFICATION_EMAIL` go in `backend/.env`. Never commit that file.

</details>

## Deployment

Every push to `main` is type-checked and built by GitHub Actions, and published by Vercel.

## The team

| Founder | Ask about | Links |
|---|---|---|
| **Varad** | AI and smart tools | [Portfolio](https://varadpendkar.vercel.app) · [GitHub](https://github.com/Varadpendkar) |
| **Abhijeet** | Planning your idea | [Portfolio](https://abhijeet-warale.vercel.app) · [GitHub](https://github.com/abhijeet2028) |
| **Atharva** | Data and automation | [Portfolio](https://atharvakulkarniport.netlify.app) · [GitHub](https://github.com/Atharva-Kulkarni-694) |

<div align="center">
<br>

**Have an idea or a problem to solve?**<br>
The first call is free: [thebrandpulse01@gmail.com](mailto:thebrandpulse01@gmail.com)

</div>
