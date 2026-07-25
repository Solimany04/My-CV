# what i ve done

1. connect with stakeholders, designer, social media specialist, social media moderator, SEO sepcialist
2. choosing the best business strategy for high quality with minimal cost
4. Established and lead a marketing team of professionals
5. NEXTjs, keystatic, shadcn, i18n
6. keystatic will ensure the ease of use to edit some of the content yet best fit solution for minimizing the cost of Creating a backend
7. collaborated with designer (using my visual media background) and marketing team for guidance about the work behalf of the non-technical stakeholders
8. the company is one the biggest companies in cairo in the field of textiles manufacturing
9. Performance optimization
10. solving the problem of current business constraints (exclusivly working using whatsapp) by Securing whatsapp no. from web scrappers (using NEXTjs Redirection and hiding the no. in the server side) and web crawlers (using cloudflare bot management settings)
11. clean code architecture and easy documentation for future developers
12. solved shadcn carousel recalculation onslide problem
13. 

# Problems
1. Performance Issues from the designer:
    - Multilayered edits in static images
    - Particles Hero section overlay
        - Bandwidth Optimization: "Replaced heavy video background assets with a hardware-accelerated WebGL particle system, reducing total page payload by over 95% (e.g., 5MB to 40KB)."
        - Performance / LCP: "Decreased Time to Interactive (TTI) and visual load times by eliminating video buffering, generating dynamic background animations via client-side Canvas."
        - Resource Efficiency: "Engineered a dynamic React background overlay utilizing @tsparticles, maintaining a stable 60+ FPS while drastically reducing VRAM and mobile network consumption compared to pre-rendered video."

| **Metric**                     | **Your tsparticles Component**                  | **Pre-rendered High-Bitrate Video (1080p)**                |
| ------------------------------ | ----------------------------------------------- | ---------------------------------------------------------- |
| **Network Payload (Size)**     | **~35 KB to 45 KB** (gzipped slim bundle)       | **~3 MB to 15+ MB** (depending on loop length and bitrate) |
| **Time to First Frame (TTFF)** | **~50 to 100 ms** (JS download + parse)         | **~300 to 2000+ ms** (Network buffering)                   |
| **Main Thread Blocking**       | **~20 to 40 ms** (Initialization)               | **0 ms** (Hardware decoded)                                |
| **Per-Frame Render Cost**      | **< 1 ms** (40 particles is trivial for Canvas) | **~0 ms** (Handled by GPU video decoder)                   |
| **Memory / VRAM Usage**        | Very Low                                        | High (Decoding 1080p frames continuously)                  |


1. 