
1. Analytics For Emails and Whatsapp
2. Create A function that works only in the background when you change map location to Update Location Image 
3. create a Template For Product Interest Communication message
4. If Admin while editing Images Removed the images, it should use the design's Placeholder Image 
5. Before Creation of A new Product Iterate around old products and count them to make new product's id more by one
6. 

# Location

1. Keystatic Field For Google maps URL
%% 2. Keystatic Button To Update Map Image %%
2. Button Will Trigger Server Action
	# Server Action
	1. Recieve Link
	2. Extract Coordinates From Link
	3. Call **Google Maps Static API**
	%% 4. Receive Google's Response In an Image Buffer %%
	%% 5. Process Image Using **Sharp** Library %%
	4. Save Image In its Folder
	5. Call it using `Image` Component
3. .
- Add Google's Domain to the `remotePatterns` in `next.config.js` to remove the Blockage of External domains
- save google api key in `.env`
- Construct map link inside a Server Component
- To Avoid Link's misformatting Strongly Validate Link's format Using **Zod** with a Comprehensive Regex
- make The Google Static API URL be Variable According to Coordinates
- Set the `minimumCacheTTL` in `next.config.js` file to be 1/year 
- 
# Email
1. Email sending is in server-side
2. **Resend** as an Email service
3. **Zod** Validation to prevent email spams

# Whatsapp
## Architecture 
1. Cloudflare Bot Management
	Two modes
	   - [Bot Fight Mode](https://developers.cloudflare.com/bots/get-started/bot-fight-mode/)
	   - [Super Bot Fight Mode](https://developers.cloudflare.com/bots/get-started/super-bot-fight-mode/)
	WAF Custom Rules
	- **The "Managed Challenge":** Instead of blocking, use a **Managed Challenge**. This is a non-intrusive "invisible" test that only shows a CAPTCHA if the visitor looks suspicious.
	Middleware & Headers
		Ensure your Next.js `middleware.ts` checks for Cloudflare-specific headers to ensure traffic isn't bypassing the proxy.
		- **Best Practice:** Use Cloudflare **Authenticated Origin Pulls**. This ensures that your Next.js server _only_ accepts requests that come through Cloudflare's network.
2. Rate Limiting inside Server Action using Redis
	   - **Distributed Rate Limiting:** Utilizes **Redis (Upstash)** to track and limit requests per IP (e.g., 3 attempts/minute). This prevents manual spamming and API abuse.
	   - **Fail-safe (Fallback) Logic:** The rate limiter is wrapped in a `try-catch` block. If the Redis service is unreachable, the system defaults to a **"Fail-open"** state, allowing the request to proceed to ensure no legitimate leads are lost during service downtime.
3. **URI Encoding:** All pre-defined WhatsApp messages are processed via `encodeURIComponent()`. 
   This ensures that Arabic characters, emojis, and special symbols are correctly parsed by the browser and the WhatsApp API.
4. store phone no. inside `.env` as server-side Enviroment Variable ensuring non-leakage of it into the client-side Javascript bundles 
5. Honeypots => Block Bots
	   - make the button cannot be clicked by normal user as possible
	   - make the invisibility of the button be unseen by bots as possible -bots can read css files-
	   - make the fake button named "whatsapp Number"
	   - make the button call a function named "redirectToWhatsapp" but it should do something else and for clean code put a comment inside the function and make it hidden so the bot doesn't know its content
	   - flag the bot and make it impossible for him to click the real whatsapp button
6. set a cookie or a local storage flag. If that flag is set, you can disable the real button entirely for that user session.
7. generating random `id` or `name` attributes for your bait fields every time the page loads.
8. Non-Descriptive Class Names: avoid classes like `bait-btn`.
9. **Avoid `display: none`:** Intelligent bots look for `display: none` or `visibility: hidden`. Instead, we use `opacity: 0.0001` or the `clip` property.

%% 10. `btoa` , `atob` in Client-side
1. use "Base64 Encoding" or "State" لعرض اللينك فقط عند التفاعل. %%
## Steps
1. create actions.ts file
2. create middleware.ts file
3. create fake redirection server-side hidden function to block the bot forever
4. create real redirection server-side hidden function to go to whatsapp
5. .

## Files Hierarchy
``` 
root/
├── messages/                     # Static UI strings (next-intl)
│   ├── en.json
│   └── ar.json
├── content/                      # Keystatic localized Markdown/MDX
│   ├── en/
│   │   └── landing-features/       
│   └── ar/
│       └── landing-features/       
├── src/
│   ├── app/
│   │   ├── [locale]/             # Sub-path routing domain
│   │   │   ├── (marketing)/      # Route groups for layout organization
│   │   │   │   ├── about/page.tsx
│   │   │   │   └── page.tsx
│   │   │   └── layout.tsx        # Handles <html> lang and dir attributes
│   │   ├── api/
│   │   │   └── keystatic/        # Keystatic API endpoints
│   │   └── keystatic/            # Keystatic Admin Dashboard UI
│   ├── components/
│   │   ├── custom/               # Complex, composed UI elements
│   │   └── ui/                   # Shadcn base components
│   ├── lib/
│   │   ├── actions.ts            # Server Actions for form submissions, etc.
│   │   ├── keystatic.ts          # Helper functions to fetch CMS content
│   │   └── utils.ts              # Tailwind merge and utility functions
│   ├── i18n.ts                   # next-intl configuration
│   └── middleware.ts             # Routing logic and locale detection
├── keystatic.config.ts           # CMS schema defining content structure
├── next.config.mjs
└── tailwind.config.ts
```
