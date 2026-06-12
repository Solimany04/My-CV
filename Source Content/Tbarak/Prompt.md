Act as an expert technical resume writer. I need to add a new work experience/project to my LaTeX CV, which uses the standard "Jake's Resume" template.

I am targeting **Full-Stack AI Engineer** roles.

Here is the raw information about this experience:

### **Role / Project Name:** Digital Transformation Specialist and Software Engineer
### **Company / Organization:** Tbarak Textiles (Freelance)
### **Location:** Cairo, Egypt
### **Dates:** Feb 2026 -- Present
### **Tech Stack(elect from):** 
React, keystatic, shadcn, i18n, Nextjs Server actions, Cloud flare, typescript, embla-carousel-react, tsparticles, radix

### Draft
connected with stakeholders, designer, social media specialist, social media moderator, SEO sepcialist. collaborated with designer (using my visual media background) and marketing team for guidance about the work behalf of the non-technical stakeholders. Established and lead a marketing team of professionals. the company is one the biggest companies in cairo in the field of textiles manufacturing. clean code architecture and easy documentation for future developers
### **Problem Solved:**
* Addressed major performance and bandwidth issues caused by heavy design assets, specifically multilayered static images and pre-rendered high-bitrate video backgrounds.
* Resolved business constraints regarding the exclusive use of WhatsApp by securing the company's WhatsApp number against web scrapers and crawlers.
### **What I did / My contribution:**
* Secured the business WhatsApp number from scrapers using Next.js server-side redirection and Cloudflare bot management.
* Engineered a hardware-accelerated WebGL particle system using `@tsparticles` via a dynamic React background overlay to replace heavy video assets.
* Implemented Keystatic for content management to minimize backend creation costs while ensuring ease of use for non-technical stakeholders.
* Established and led a marketing team, coordinating with stakeholders, designers, and SEO specialists to execute a high-quality, low-cost business strategy.
* Designed a clean code architecture and provided easy documentation for future developers.
**Scale / Metrics / Results:**
* Reduced total page network payload by over 95%, decreasing size from ~3 MB - 15+ MB to just ~35 KB - 45 KB.
* Decreased Time to First Frame (TTFF) from 300 - 2000+ ms (network buffering) down to 50 - 100 ms (JS download and parse).
* Decreased Time to Interactive (TTI) and visual load times by eliminating video buffering and generating animations via client-side Canvas.
* Maintained a stable 60+ FPS with a per-frame render cost of < 1 ms while drastically reducing VRAM and mobile network consumption.
Please generate the LaTeX code for this section. Create two distinct options for me to choose from, Emphasizing business impact and technical leadership, using the `\resumeSubheading` macro. Include the tech stack as a bolded first 1-line bullet point.
**Strict Formatting and Length Constraints:**
* You must output **only** the LaTeX code block for the section. Do not generate a full CV.
* **Total Size:** The entire block (heading + bullets) must **not exceed 8 lines** when rendered.
* **Bullet Count:** Generate exactly 2 or 3 `\resumeItem{}` bullet points (excluding the tech stack bullet if using Option 1).
* **Line Wrapping (CRITICAL):** The document uses proportional fonts. To ensure perfect PDF line wrapping without awkward hanging words, strictly adhere to these Character Per Line (CPL) limits for the text inside the `\resumeItem{}` tags:
* If a bullet is meant to be 1 line: Aim for exactly **90-105 characters**.
* If a bullet is meant to be 2 lines: Aim for exactly **190-210 characters**.
**LaTeX Boilerplates to use:**
```latex
\resumeSubheading
  {[Role Title]}{[Dates]}
  {[Company/Organization]}{[Location]}
  \resumeItemListStart
    \resumeItem{\textbf{Tech Stack:} [Insert Tech Stack Here]}
    \resumeItem{[Insert Bullet 1 text here following CPL rules]}
    \resumeItem{[Insert Bullet 2 text here following CPL rules]}
  \resumeItemListEnd

```