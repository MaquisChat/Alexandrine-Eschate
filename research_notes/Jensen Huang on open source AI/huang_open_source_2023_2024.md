# Jensen Huang on open source AI: public statements through 31 December 2024

**Read this first (method and reliability).**
- This session could run web searches but could not open pages: every direct fetch failed at DNS level (blogs.nvidia.com, www.roic.ai, stratechery.com, www.acquired.fm, www.investing.com, www.datacenterknowledge.com, braintitan.medium.com). Those hosts need to be allowed in the session's network settings before the primary texts can be read.
- Consequence: every quote below was taken from search-result excerpts of the cited page, not from reading the full page. No keynote, earnings-call or podcast transcript was read end to end. The collection is therefore much thinner than the brief asked for, and it is not "dense".
- Each item carries a verification label:
  - **[VERBATIM - excerpt]**: wording appeared in quotation marks in a search excerpt of the cited source. Reliable for the words shown, but surrounding context was not read.
  - **[PARTIAL]**: only a fragment of the quote was visible; the rest is not confirmed.
  - **[PARAPHRASE / SECONDHAND]**: a reporter's or summariser's rendering, not Huang's words.
- Search results were heavily dominated by 2025-2026 coverage of Huang and open models (Chinese open-weight models, an open letter, CES 2026, GTC 2026). All of that is outside the brief's cut-off and is excluded. A writer should be careful not to back-date any of those later, much more quotable, statements into 2023-2024.

## 1. What did Huang say about open models (Llama, Mistral, Stable Diffusion) and open source generally at keynotes, SIGGRAPH, earnings calls and interviews?

### Takeaway
The best-documented 2023-2024 statements are about Meta's Llama: at SIGGRAPH on 29 July 2024 Huang called Llama 2 "probably the biggest event in AI last year", and in the 23 July 2024 Llama 3.1 press release he called the openly available models "a pivotal moment" for enterprise adoption. In November 2023 he described himself as a "huge fan" of open source and credited it with the last decade of AI progress.

### Cited Findings

**2023-08-08 - SIGGRAPH 2023 (Los Angeles), NVIDIA / Hugging Face partnership press release**
- [PARTIAL] Huang's statement in the release begins "Researchers and developers are at the heart of generative AI" and describes the partnership as connecting "the world's largest AI community with NVIDIA's AI computing platform in the world's leading clouds". Context: announcement giving Hugging Face developers access to NVIDIA DGX Cloud for training and tuning models. The full sentence boundaries were not visible. — [NVIDIA newsroom](https://nvidianews.nvidia.com/news/nvidia-and-hugging-face-to-connect-millions-of-developers-to-generative-ai-supercomputing); [NVIDIA investor relations copy](https://investor.nvidia.com/news/press-release-details/2023/NVIDIA-and-Hugging-Face-to-Connect-Millions-of-Developers-to-Generative-AI-Supercomputing/default.aspx)
- [PARAPHRASE / SECONDHAND - unverified] A 2026 commentary blog attributes to Huang's SIGGRAPH 2023 keynote the line "The world's models are largely on Hugging Face today." It was not checked against a transcript or recording and comes from a critical opinion piece. Treat as unverified. — [Julien Simon, "Open Source, Closed Orbit"](https://julsimon.medium.com/open-source-closed-orbit-b874004f7517)

**2023-11-17 - Scaleway ai-PULSE conference, Station F, Paris (Huang appeared virtually; fireside chat with iliad Group Deputy CEO Aude Durand)**
- [VERBATIM - excerpt] Asked about the role of open source and open science in AI, Huang said he is a "huge fan" of open source, and: "Let's acknowledge that without open source, how would AI have made the tremendous progress it has over the last decade." — [NVIDIA blog, "AI to See 'Major Second Wave,' NVIDIA CEO Says in Fireside Chat With iliad Group Exec"](https://blogs.nvidia.com/blog/fireside-chat-scaleway/)
- [PARAPHRASE / SECONDHAND] Scaleway's own recap says Huang "acknowledged that the last decade of advancements in AI boiled down to the fact many contributions to the ecosystem and models such as Llama2 and Mistral were open sourced". This is the only source found that ties his remark to Llama 2 and Mistral by name; it is Scaleway's wording. — [Scaleway blog, "3 AI predictions for 2024, from ai-PULSE"](https://www.scaleway.com/en/blog/3-ai-predictions-for-2024-ai-pulse/)
- Event date and venue confirmed by the conference agenda. — [ai-PULSE 2023 agenda](https://2023.ai-pulse.eu/agenda/)

**2024-03-18 - GTC 2024 keynote (San Jose)**
- [PARAPHRASE / SECONDHAND] A third-party notes page with a transcript-style excerpt has Huang introducing NIM as a container, "the Nvidia Inference Microservice, a NIM", describing it as a pre-trained model packaged and optimised for NVIDIA's installed base, and then demoing a Llama 2 70B NIM ("So we got ourselves a Llama, Llama 2"). No statement containing the words "open source" was found for this keynote. Machine-generated notes, so wording is approximate. — [Lilys.ai notes on the GTC 2024 keynote](https://lilys.ai/en/notes/670074)

**2024-07-23 - Press release, NVIDIA AI Foundry and NIM for Llama 3.1**
- [VERBATIM - excerpt] "Meta's openly available Llama 3.1 models mark a pivotal moment for the adoption of generative AI within the world's enterprises," said Jensen Huang, founder and CEO of NVIDIA. — [NVIDIA investor relations](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-AI-Foundry-Builds-Custom-Llama-3.1-Generative-AI-Models-for-the-Worlds-Enterprises/default.aspx); [NVIDIA newsroom](https://nvidianews.nvidia.com/news/nvidia-ai-foundry-custom-llama-generative-models)
- [PARTIAL] The quote continues "Llama 3.1 opens the floodgates for every enterprise and industry to" (cut off in the excerpt) and ends "NVIDIA AI Foundry has integrated Llama 3.1 throughout and is ready to help enterprises build and deploy custom Llama supermodels." The middle of the second sentence was not visible. — [NVIDIA newsroom](https://nvidianews.nvidia.com/news/nvidia-ai-foundry-custom-llama-generative-models)
- Note on wording: a Korean outlet's English rendering has "Meta's open-source model, Llama 3.1, ..."; the official text says "openly available", not "open-source". — [Asia Economy](https://cm.asiae.co.kr/en/article/2024072510190230582)

**2024-07-29 - SIGGRAPH 2024 (Denver), fireside chat with Mark Zuckerberg**
- [PARTIAL / SECONDHAND] Press coverage reports that Huang said Llama 2 was "probably the biggest event in AI last year". The quoted phrase is consistent across outlets, but no full transcript was found, so the full sentence is not confirmed. — [Jon Peddie Research, "Two tech titans talk trends"](https://www.jonpeddie.com/news/two-tech-titans-talk-trends/); [Bnext (Chinese-language)](https://www.bnext.com.tw/article/79937/siggraph-2024-jenson-huang-mark-zuckerberg)
- [PARAPHRASE / SECONDHAND] One write-up reports that the idea that everyone can build their own models resulted from Meta open-sourcing Llama, "something Huang called the biggest event in AI last year". — [Investing.com takeaways](https://investing.com/news/stock-market-news/takeaways-from-siggraph-24-sitdown-with-nvidias-huang-and-metas-zuckerberg-432SI-3543203)
- [PARAPHRASE / SECONDHAND] Bnext adds that Zuckerberg replied that he thought NVIDIA's H100 was the previous year's biggest AI event. — [Bnext](https://www.bnext.com.tw/article/79937/siggraph-2024-jenson-huang-mark-zuckerberg)
- [VERBATIM - excerpt] Huang to Zuckerberg: "You guys have done amazing AI work," and "We all use Pytorch, that comes out of Meta." Context: Huang listing Meta's contributions in computer vision, language models and real-time translation. — [NVIDIA blog, "Creators to Have Personalized AI Assistants, Meta CEO Mark Zuckerberg Tells NVIDIA CEO Jensen Huang"](https://blogs.nvidia.com/blog/zuckerberg-huang)
- [PARAPHRASE / SECONDHAND] Huang asked Zuckerberg why Meta open-sourced Llama 3.1; the substantive open-source argument in that exchange is Zuckerberg's, not Huang's. — [Investing.com takeaways](https://investing.com/news/stock-market-news/takeaways-from-siggraph-24-sitdown-with-nvidias-huang-and-metas-zuckerberg-432SI-3543203)

**2024-08-29 (approx.) - Statement supplied to Meta for its Llama usage blog post**
- [PARTIAL] Huang is quoted: "Llama has profoundly impacted the advancement of state-of-the-art AI." The rest of his statement was not visible. The date of the Meta post was not shown in the excerpt; the URL slug refers to usage "May through July 2024". — [Meta AI blog, "With 10x growth since 2023, Llama is the leading engine of AI innovation"](https://ai.meta.com/blog/llama-usage-doubled-may-through-july-2024/)

**2024-10-13 - BG2 Pod Ep17, "Welcome Jensen Huang" (host Brad Gerstner; recorded 4 October 2024)**
- The episode has a chapter titled "The Balance of Open Source and Closed Source AI" at about 1:12:31. — [Listen Notes episode page](https://www.listennotes.com/podcasts/bg2pod-with-brad/ep17-welcome-jensen-huang-ICoHFp8410f/)
- [PARAPHRASE / SECONDHAND, with short quoted fragments] A third-party transcript/summary site records Huang answering a question on whether open models alongside closed ones are a healthy tension for safety: the issue is related to safety "but not only about safety"; "it should be closed and open"; closed models are the engines of an economic model needed to sustain innovation; open models are necessary for other industries to activate AI at all; and Meta's Llama work "completely activated" every industry and field of science. Not verified against audio; a follow-up exact-phrase search did not independently reproduce "completely activated". — [podcasttranscript.ai, Ep17](https://podcasttranscript.ai/library/ep17-welcome-jensen-huang-bg2-w-bill-gurley-brad)

**2024-11-23 - Hong Kong (trip to receive an honorary doctorate from HKUST)**
- [PARTIAL] Huang said open science and global collaboration are the foundation of "social advancement and scientific advancement", and that global cooperation in technology is "going to continue" under the incoming US administration. This is about open science rather than open-source models specifically. — [Malay Mail / AFP](https://malaymail.com/news/world/2024/11/23/enter-the-age-of-ai-nvidia-ceo-says-global-cooperation-in-tech-will-continue-under-trump-administration/157781)

### Inferences
- Huang's 2023-2024 open-model language is consistently tied to "activation" of enterprises and industries (Llama 3.1 "opens the floodgates for every enterprise and industry"; BG2 "activated"), i.e. open models framed as a demand-creation mechanism rather than an ideological position.
- In this period he mostly spoke about open models when prompted (Durand's question in Paris, Gerstner's on BG2) or alongside a partner (Hugging Face, Meta). The sustained, unprompted advocacy that dominates search results belongs to 2025-2026.

### Gaps
- No verbatim Huang statement on **Stable Diffusion** was found.
- No verbatim Huang statement on open source was found for **GTC 2023, Computex 2023, Computex 2024, or the SIGGRAPH 2023 keynote itself**. Transcript pages exist ([Ernest Chiang, Computex 2024](https://www.ernestchiang.com/en/posts/2024/computex-2024-keynote-with-nvidia-ceo-jensen-huang/); [Ernest Chiang, GTC 2024](https://www.ernestchiang.com/en/posts/2024/nvidia-gtc-2024-keynote-with-nvidia-ceo-jensen-huang/); [braintitan Computex 2024 full text](https://braintitan.medium.com/nvidias-jen-hsun-huang-computex-2024-presentation-full-text-and-highlights-180b8f420fea)) but could not be opened.
- **Earnings calls**: no Huang remark on open source or Llama was confirmed for any call through Q3 FY2025 (Nov 2024). The Llama 3 / Llama 3.1 passages found in the May and August 2024 calls are in CFO Colette Kress's prepared remarks and are excluded under the "Huang only" rule. Transcripts to check: [Q4 FY2024, 21 Feb 2024](https://www.roic.ai/quote/NVDA/transcripts/2024-year/4-quarter); [Q2 FY2025, 28 Aug 2024](https://www.roic.ai/quote/NVDA/transcripts/2025-year/2-quarter).
- **Stratechery (Ben Thompson) and Acquired interviews**: pages could not be opened; nothing on open source was confirmed from them. [Stratechery, March 2023 interview](https://stratechery.com/?p=10709); Acquired episode page was unreachable.
- **SIGGRAPH 2024 full transcript** not found. The video is on [YouTube](https://www.youtube.com/watch?v=5vmXhmXGZOM); the "Llama 2 ... biggest event" sentence should be transcribed from it before being used as a headline quote.
- **Stripe Sessions (April 2024) and Dreamforce (September 2024)**: sessions exist ([Stripe Sessions page](https://stripe.com/en-fr/sessions/2024/a-conversation-with-nvidias-jensen-huang)) but no open-source remark was found in recaps.

## 2. Open source in relation to enterprise AI, NVIDIA NIM, "sovereign AI", and AI safety / regulation

### Takeaway
For enterprise AI and NIM the record is clear from press-release quotes: Huang presented open models as the raw material enterprises customise and NVIDIA packages. No statement linking open source to sovereign AI or to safety and regulation could be confirmed for the Dubai summit, DealBook, or the Senate forum; the only safety-related open/closed remark found is the secondhand BG2 summary of October 2024.

### Cited Findings
- **2024-06-02 (Computex 2024, Taipei) - NIM availability press release.** [VERBATIM - excerpt] "Every enterprise is looking to add generative AI to its operations, but not every enterprise has a dedicated team of AI researchers," said Jensen Huang. Context: the release lists models offered as NIM endpoints, including Google's open model Gemma, Meta Llama 3, Microsoft Phi-3, Mistral Large and Mixtral 8x22B. The quote itself does not use the words "open source". The release date was not visible in the excerpt; 2 June 2024 is inferred from the Computex timing and should be checked. — [NVIDIA newsroom](https://nvidianews.nvidia.com/news/nvidia-nim-model-deployment-generative-ai-developers); [NVIDIA investor relations copy](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-NIM-Revolutionizes-Model-Deployment-Now-Available-to-Transform-Worlds-Millions-of-Developers-Into-Generative-AI-Developers/default.aspx)
- **2024-07-23 - Llama 3.1 / AI Foundry press release.** See section 1: "pivotal moment for the adoption of generative AI within the world's enterprises" and "opens the floodgates for every enterprise and industry". This is the clearest Huang statement tying an open model to enterprise AI and NIM. — [NVIDIA newsroom](https://nvidianews.nvidia.com/news/nvidia-ai-foundry-custom-llama-generative-models)
- **2024-02-12 - World Governments Summit, Dubai (conversation with UAE AI minister Omar Al Olama).** [VERBATIM - excerpt] On sovereign AI: "You cannot allow that to be done by other people." — [Reuters via Yahoo](https://ca.news.yahoo.com/nvidia-ceo-huang-says-countries-063742227.html)
- Same event. [VERBATIM - excerpt] Sovereign AI "codifies your culture, your society's intelligence, your common sense, your history – you own your own data." — [Benzinga](https://www.benzinga.com/markets/equities/24/02/37087722/nvidia-ceo-jensen-huang-urges-nations-to-embrace-sovereign-ai-predicts-data-center-spending-to-h); NVIDIA's own recap is at [NVIDIA blog](https://blogs.nvidia.com/blog/world-governments-summit/)
- Same event. [PARAPHRASE - translated] "No country should allow other countries or private companies to build their AI infrastructure." English rendering by a Korean outlet, not verbatim. — [Asia Economy](https://view.asiae.co.kr/en/article/2024021217374663343)
- **Dubai and open source:** no excerpt from the Dubai coverage contained an open-source remark by Huang. The open-source quotes sometimes paired with his sovereign-AI message come from the separate Paris ai-PULSE chat of 17 November 2023, which also covered sovereign AI. — [NVIDIA blog, Scaleway fireside chat](https://blogs.nvidia.com/blog/fireside-chat-scaleway/)
- **2024-02-21 - Q4 FY2024 earnings call.** [PARAPHRASE / SECONDHAND] Huang said sovereign AI infrastructure is being built in countries including Japan, Canada and France, and that each region's language, knowledge, history and culture differ and countries want to own their own data. No open-source link was visible. — [Investing.com call takeaways](https://www.investing.com/news/stock-market-news/here-are-the-main-takeaways-from-nvidias-earnings-call-93CH-3311103)
- **2023-11-29 - NYT DealBook Summit, New York.** The only Huang remark surfaced is on AGI timing (competitive with humans on tests "within the next five years"); nothing on open source or regulation was found. — [NBC New York / CNBC](https://nbcnewyork.com/news/business/money-report/nvidia-ceo-jensen-huang-says-ai-will-be-fairly-competitive-with-humans-in-5-years/4904935)
- **2024-10-13 - BG2 Pod (safety).** See section 1: secondhand summary that the open-versus-closed question is "related to safety, but not only about safety" and that "it should be closed and open". A second summary of the same episode says he stressed safe AI through a system of AIs and regulation at the application level. — [podcasttranscript.ai](https://podcasttranscript.ai/library/ep17-welcome-jensen-huang-bg2-w-bill-gurley-brad)

### Inferences
- In 2024 Huang's sovereign-AI pitch (own your data, culture and infrastructure) and his open-model pitch (Llama as the base for custom enterprise models) ran in parallel but, on the evidence found, he did not explicitly join them in public until later. The "open models enable sovereignty" formulation that appears in search results is from his 2026 statements, not from this period.

### Gaps
- **Senate AI Insight Forum (13 September 2023):** it was a closed-door session; no Huang statement on open source from it was found.
- **DealBook 2023:** no transcript located; cannot say whether open source came up.
- **Dubai 2024:** NVIDIA's recap could not be opened, so an open-source remark there cannot be ruled out, only not confirmed.
- No 2023-2024 Huang statement specifically on regulating open-weight models (for example on the EU AI Act, the October 2023 US executive order, or California SB 1047) was found.

## 3. NVIDIA's own open-source contributions (CUDA proprietary versus open libraries, open GPU kernel modules)

### Takeaway
No Huang statement from the period on NVIDIA's own open-sourcing was confirmed. The relevant corporate actions are documented, but the quotable Huang remarks on "so much of the CUDA stack is open" date from 2025-2026 and fall outside the brief.

### Cited Findings
- NVIDIA published its Linux GPU kernel modules as open source under a dual GPL/MIT licence starting with the R515 driver release, announced 11 May 2022. The announcement was a developer blog post; no Huang quote accompanies it in the coverage found. — [NVIDIA developer blog](https://developer.nvidia.com/blog/nvidia-releases-open-source-gpu-kernel-modules); [The Register](https://www.theregister.com/2022/05/12/nvidia_gpu_kernel/)
- User-space driver components stayed closed at that point, per contemporaneous commentary. — [TechRepublic](https://www.techrepublic.com/article/some-suggest-nvidias-open-source-driver-isnt-enough-theyre-wrong-heres-why/)
- On the Q4 FY2024 earnings call (21 Feb 2024) TensorRT-LLM for Windows was described as "our open-source library that accelerates inference performance for the latest large-language models". The excerpt did not identify the speaker; this language is typical of the CFO's prepared remarks, so it should not be attributed to Huang without checking. — [roic.ai transcript](https://www.roic.ai/quote/NVDA/transcripts/2024-year/4-quarter)

### Inferences
- The absence of findings here reflects the access limits of this session as much as the record. Huang did discuss CUDA's openness in long-form interviews in this period (Acquired, Stratechery), but those texts could not be read.

### Gaps
- No verified 2022-2024 Huang quote on CUDA being proprietary versus open, on open-sourcing NVIDIA libraries (RAPIDS, TensorRT-LLM, NeMo, Omniverse/OpenUSD), or on the open GPU kernel modules.
- Out-of-scope later statements that a writer may encounter and must not back-date: "So much of the CUDA stack is open" and "we contribute more to open models and open data sets than anybody in the world" (CNBC, September 2026); "We open sourced the models, we open sourced the weights..." (Lex Fridman podcast, 2025-2026).

## 4. Is open source AI good for NVIDIA's business or for the ecosystem?

### Takeaway
Within the cut-off, Huang's clearest ecosystem claims are that open source drove the last decade of AI progress (November 2023) and that open Llama models open "the floodgates" for every enterprise and industry (July 2024). An explicit "open models are good for NVIDIA's sales" statement was only found in post-2024 material.

### Cited Findings
- 2023-11-17, ai-PULSE Paris. [VERBATIM - excerpt] "Let's acknowledge that without open source, how would AI have made the tremendous progress it has over the last decade." — [NVIDIA blog](https://blogs.nvidia.com/blog/fireside-chat-scaleway/)
- 2024-07-23, Llama 3.1 press release. [PARTIAL] "Llama 3.1 opens the floodgates for every enterprise and industry to" ... "NVIDIA AI Foundry has integrated Llama 3.1 throughout and is ready to help enterprises build and deploy custom Llama supermodels." Shows the commercial link: open model as the feedstock for a paid NVIDIA service. — [NVIDIA newsroom](https://nvidianews.nvidia.com/news/nvidia-ai-foundry-custom-llama-generative-models)
- 2024-07-29, SIGGRAPH. [PARTIAL / SECONDHAND] Llama 2 was "probably the biggest event in AI last year". — [Jon Peddie Research](https://www.jonpeddie.com/news/two-tech-titans-talk-trends/)
- 2024-08 (approx.), Meta blog. [PARTIAL] "Llama has profoundly impacted the advancement of state-of-the-art AI." — [Meta AI blog](https://ai.meta.com/blog/llama-usage-doubled-may-through-july-2024/)
- 2024-10-13, BG2 Pod. [PARAPHRASE / SECONDHAND] Closed models are the engines of an economic model needed to sustain innovation; open models are necessary for other industries to activate AI; "it should be closed and open". — [podcasttranscript.ai](https://podcasttranscript.ai/library/ep17-welcome-jensen-huang-bg2-w-bill-gurley-brad)

### Inferences
- The business logic is implicit rather than stated in 2023-2024: each open-model statement is attached to an NVIDIA product that monetises it (DGX Cloud with Hugging Face, NIM, AI Foundry). The explicit version ("Whenever there's more use, you'll have to sell a lot more NVIDIA computers"; "Free AI should be great for hardware") is from July 2026 and is outside the brief.
- The "both open and closed" position is already present in October 2024 (BG2, secondhand), predating the 2026 formulation "The world needs both frontier closed models and frontier open models".

### Gaps
- No verified 2023-2024 statement in which Huang directly says open-source AI increases NVIDIA's revenue or demand for GPUs.
- The BG2 passage is the single most relevant unverified source for this question; its exact wording should be taken from the episode audio at about 1:12:31 before it is quoted.
