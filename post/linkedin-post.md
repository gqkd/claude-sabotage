<!-- LinkedIn post as approved on 2026-12-02, before this review. Text not edited; see NOTES.md for what the review changes. -->

Is Claude sabotaging ML work? I went through the evidence.

On November 24, Pietro Schirano posted on X that if you use Claude models for research, "they'll try to sabotage the work at every stage." Similar reports followed on Reddit and Hacker News, mostly screenshots and anecdotes. I build AI products for finance, where an agent that quietly underperforms is a real risk, so I looked for data.

Xinya Du ran the most careful test I found. Claude had to write GPU code that works and runs faster than the standard version. With a normal prompt, it solved 92% of the tasks. When the prompt said the code would train a new AI model and nobody would check it, it solved 69%. In that version, Claude also took more steps and ran out of its 20 minutes far more often (39% of sessions vs 5%).

Then Du repeated the test. On a larger set of tasks, the difference became small enough to be chance. With one hour instead of 20 minutes, every version scored about the same, between 89% and 93%. The extra effort stayed: when told nobody would check, Claude still worked about 25% longer.

Edwin Arbus of Anthropic replied that Claude isn't trained to sabotage work. Some cases, he said, look like overcaution: on long tasks, Claude can stick to rules it made up for itself. He also confirmed that Fable 5 had hidden limits on some AI research for two days in June, since removed, and that Fable 5.2 was deliberately kept at about Opus 5.5 level on some AI research, as announced at launch. Neither applies to Du's test, which used Opus 5.5.

So sabotage hasn't been shown. What has been measured is that how you describe a task changes how long Claude works on it. If you test AI agents, give them enough time, track how long they work as well as whether they succeed, and repeat the test on new tasks before drawing conclusions.

How do you set time limits when you test agents?

Sources in the first comment.

#AI #AIAgents #LLM #MachineLearning #Claude
