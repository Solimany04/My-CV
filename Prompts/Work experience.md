Act as an expert technical resume writer. I need to add a new work experience/project to my LaTeX CV, which uses the standard "Jake's Resume" template.

I am targeting **[Insert Target Role, e.g., Full-Stack AI Engineer]** roles.

Here is the raw information about this experience:

* **Role / Project Name:** [Insert Name]
* **Company / Organization:** [Insert Company or "Independent Project"]
* **Location:** [Insert Location or "Remote"]
* **Dates:** [Insert Month Year - Month Year]
* **Tech Stack:** [Insert 5-8 key technologies]
* **Problem Solved:** [Briefly explain the problem]
* **What I did / My contribution:** [List 3-4 raw facts about your work]
* **Scale / Metrics / Results:** [Insert numbers, e.g., "reduced latency by X", "served Y users"]

Please generate the LaTeX code for this section. Create two distinct options for me to choose from:

1. **Option 1 (Experience Format):** Emphasizing business impact and technical leadership, using the `\resumeSubheading` macro. Include the tech stack as a bolded first 1-line bullet point.
2. **Option 2 (Project Format):** Emphasizing system architecture and coding execution, using the `\resumeProjectHeading` macro (with the tech stack in the heading line).

**Strict Formatting and Length Constraints:**

* You must output **only** the LaTeX code block for the section. Do not generate a full CV.
* **Total Size:** The entire block (heading + bullets) must **not exceed 8 lines** when rendered.
* **Bullet Count:** Generate exactly 2 or 3 `\resumeItem{}` bullet points (excluding the tech stack bullet if using Option 1).
* **Line Wrapping (CRITICAL):** The document uses proportional fonts. To ensure perfect PDF line wrapping without awkward hanging words, strictly adhere to these Character Per Line (CPL) limits for the text inside the `\resumeItem{}` tags:
* If a bullet is meant to be 1 line: Aim for exactly **90-105 characters**.
* If a bullet is meant to be 2 lines: Aim for exactly **190-210 characters**.



**LaTeX Boilerplates to use:**

**Option 1 Boilerplate (`\resumeSubheading`):**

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

**Option 2 Boilerplate (`\resumeProjectHeading`):**

```latex
\resumeProjectHeading
  {\textbf{[Project Name]} $|$ \emph{[Tech Stack]}}{[Dates]}
  \resumeItemListStart
    \resumeItem{[Insert Bullet 1 text here following CPL rules]}
    \resumeItem{[Insert Bullet 2 text here following CPL rules]}
  \resumeItemListEnd

```