---
title: "Lauren Tan Reveals How 30+ AI Agents Ship PRs While You Sleep"
source: "https://www.youtube.com/watch?v=6hxp0SpGxz8"
author:
  - "[[Ai insider]]"
published: 2026-10-11
created: 2026-11-27
description: "“Right now, I’m running 30+ agents in a loop with /pstack. I shipped 1,000 PRs last month—and this month, I’ll 2x that.”Lauren Tan says she woke up to 20 pull requests that had already landed. Her jo"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=6hxp0SpGxz8)

“Right now, I’m running 30+ agents in a loop with /pstack. I shipped 1,000 PRs last month—and this month, I’ll 2x that.”  
Lauren Tan says she woke up to 20 pull requests that had already landed. Her job is no longer just writing code; it is building and directing a team of AI agents.  
In this one-hour session, she explains how to build an effective team of agents that works around the clock:  
Skills → Verification → Cloud Agents → Parallel Execution → Overnight PRs  
What you’ll learn  
Use /pstack to package repeatable engineering skills and playbooks.  
Run agents with /goal, /loop, and /swarm.  
Let Grok Bot routines collect bugs, user complaints, and feature ideas.  
Route work to cloud agents that continue while you are offline.  
Require agents to verify their work before it is trusted.  
Scale from one reliable agent to many agents working in parallel.  
The key is not “run more agents.” It is making one agent trustworthy enough that you can safely run many tasks in parallel. Tan’s public workflow uses pstack skills, Grok Bot routines, cloud agents, and verification loops so agents can own, verify, and ship tasks end to end.�  
Research → Build → Launch → Improve  
Worth more than any $500 agentic engineering course.  
#LaurenTan #GrokBot #SpaceXAI #pstack #AIAgents #AgenticAI #CodingAgents #AIEngineering #Automation #GitHub #FutureOfWork

## Transcript

**0:00** · Thank you so much for joining.

**0:02** · Thanks for having me. Yeah, very excited to be here. Big fan of yours.

**0:06** · And a huge fan of yours. I think \[laughter\] people have been talking about this like it's like the meeting of the skill minds. The skill Mount Olympus or something. Cuz both of us have very popular skill libraries.

**0:17** · I'm not As I was saying before we started, I've not used a ton of yours and like I want to get all of the juice out of your brain so that I can go and use it properly and use it better.

**0:27** · I think where I want to start with this is you gave a talk um pretty recently like about 10 days ago and posted on X which went absolutely nuts as about how I shipped 2,500 PRs last month to production, got about 3 million views or something on X and I watched it and I loved it and I recommended it and I kind of want to run this as almost like a Q&amp;A of that talk basically of giving you Cuz I just I just had tons of questions about it and I wanted to dive into it.

**0:58** · And I think where I want to start is you talk about a trust ladder with agents where you as you trust agents more, you can get them to do better and better things and or scale them to up to use more and more agents. So what is your story of how you climbed the trust ladder and how did that work when like you got SpaceX and started climbing more and more?

**1:23** · So I think this the the journey sort of began even before I joined Cursor which is now SpaceX AI. Uh so the story is um after Meta so I I used to work at Meta on the React team. \[snorts\] Uh I took a month off cuz I was feeling kind of burnt out. And of course when what do what do you do when you're burnt out? You go and start a new side project.

**1:47** · Um and so I started a side project, you know, I was of course using AI to to write code.

**1:53** · Uh but then I started to realize uh you know, I was spending like so many hours just micromanaging one agent, right?

**2:01** · you know, at the time, this was back in February maybe, February during early February or January. You know, people were really obsessed with this idea of like orchestration. This was like, you know, before you know, things like Cursor, you know, like the agents window was had become popular.

**2:16** · So people were still in like like you know, in their terminal and they were all talking about okay here you know, I built a custom orchestrator, right? And so of course I had I was a bit by that. And \[snorts\] you know, as I was building my toy project, uh I got by oh how do I make my AI coding setup more efficient?

**2:36** · And so you know, I I kind of started the journey there where I just you know, took a step back and realized you know, I I was spending all this time micromanaging a single agent. You know, I was creating skills and I was like finding it quite difficult to measure the output or the the results, the impact of the skill as well. So I was kind of flying blind, but I was you know, iterating really fast.

**3:01** · Um and um so that project eventually sort of became the basis of P stack even though I didn't know it at the time.

**3:11** · Um and a lot of some tricks I had learned like building that early set of skills. Actually it's still open source if you want to if anybody wants to take a look. It's on my GitHub like potato slash a noodle n o o d l e. Um and in there you will see some skills and a brain directory.

**3:30** · And so I was really interested in this idea of how do I you know, extract my own ability if that makes sense and give it to the agent, right? Because I was I I realized that you know, all I was trying to do was trying to teach the agent to write code more like me, you know, do do you do workflows more like me. So you know, the skills were like an entry point to doing that.

**3:54** · Um and then you know, after I joined Cursor uh I was starting to work on the agents window and uh uh had a lot of performance issues. Uh you know, it was it was pretty laggy.

**4:05** · Uh and so since I had experience working on React, I was asked like, hey, do you want to come and help out with the agent's window?

**4:12** · Um and so the the the beginning of the Cursor journey was very manual.

**4:20** · \[snorts\] Uh I was deep in like looking at like flame graphs and heap snapshots and trying to see like why exactly is the app so slow?

**4:28** · Uh but then coming back to the same realization that you know I was sort of the bottleneck. Uh I was doing everything manually. I was sort of the meat proxy in a way. I was the meat proxy between my agent and Chrome DevTools. Uh and I was like really annoyed by that.

**4:43** · And what month of the year is that let's say? Where are we in the timeline?

**4:47** · Uh so I joined Cursor in March. So this is like early early April probably. Early April is when you know \[snorts\] I joined and I didn't have any skills. I had I sort of abandoned my personal skills because I didn't think they'd be relevant anymore.

**5:03** · Uh but then working on the agent's window and now working on Grokbot uh I sort of realized that a lot of the lessons I had learned from those skill time building the the initial set of skills were very relevant, especially around things like verification, uh you know being very rigorous in your work um because I think agents from my experience even the the frontier ones tend to tend to take shortcuts. Uh they tend to do the easy thing.

**5:37** · Uh so a lot of the skills that I've built have been around how do I make the easy thing the right thing? You know how do I make that the best thing?

**5:47** · The idea of sort of distilling your expertise and turning what you do every day into processes, that's something that feels super familiar to me. That's exactly what I've been doing with the skills. And I suppose there's something in that which is a lot of people think domain expertise is getting less useful now as people uh start to rely more on AI.

**6:10** · Where what do you think about that just as a sort of vibe check before we start talking about agents?

**6:16** · I actually feel like domain expertise is is more important than ever. You know uh \[clears throat\] I think I wrote this on my X at some point, but you know at times I sometimes think of you know AI as this like especially as the models get smarter and smarter and more capable and the frontier models are just getting so good. Like I love Opus 5.5 by the way.

**6:38** · \[snorts\] Um uh you know as the models get really really really good it almost becomes like the bottleneck is no longer the agent, right? It becomes your ability to express your intent in your goals in a clear way that \[snorts\] the agent can understand and actually carry out.

**6:58** · And that's where I think you know like people with a lot of domain expertise are extremely have a have a huge advantage in my opinion, especially if you're a little bit like you know tech techno curious.

**7:10** · You know so I I think of people like you know like uh like a doctor or a lawyer or you know someone who who has a deep expertise in a particular non engineering domain and if \[snorts\] they're actually just a little bit tech savvy and they can figure out how to use agents they can actually build really really great products, right? If they if they have a clear enough vision in their head and they can articulate it in a way that the agent can build it, you know?

**7:34** · I think that that is really the the bottleneck these days is is like the transfer of your intent, right? And your vision to the agent.

**7:48** · Yeah, I've been obsessed with language basically since agents um dropped I'm just obsessed and thinking constantly about the the composition of words, how I can make things sharper, what um what might be hidden in the phrases that I'm using.

**8:04** · And it's and finding what I love is when you find a word that the agent then hooks onto and then goes, okay, I'm going to reinforce that word. I'm going to reuse that in my thinking traces. You know, I found that with um TDD was an early example of that. A lot of chat about TDD recently of like, you know, people say, should you use TDD with agents? It doesn't matter. What you're doing is you're getting the agent to think about TDD, getting it to write tests, getting it to prioritize things in a different way than it did before.

**8:32** · And that's why sort of grilling I think works effectively because grilling is a Yeah, yeah. It it draws those words out of you, right? Or or at least it helps the agent understand your thinking so that it can propose those words to you and you can pick up and say, yes, exactly that.

**8:49** · Uh I've actually copied some of the the tips that you've shared as well where you know, one of my favorite ones that you've shared recently or or not or like maybe in the past couple of weeks is about \[snorts\] uh reducing or eliminating tautological tests. Like one of my pet peeves of agents is like all of the useless tests that they write.

**9:06** · \[snorts\] And so, you know, that was one thing where, you know, the word tautology, right, is is is I guess, you know, not many people necessarily know that if if especially if English isn't your first language. But there's a lot of meaning to that word and it's like it's almost like compressed, right? Like you compress a lot of intent and meaning into words.

**9:27** · And so I I I totally agree with you like I think language I've always been interested in language actually. Uh like programming languages, natural human languages and how they came to be. And it's so interesting that now with agents it's sort of like this meeting of natural language with programming language, but it's all it's all language under the hood. It's all communication.

**9:48** · Totally. I did a drama degree, right? So you know, I've been thinking about language and Shakespeare and stuff a long time and so this all feels very familiar.

**9:55** · Yeah.

**9:56** · Um so okay, there's sort of before we get into like because I think the thing I want from you is like software factory stuff, right? Software factory is the big buzzword. Software factory is the thing that I'm thinking about too. I'm sort of releasing a course in that direction too.

**10:11** · Mhm.

**10:12** · And it's this sort of scaling yourself up to unrealistic numbers of PRs basically or PR numbers that sound ridiculous to people who don't understand how this works. So where I want to get to is sort of from people who are doing kind of like one to five agents today up to you know hundreds of agents running at once and how that sort of functions. And so I'd love to hear about your metaphor of the Michelin kitchen instead of the software factory cuz I think that says a bit about the way you think about this stuff.

**10:43** · Yes.

**10:45** · Yeah, I I I've I've never really liked the term software factory. Not because you know it's not accurate but I think I think the a lot of people when they think factory right they don't necessarily equate that with quality or craft right things which are very important to me and a lot of people and technologists who work you know building products we care about the user experience we care about the things we're building.

**11:12** · So while so while I do think software factory is an apt term it also I guess maybe conjures up negative you know maybe sometimes negative connotations.

**11:21** · So Michelin kitchen is the thing that I've sort of landed on where it's much more I feel like it's much more aspirational and uh I like the metaphor a lot cuz you know I like food. I'm called potato of course \[snorts\] and I like cooking and I see a lot of parallels right like with food right when you're cooking a meal for yourself for example \[clears throat\] it's both utilitarian like you're trying to just feed yourself right and and survive uh but it can actually be transformed into art right and that's what what a

**11:52** · Michelin starred chef or even just a chef or cook can do with food is take something very ordinary and turn it into a delicious meal that you know takes you back to your childhood days or something like that.

**12:05** · Um and so it almost like mirrors that trust letter that I talk about where uh you can sort of imagine your own journey as a home cook, right? As a home cook, you are doing all of the food, the cooking yourself. You cut all the vegetables, you do all the prep work, you do all the cleanup. You know, you are the one man or a one woman show, really.

**12:31** · And it's an interesting thought experiment like, okay, if you were to cook a meal and then you add people, right? Your your your your partner joining you, your brother, your sister, and now suddenly you have your whole family in the kitchen. I think most people would get very stressed by that, right? The thought of oh, so many people are just mocking around in my kitchen. They have no idea where all the utensils are.

**12:52** · They're making a mess in the kitchen and that's of one person in the kitchen at once.

**12:55** · Yeah, absolutely.

**12:55** · So I feel like that that's really out because when you ask yourself that question of how do I go from being a solo cook, right? To having an army or even not not even an army, but a few sous chefs, right? That that are helping me in the kitchen. How do I think about dividing the work in a way that makes sense? You know, I'm not dividing work just for the sake of it, but in a way that actually makes the sum the the better than, you know, the total of its parts.

**13:24** · And so the Michelin kitchen metaphor to me like works really well in that regard because, you know, as a chef, you're you know, if you become a chef, you're in a position where you're not necessarily cooking all the food yourself anymore, but you are thinking you're almost like the tech lead, right?

**13:42** · For the kitchen where you know, chefs have to think about, you know, not just cooking, but they have to basically organize the whole kitchen and they're like the CEO of the kitchen. They have to think about when to order ingredients, how do you store them, how do you prepare them, when do they have to be prepared. You know, it's a whole it's a whole job, right? That's not just cooking.

**14:03** · And I think that again it mirrors so much of how engineers write code today where you are not writing the code yourself anymore. You have agents, right? But you as the human are still responsible for final outcome, right? Your name still is associated with the work that you do, your reputation.

**14:21** · And you know, so how you set up your kitchen, right? And how you set up your skills, your environment, your codebase, I think are ultimately the new ingredients that go into um building product.

**14:37** · Yeah.

**14:37** · I think what I love about your approach is the amount of focus that you put into the environment that the agent operates in, right? Because I think a lot of people they think, right? The agent is good. I'm probably not going to be able to make it better. Let's just trust what these magic model people have put into the harness and the model combination. Uh there's nothing I can really do. Like I can't mess about with Claude Code's internals or something or whatever you're using.

**15:02** · Um but what I love about your approach, and it's something I advocate for too, is that you can change the environment the agent operates in, right? You can make changes in the codebase and also give it tools for verification as well and allow it to verify its own work. So the thing I I loved about watching that talk is the amount of focus you put in verification and like that is the lever that you can start to generate trust. Can you talk about that and what that concretely looks like?

**15:32** · Let's start like looking at practical ways that people can improve their own processes, their own kitchens.

**15:39** · Yeah, I've I've I've said this a lot actually that you know, even if you don't use P-Stack or you know, your skills, I think that the single most important skill that should be in your toolkit is verification because without verification and for for by the way for those watching who don't know what that means, it's this idea that you can give you can sort of give your agent uh hands and eyes in a way it that's the the analogy I like where the agent is able to run the code, right?

**16:11** · And actually uh \[snorts\] interact with it like a normal human user would and also do things like you know, debug it, you know, take traces and snapshots.

**16:22** · Um, and uh, funnily enough, like that was actually the first skill I built when I joined Cursor, uh, that gave me a lot of That was That was the thing that actually started to let me ascend the trust ladder a little bit in a way that some of the other skills I had looked at or built had not really let me through.

**16:40** · Because no matter how good, you know, some of the other skills were like the how skill, the why skill, the unslop skill were, I was still relying on me, right, as the proxy between my agent and the output, so that, you know, if the agent can actually see the result of its work, there's no way it can actually iterate. Right? And so this is where people start to talk about loops, this idea of a loop.

**17:04** · And really, I think the term loop, you know, seems kind of uh, almost abstract, like people are like what what what what is a loop? What is an agent loop? But really to me, like the most important part of a loop that allows it to be a loop is the verification part, because the agent is able to to verify its own work.

**17:23** · And uh, you know, that takes you out of the equation where now I can actually do something like So the very One of the very first use cases I had for verification was, you know, like the performance work that I was doing on Cursor's agent window.

**17:38** · And I want I wanted to get to a point where I could do something called hill climbing, uh, which is a term that I I think the labs uh, talk about a lot, which is this idea that, you know, you have some kind of rubric or a way to judge or score something. And now because you have a loop, you can have an agent continually try to make improvements to that.

**17:59** · Uh, I think Carpathy, Andre Carpathy also famously released uh, something called auto research that has a lot of these ideas. Um, but yeah, verification I would say is probably the most important skill in P SAC, uh, and many \[clears throat\] other, you know, tool sets. \[snorts\] Uh, and I think it's the most important thing to focus on. So a lot of the a lot

**18:24** · of I spent a lot of time actually, you know, tuning the verification, the creative verification skill um and also internally the the we have so many verification skills now like every app that Cursor has or SpaceX AI has has a uh verification skill that is auto maintained as well uh and it's become critical infrastructure for our team cuz everybody uses it.

**18:49** · And you went pretty far with that too, right? Like you had a um in your talk I saw that you actually built a custom CLI for that too. So what does that CLI do?

**18:57** · Like how does it execute things and why did you I mean that's proof of how deep you're going, right? Of how much you're pushing that.

**19:04** · Yeah, so this is actually a tip I learned early on where uh I guess you know back in January or or or late last year the thing that people were very concerned about was context window, right? That was the big the big topic at the time was how do I you know manage the context

**19:24** · window because you know compaction summarization wasn't really that good yet and \[snorts\] people were always people had this there was almost this meme in the community that you know \[snorts\] once your agent summarized or compacted once it would become sort of stupid, right? For the rest of your session. So there was a lot of thinking around like you know being very efficient with your context usage. And so that was actually the inspiration for some of the uh the CLI work inside of the verification skills.

**19:57** · I guess now it's less so about context because uh you know agents are much better or harnesses have gotten a lot better with summarization. Um I still think there's some benefits to you know uh having a clean context window.

**20:15** · Uh so the CLI is really just more of a way for me to take the deterministic parts of what the skill does and encode that into a script or a CLI to reduce to kind of take away the judgment that would otherwise unnecessarily be used because with judgment so that I also think of you know agents and skills and sort of like it's like a gradient.

**20:40** · You have some parts of the work refactor some code, right, from one pattern to another. That's very mechanical, right? You don't you don't need a agent to think about it and come up with it in a novel way each time, right?

**21:09** · And so that that was really the inspiration for the CLI and you'll see this in a lot of the other skills that I built is like I try to extract out the deterministic parts and turn that into code and just leave only the parts that actually require judgment to the agent.

**21:25** · So in a way I think of the CLI is kind of like your wrapper, right? It's a wrapper with some light instructions around how to use these custom tools that are inside of the skill.

**21:34** · Um but yeah, I don't think the CLI is really that interesting in its own really. It's not like a novel piece of software. It's just something that interacts with like Playwright and the Chrome DevTools protocol and calls a bunch of APIs. It's like it's just a bunch of glue.

**21:49** · No, it's fascinating cuz it's a way of hiding information from the skill, right? It's a way of conserving the skill, keeping the skill quite small, I imagine, and then you're able to delegate more of the complicated deterministic stuff into a script within the skill. So you it's almost you're compressing information and making the agent do more consistent things more consistently.

**22:10** · Yeah.

**22:11** · fascinating. I really like and it it also \[clears throat\] helps I guess if you care about context window, it it does help because now the agent doesn't need to uh you know reinvent uh things cuz uh one thing I had noticed early on when we didn't have a CLI was that uh while the the agent would try to verify its work, but it would basically rebuild the world each time and then every agent did it differently. And I was starting to notice like that's very inefficient, right? I was wasting it it was actually not just about context usage, but also speed, right?

**22:43** · Like as now an agent had to actually go off and write the scripts or the CLI and test it and you know and it doesn't work and the last agent did it and it worked, but I discarded it. So it was just very obvious at that point like I should just turn this into a CLI and put that inside of the skill uh so that every agent that uses it now benefits from that same piece.

**23:04** · Um but I I also think like you know it's a good push for people to think about is how much of your skills and rules could actually be deterministic.

**23:15** · Um that's like another core thing or or one of my core principles that I like to think about is yeah how do I uh make very efficient use of determinism and non-determinism and you know let agents shine at the non-deterministic parts, right? Cuz that's what they're trained to do. Um and the other parts which are much more mechanical or you know straightforward can be just pure determinism.

**23:44** · Um and you see this as well for things like doing migrations um which is another big thing that I've I've talked about is you know going from one technology to another, especially one that is better for agents, right? And as a lot of how you can do that migration is I think through things like scripts and CLIs, like the deterministic parts like code mods, you know like crawling the AST, the abstract syntax tree and transforming code literally mechanically, right? Like a script does it for you instead of that agent.

**24:17** · Totally makes sense. I I mean I think what there's another thing there which is you're taking stuff away from the agent and you're kind of putting it in the environment too a little bit, which is, let's say, you have a a thing that you notice the agent always gets wrong, you want to make that um just impossible within the environment. And that sort of comes down to code quality as well. I mean, I talk about a lot like having a what a good codebase means, right?

**24:47** · What is a good codebase? And I there's a definition I like, which is a a good codebase is a codebase that's easy to make changes in, right? Easy to um change stuff without things screwing up. And that means that you have a lot of guard rails, that you have a lot of um the agent or the human is constrained to very narrow paths. And that's again something you talk about in your talk.

**25:11** · And you talk about this not only on the kind of sort of automated checks side of things, so linting and time checking, blah blah blah, but also in the way you design abstractions. And you guys even I think built a framework uh for your agent to work in too.

**25:27** · I think what I'd love to hear is you obviously think of that as very important, right? And that's how important is that compared to other things you could be doing, like building features or shipping work?

**25:39** · Yeah, I think that's uh I almost feel like the new job of the engineer is really to to spend time on the environment. Um I almost actually wrote a tweet about this yesterday, but I but I didn't.

**25:51** · But I think that I think that you you know, if you if you haven't really spent time, you know, building trust in your agents and building skills and tools, you can get stuck in this mode where you're very low on that trust ladder, right? You don't have a lot of trust in your agent's work. And so the only way to cope in that when you're in that situation is just to kind of lock in and micromanage agents, and that's very time-consuming.

**26:17** · And when you're stuck in that mode, you don't really have the luxury to think about, you know, uh higher level things like like like making yourself more productive in the same way that uh I guess analogy would be like if you've never taken the time to learn like your tools or as a developer when you're writing code yourself and you know you you you have never heard of VS Code, you've never heard of Vim, you only knew about Notepad \[laughter\]

**26:47** · uh and you hadn't hadn't even heard about Git. That's sort of the analogy.

**26:50** · It's like you you haven't spent the time sharpening your own knives, right? And so of course if you have a dull knife, then everything is going to take a long time um and you know you're you're just going to be and and especially if you know deadlines are looming, then you don't have the now you're stuck in this rut, right? Where where you you you don't have sharp knives, you don't have good tools, but you're under all this pressure to ship, right? And so all you can do is just focus on that.

**27:18** · But I do think that you know if you can find yourself the time to actually spend time thinking about your setup, it's again going back to the cooking you know analogy. It's like uh you know if you for example if if cutting cutting cutting the garlic is like super slow, right? There are garlic mashers, right? You can you can buy and you put it in the thing and you like squeeze it out, right? It's super fast.

**27:43** · Uh machines and tools are invented for a reason, right?

**27:47** · And so if you're operating a Michelin kitchen and your your your cooks had no tools, then of course everything is going to be extremely inefficient, very very you know every every every cook is going to make something up of their own.

**28:00** · So I think the tools and the determinism to me are you know taking that part away and and just like you said about constraints as well, it's the constraints are are to me as well like uh actually a slight tangent on that is uh I I think we should talk about TypeScript cuz like we we actually both share like a background in TypeScript where you obviously have done a lot of work with TypeScript and Total TypeScript and you know you're a leader in that space and I uh had adopted TypeScript pretty

**28:31** · early and I had given like a talk or two at TypeScript Conf uh many years ago. And so one of the talk that I did actually was about type systems and constraining the constraining types.

**28:44** · Like one of my most favorite things about TypeScript is actually type narrowing, right? This idea that you go from a very broad type, right? That could be anything and then you through type guards and you know type narrowing and you know runtime checks, you can actually narrow the space and say like oh this isn't just a string. This is a very special type of string. It's a constant, right? Like I I I determined that through the type system.

**29:10** · And in a way it's like uh there's a lot of parallels I think to that with constraints in your codebase where is it you're you're constraining the space, right? If you if you think about category theory as well, you know you're constraining the the number of possible types, right? That can can exist.

**29:30** · And you're saying there's only one type, right? And for for us like that framework that I'm building called Dune uh it's not an open source framework. It's the the way I describe it to people it's it's kind of like a internal Next.js for our Electron apps.

**29:47** · Uh but it comes with a lot of really really restrictive lint rules and the codebase is designed in a way that there's really only one way to do something. So we make use of we make use of a lot of conventional patterns.

**30:01** · So like features all go into a specific directory. Well every feature has its own directory as an example. You know there's like a a thing that discovers features like through a registry and like calling the codebase and stuff like that. But this conventional pattern and the lint rules make for an environment where it's actually very hard to write bad code.

**30:26** · And that sort of frees up the it both frees up your own mental uh you know capacity as well as the agent sort of doesn't have to think about that anymore where it's just like, oh, there's only, there's I should just, if I want to add a new feature, it just goes in the feature, the new feature directory. Now the code goes in there and I'm not going to append to a god file, right?

**30:47** · That was really actually the inspiration for those feature directories is the very first couple of versions of Grogbot were composed of like eight god files which were like at least 10,000 lines long if not longer. And so I I kind of had to break it up into smaller pieces.

**31:09** · Uh but I was just observing, you know, actually that's another important part is observing how agents fail and then every time you see a mistake, every time you see something that could be done better, you think, you step back and think, how do I turn this into a lint rule? How do I make it so that the codebase makes this impossible, right?

**31:28** · And it comes back to me for my, you know, my background learning TypeScript and types, uh type systems is how do I constrain the space so that you know, I know precisely what I'm working with and I think, yeah, there's a lot of parallels there.

**31:43** · Totally makes sense. And I mean, it's funny that you mentioned TypeScript and god files in the same \[laughter\] sentence because TypeScript famously has a 25,000 line type uh god file I realize the irony of that.

**31:54** · \[laughter\] Although I don't know if they've rewritten that in Go. I they probably haven't, they?

**31:58** · Um okay. So environment is important. You should watch your agent like a hawk to make sure that any mistakes it makes you turn them into things in the environment. And the benefit of the environment is you're not overloading your agent, right? In terms of rules, in terms of things it has to remember. It's just in the environment and so it stumbles into the rules and um you know, bounces off them and hits them at the right moment.

**32:24** · So okay.

**32:25** · We still haven't talked about the 2,500 PRs. Where did those come from? Like how do you, you've built your trust ladder, you've worked on your environment and you understand, okay, um I now want to scale up.

**32:37** · So what are the mechanics of that scaling? Are you um initiating 2,500 like chats per month? That can't be right. So, there must be Are there any kind of automated triggers that trigger stuff in your repo? Like how do you get the software factory kind of triggering work by itself?

**32:57** · Right.

**32:59** · Um I'll definitely say that the prerequisite to you know something like uh a very high volume of of pull requests um is the environment, you know, the the stuff we just talked about where I definitely would not have been able to do this if I had not spent the time you know thinking about the kitchen, right, and the knives and the tools for my agents.

**33:21** · And so in a way I I think of this as I've spent the time building one kitchen and one restaurant. And now I I'm in a position where I don't actually have to be there anymore because the environment, you know, the the same analogy, right? It works pretty well.

**33:39** · \[laughter\] You've opened a chain of restaurants, right? That's fantastic.

**33:42** · Yeah, exactly. It's like you're Gordon Ramsay and you know you you've taught your executive chef like all the tricks of the of coming up with a great menu uh and like the kitchen is set up really well. Everything's just perfect. And you're now in a position where you can open your second, your third restaurant.

**34:00** · And I guess I I sort of see each project that I work on, like each big chat is sort of like a restaurant, right? And And I'm I'm I I have multiple of them operating at the same time. And I'm sort of like helicoptering between them. Sometimes some more than others depending on how in the loop I am.

**34:20** · But yeah, definitely I think there are there there there are external triggers and context that those projects don't have that For a long time I was the proxy for that. So uh the best example I have is like you know you have a project that's working on a feature uh or you're trying to fix a bug and you're getting bug reports, But the bug reports are going to things like Slack or linear or X, right? And these are external systems that aren't connected to your inner loop.

**34:51** · So I I like to talk about this outer loop and the inner loop.

**34:57** · Uh I don't know if I'm using the definition correctly, but to me my inner loop is like basically my engineers, my agent engineers working on the code to and building towards an intent or snapshot of my intent, right? And the thing about that is that the snapshot can go stale, right? New information comes to light that I then have to be the proxy of and you know transfer that context to my agent.

**35:22** · So you know if you if you don't have these triggers pulling information back into the inner loop, then you sort of have to play that role where you're you're off you know in Slack or X or or whatever and you're gathering context, right? You're getting context about bug reports, about feature requests, about you know something someone said about you know our backend infrastructure has some limitation, you know all that information you have to ferry that across to your agent.

**35:53** · So that's where I think like tools like Grokbot are really good because they help you automate the outer loop as well. And when you connect those two loops, it's very very powerful because now all of a sudden your agents have the ability to get context for their for themselves, right?

**36:11** · If for example uh you know either through just as a simple example like maybe you have the Slack MCP, right? Or you have uh your own harness, right? That you've built a Slack subscription into for a particular Slack channel.

**36:27** · Now all of a sudden you can tell your agents okay subscribe to the Slack channel. Every time there's a uh you know bug report about something, go off and triage that thing, right? Go reproduce the issue, right? Using the verification skills that we've already spent time building, and all of those other skills that we've set up, so that I have a lot of trust, right?

**36:48** · I have a lot of trust that these agents can actually go off and understand the bug, you know, uh, verify that the bug actually still exists on main, and it wasn't something about, you know, maybe the user's setup or their data or maybe, I don't know, they didn't install a dependency or something like that.

**37:06** · Like, basically, I think, uh, creating that yeah, creating those two loops and connecting them is really very important part of the job these days, um, especially if you are thinking about how to scale yourself.

**37:24** · So a big theme here is really just like always thinking about like what where am I the bottleneck in this process? Why do my agents need me, you know, to answer this question? I I always like to think about that, and so I try to think about how do I actually get the agent to answer its own question, right? But not by hallucinating, not by guessing, but actually real data.

**37:46** · And you know, a lot of people talk about this idea of a company brain, right? Or a context graph. I feel like those terms are unnecessarily complex, uh, or even abstract. To me, it's just about, uh, how do I take information that my agent needs that I would otherwise have to go and pass it myself and just teach it how to do it, right?

**38:09** · And that removes me from the equation.

**38:12** · And so how I arrive at 2,000 or however many PRs is the fact that I have all these loops set up, right? And so, uh, it allows me to open chain restaurants, right? I can I can really paralyze myself. So yeah, I'm not sitting there creating 2,500 chats, right? Of course. It's really like these projects are, um, actually Cursor has a new feature called projects, which are these like coordinator agents.

**38:40** · Um, and so the coordinator coordinator agents are really good at sort of delegating and not doing work of their own, but they manage and supervise like almost a list of tasks and respond sub agents to go and do them. And so I'm just constantly feeding context or teaching the agents how to get their own context and then they're going off and doing the work for me.

**39:02** · And really the big the last thing I'll say to this is like the big unlock for me for getting to 2000 PRs is starting from the question and working backwards of how do I get to the point where my agent can merge its own code?

**39:16** · Because the obvious thing people ask me when when they when I tell them, oh I shipped 2000 and 2500 pull requests last month, they'll be like how did you review that? Right? That that's a lot of PRs to review. Like your team must hate you.

**39:30** · Do you do you mind if we go there in a second because I've got a good question about that.

**39:34** · Yeah yeah yeah.

**39:35** · I want to like this analogy is great. I want to like deepen it a bit which is before if you're like manually initiating all those chats, it's like you're bringing these orders to your chefs manually, right? Whereas if you've got an agent sort of like doing the expo, then you're able to sort of run it itself.

**39:53** · What is what does that concretely look like then? You've got these sort of grok bots that are unsubscribing to channels, pulling in slack messages, and you, it sounds like have a couple of coordinator agents or like chief of staff agents that like monitor that or something. Like when you look at your computer to manage your agents, what does it look like?

**40:14** · Yeah, so so \[clears throat\] this is I guess somewhat confusing, but we're working on you know simplifying and unifying. But so there's grok bot which or you know you can use other tools of course as well, but I I largely think of these tools as like your outer loop. These are tools like you know grok bot that have connectors, right? These are connectors.

**40:35** · I guess they a lot of people call them personal agents, but they're connectors to things like your email, your calendar, slack, plaid, I don't know like all these different services. And they are great source pulling context in to your work.

**40:53** · So the same way that a human, you know, if I were if I was a manager and I was leading a team of engineers um you know like when I used to work at Netflix, one of the biggest things that managers would talk about was this idea of context not control which funnily enough, you know, has so much uh that has so much carry over to the agents world uh of you know you you know you you of course can drive to an outcome you want by control, right?

**41:22** · Like by micromanaging but what you want is to provide context instead, right? Like teach the agent, teach your engineers how to be self-sufficient and then you don't have to micromanage them.

**41:34** · Um and so I see a lot of parallels there. Uh but yeah, Grokbot so concretely I have some Grokbots that look at my Slack channels, look at my X uh or my emails uh are are linear and they're just constantly they have routines that subscribe so they're constantly watching and I have I I'll tell them things like you know uh I'll watch for issues with uh bugs in the Grokbot.

**42:06** · Another really cool thing about Grokbot is it connects to Cursor. So Cursor has uh like I I just mentioned this new feature called Projects and a project is really a uh again like a you get a coordinator agent that's in the cloud, it has its own computer and all it really does is like it's a manager of agents, it's like your executive chef, right? Your your chief of staff.

**42:29** · It doesn't do the work itself, it delegates, right? And orchestrates and manages the work of other sub agents to you know that report to your chief your chief uh of staff and it basically is responsible for driving the work forward and managing things and uh passing context to them.

**42:52** · So if you get a burst of issues, let's say you get 30 issues at once in one payload or something or very quickly, the coordinator agent can figure it out and delegate it.

**42:59** · exactly.

**42:59** · It gets like you know 30 the the 30 or so payloads and spawns a sub agent or a single coordinator agent. It can actually do a a bunch of different topologies of agents and it will sort of figure out the best way to you know efficiently distribute the tasks to your team of agents.

**43:21** · So I use Cursor projects a lot and I also use Gropot a lot and Cursor projects are my inner loop and Gropot is my outer loop.

**43:31** · Gropot takes all the context external context gives it to the projects because it can actually just send messages to those projects right? You don't even have to open Cursor. You can just tell your Gropot okay create a project right for these series of tasks. They're all related right? Maybe as an example you know you had a \[clears throat\] a big burst of issues that are all about performance right?

**43:54** · Your app is slow and they're all connected right? Maybe some of them even have a similar fix right? But and you can certainly go off and just spawn one agent per task but then you've lost that sort of thread between them right? And and you may duplicate work or you may not really think about the higher level problem.

**44:14** · You know sometimes when you you you solve bugs you know it helps to have multiple bug reports that are are slightly different because it helps you really you know zoom out and see actually you know the problem when I looked at this one report I thought the bug was here but actually when when I see the other multitude of bugs is actually up here.

**44:32** · Yeah, got you. So that that's why you have so many agents in that loop then right? Because it's not just you have like you have a bug report comes in you spawn a single agent to look at that bug report. That that single agent will be duplicating work with other other agents right? Because if there are multiple bug reports coming in through the same thing that can be duplicated work.

**44:51** · Yes.

**44:51** · Fascinating.

**44:53** · \[snorts\] That's really fascinating. Okay and so this just this endless series of triggers um coming from real users reporting real reports um \[clears throat\] builds up this sort of an accelerates the factory sort of adds more orders in.

**45:07** · Other than bug reports, are there any other sources that you use for like um accelerating for pushing these PRs?

**45:16** · Uh well funnily enough it's some of it comes from uh reading the code too.

**45:22** · So I guess I have sort of uh well so to clarify that you know the 2,500 PRs they're not obviously like 2,500 features, right? They are a lot of the work actually is spent on gardening like another term that I really love uh where so I guess this is more important when you have a big team of engineers, human engineers that you work with where and it also just goes back a little bit to what I was talking about with the environment.

**45:52** · You know setting up a really good environment doesn't just help you and your agents but everybody on your team, right? Think of a new hire who doesn't have a lot of context on all of your engineering practices joining your your team.

**46:04** · And if you have a really good environment they can be productive from day one, right? They can they don't have to like you know make open a bunch of low quality PRs. They can start you know they can start just training out really good code. Um and uh yeah I think I I I sort of lost my train of thought.

**46:23** · \[laughter\] I I've got a I've got a follow up which is what's what are the mechanics of like triggering like how when when do you trigger a a a uh agent to go and look at the code, right?

**46:35** · Cuz some people might say well let's just do that every hour or something or like on a cron job or what's Oh yeah yeah yeah I yeah yeah uh I saw some of your recent tweets as well about like you know the some of the tweets you've been doing which are great for setting up these routines. Uh I have some routines like that as well.

**46:54** · Um so uh one of them is like looking through just another simple example is you know React \[clears throat\] has a lot of foot guns.

**47:07** · Um, so as as I'm sure you're aware and so I have an agent that just constantly looking for bad patterns and the interesting thing about that one is that I don't actually tell it to fix the issue first. I tell it to append it to a document and then every couple of days I look at it and I say actually these are all the same thing you know and so that gives me you know you almost want like a buffer a queue sometimes that's actually more effective than just spawning off a couple of like

**47:35** · a lot of sub agents to fix every single thing because when you are in \[clears throat\] kind of pure execution mode and just trying to like you know you know execute on the orders that are coming in very fast you sometimes miss the big picture.

**47:50** · So sometimes having a buffer forces you to think about the big picture because you you you have these artifacts and things that you can look at as a human and sort of use your own human judgment to or I guess you can use an agent to do that as well but you give the agent and yourself a way to identify patterns right that you

**48:11** · might otherwise miss if you're just only solving each bug at a time and that's also really the benefit of having something like a chief of staff agent is it can see the forest right in addition to actually doing the execution.

**48:29** · Fascinating that's I mean my brain is exploding a bit there with the sort of chief of staff of the software factory I might have to change some of the course that I'm filming next week that's another \[laughter\] All right let's talk about let's talk about review right because this is the reply that you get is did you read did you taste all 2,500 of those dishes as they swept past you and I assume the answer is a variety is a version of no.

**48:59** · Yeah

**48:59** · I think you you you don't want to be in a position where you're not tasting the food ever again. But you also, you know, for scale, you cannot be tasting every single dish that comes out of your kitchen, especially if you have multiple restaurants. So it becomes more about sampling, right? And thinking about the processes.

**49:17** · In the same way that, you know, if I guess maybe this is where the the the factory analogy is a bit more apt is, you know, as a quality supervisor on a factory, you you can't look at every single item. You sample, right? You take you you you go in there every day and you look at the quality of the pull requests. You look at the code that the agents are writing.

**49:39** · And you scrutinize it very rigorously and you think about all the inefficiencies, the bad patterns that the agents are doing. And then you think about how to course correct the environment, right? Not not that single agent because if maybe if if it was a one-off incident, it's fine, you know, that maybe there's nothing to fix there. But if you actually notice that multiple agents are are having the same issue, right? They're taking the same shortcut.

**50:09** · They're they're propagating the same workaround everywhere.

**50:13** · That's a sign that you should go off and think about how to amend your kitchen or your factory, right? Like thinking about your skills, your constraints, your lints, your type systems, and setting adjusting it so that that problem doesn't happen again. And when you do that enough times, then you get to a place where the codebase is again like the environment is so constrained and so it guides you so well that you can just you can just step away, right? That's the dream.

**50:44** · And I'll I'll definitely say it it's very hard to get to this point. I don't want to sell this as like, you know, something that you can just do easily by using Pysa. Like it takes a lot of time and effort to think about your code and where you see your agents failing and thinking very thoughtfully, intentionally, and setting up guard rails and constraints so that they do the right thing by default.

**51:12** · And you're not \[snorts\] like \[clears throat\] if to go back to the software factory analogy, this isn't a dark factory, right? This the lights are on, right?

**51:20** · of is actually.

**51:21** · Is it?

**51:22** · Yeah, well it's dark in the sense that so it's dark in the sense that well I think if my agents are merging their own pull requests, it's sort of become dark where I go to sleep by my agents and now work 24/7.

**51:36** · I have I have the equivalent of like more than 10 chief of staff, right? Each working on a different area like for example, I have one that's working on performance of the Grokbot desktop app. I have one that's working on fixing bugs that users report. I have one that's exploring rewriting it in a different language just for fun, you know, like what if what if you know just reimagining what what it would be if it was like a native app.

**52:02** · It's just a toy. But the idea is like yeah I when you spend the time setting up your environment, I've gotten to a point where I review the pull request after it's landed.

**52:14** · Tell my agents full autopilot is something that you can do in in P-SAC and that will trigger off this very intense, rigorous verification loop where it will spawn a bunch of verifier agents for every pull request and it will fuzz, right?

**52:30** · Fuzzing meaning that it will actually run the application. It's going to click around and try to use it like a real human, look for regressions, look for bugs in your implementation and it will try to find issues with the thing and then it will fix it itself. It'll do that again and eventually get the PR to a state where it can land.

**52:52** · So it does it does it it is quite token intensive. You can tune this of course. So you know instead of like 10 verifier agents you might do like one, right? Or you just tell the agent to verify it some work. But yeah, the key thing is the verification part is really the key piece that gives me a lot of confidence.

**53:13** · The I guess verification plus the environment, right? It's these the combination of these two things that allow me to step away and say agents go off and merge your thing. I'll review it in the morning by looking at my commit history and if I see problems I go in course correct, right? And I'll go in revert or modify, add new lint rules and whatever.

**53:34** · Um so that's it does take time to get to that point but once you get it oh it's so it feels so magical.

**53:41** · Uh I I I tell people like I'm sleeping so much better now because you know it took it the very first day I turned on that sort of dark factory it was very scary because I was like oh what if I cause a sev, right? What if I break something overnight?

**53:56** · Uh and it took a lot of it took a lot of uh bravery I think to do that but somehow I did it and yeah now I'm in a place where my agents are are merging their own code while I sleep.

**54:08** · it's it sounds like think it's dark in that sense.

**54:11** · Yes, it's dark sometimes, right? You do sometimes because I think of a dark factory is like almost like if you take the original definition of Cupath's vibe coding, right? Which is the code almost doesn't exist, you forget the code might be a thing. I think your approach is totally different from that, which is that code and the environment is essential and if the code and the environment are bad then you will get bad outputs, garbage in garbage out.

**54:36** · I see what you mean, yeah.

**54:38** · I think this is a this is a different thing. It's like you know \[gasps\] the I don't know maybe there's a dimmer switch or something, right? Like you know some parts of the factory are dark, some parts of the factory are light.

**54:49** · why the maybe the the kitchen is a better analogy.

**54:52** · Yeah yeah yeah.

**54:53** · restaurant because you know even as a as a as a as a restaurant restaurateur you still might go to your restaurant every now and then to take take a peek in, taste the food, right?

**55:05** · Yeah.

**55:06** · Uh I think that's idea of sampling instead of blocking I think is really important.

**55:08** · yeah.

**55:09** · I think what would you say to people who are in I guess you're obviously in a pretty security conscious environment where you're working very security conscious.

**55:18** · Mhm.

**55:18** · Um maybe there are folks working in like um medical applications or law or finance or something. I think if they're like some PRs are kind of like two-way doors which is you can merge it and then revert it right it's cheap to go back through. But there are some PRs that are one-way doors right that will cause data loss of some kind that will do something that can't be easily walked back.

**55:44** · How do you deal with situations where most of your PRs let's say are one-way doors? Like is this something you just wouldn't recommend or like what do you think?

**55:53** · Yeah

**55:53** · I think that's a really good question. I think that it all comes back to me it's the quality of the verification that you're able to um get out of your agents. And I think for domains where the work is verifiable this is easier right and the the one-way doors become two-way doors in a sense.

**56:18** · But I guess I don't know if you're working on something that is like extremely is very hard to verify programmatically then I think yeah you're definitely in a position where it's very hard to get to that point. Um so I do think like yeah verifiability of the domain is an important aspect to be able to do this.

**56:38** · Um and software engineering is one of those things where it's quite verifiable in in a lot of cases maybe not totally. Uh you know like other domains like mathematics I think are another example of not all of it of course but some aspects of mathematics can be verifiable but if you write a proof for example.

**56:59** · Um and so yeah I think it's a great question that I don't really have the answer to and I think that this is something the industry and us as engineers will have to figure out. Is, you know, my sort of uh hope and prediction for the future is that we'll see more and more interesting new agent-oriented programming languages.

**57:21** · And one of the most fascinating ones that I've seen so far is this one called Bend, b e n d, Bend.

**57:27** · Um \[snorts\] and that language is one where it kind of marries programming with proofs, right?

**57:36** · There used to be a time, you know, where you actually had to write your proofs in a different language. And proofs, by the way, for those uh who who aren't familiar, is this idea of uh that you can sort of formally verify that some code is correct mathematically, right? Especially if you've written your code in a very functional programming way.

**57:59** · Uh but for the longest time you had to do that in a separate language like Lean or TLA Plus or uh I I'm blanking on some of the other other examples, but uh \[snorts\] like languages like that where you would construct the mathematical proof and then use a solver essentially to to check, right? That that you've covered all the cases, you don't have like a race condition or or whatever.

**58:23** · So yeah, I think trying to sum up the question, I think yeah, if you are in a position where you can figure out how your agents can truly verify the work in a way that gives you confidence, you can actually, you know, uh have the PRs merged cuz if it compiles, right? If it if the proofs show you that it's correct, then why wouldn't you just merge it?

**58:47** · Um \[snorts\] but of course, yeah, not all domains are verifiable.

**58:53** · Yeah, it's a tough one.

**58:55** · Um okay, I think we've got to think about wrapping up cuz we are nearly on the hour. Have you have you got something after this? I mean, I've got something to give my son dinner, but I I can go a bit longer after you.

**59:07** · Okay, let's let's go five minutes longer then. Um I think I just want to have one more question, which is I think I want to ask how you see Pstack and how you see skills in general, like in terms of We We talked about this before we went on air, which is like people think of it's like my skills versus your skills and how do you combine frameworks together?

**59:34** · How do you use Pstack with my stuff?

**59:37** · Like what should you take from each one?

**59:39** · And 'Cause I think I see skills as sort of just derived from process, basically. Like they're just processes turned into words. And I would love to know how you recommend people take Pstack and take my stuff as well and turn it into their own processes.

**1:00:00** · I think you shared a tip actually today that I thought was actually very relevant, which is this idea that you go off and look at your previous transcripts, right? And you sort of mine for information of you know, your own look through your own your own prompts, right? To the agents where you correct them, where you have to constantly intervene and uh you know, take that higher level learning and turn that into a a reusable skill, right? So that agents stop repeating that mistake.

**1:00:29** · I think that uh Pstack and your skills are very complementary. I I totally agree with you that they're like a skill is really much just process. I mean, it's just at the end of the day a skill is just English or or language. It's just markdown. Um and I think you can you can definitely weave them, combine them in a way that makes sense to you.

**1:00:51** · But I do think that uh everyone should have their own set of knives, \[panting\] right?

**1:00:58** · I I keep going back to the the the cooking analogy, but it's so apt because you know, every chef when they go to a different job, right?

**1:01:05** · When they go to a different restaurant, they carry they bring their knives with them. The tools go with them. Right? And so trust to me is really about trust in your own tools.

**1:01:14** · And when you spend time sharpening them and understanding them really really well, you can do great things. And everybody's skills and tool set is going to look different. You know, someone might find a lot of success combining, you know, like your Grill Me with Dogs uh or Wayfinder Skill with some of the execution skills in PC Stack as an example. Some people might use more of your skills, some people might use more of my skills.

**1:01:38** · I think at the end of the day, it really just comes back to how much do you trust, you know, me and Matt, right? Like if you if you trust us both, of course, use our skills. But I also encourage you to, you know, look at your own transcripts.

**1:01:51** · Um um tell your agent to look through, you know, some of the all of the patterns that you've used, the the times you've had to intervene, you know, suggest turning them into lit rules or new skills, right?

**1:02:06** · The the past chats I I often say is like a a treasure trove of context because that, you know, it's it's like the process materialized, right? Like it's the real process, not an abstract idea in your head. It's the actual thing, right? And you can actually see how it happened in practice and extract so much information from that. And there's so much show that I actually turn I have a skill in PC Stack called Recall, which is exactly that, um where this was a pattern where, you know, I was working in I was working on a a similar problem.

**1:02:38** · So specifically, I was working on virtualization for the Cursor application, and there were a lot of bugs. And so, you know, every time I started a new chat, I was like, oh, there's there's so much good context from the last one though. You know, I want to bring you over to the new chat.

**1:02:52** · How do I do that? And that's where the transcript you know, looking at the past transcript came about. And then Recall was just a way for me to collapse collapse and compress that workflow into a skill so that I didn't have to just say I don't have to write a long essay every time. Go look at all these chats, right?

**1:03:09** · And you know, then blah blah blah. So I I largely think of skills, especially as agents get more capable, as really encoding workflows.

**1:03:17** · You know, skills from last year were really more about like almost like implementation details like here are the exact scripts, commands, you know, you should use, right? I think with the latest models, you can just delete those parts and just really focus on the workflow, right?

**1:03:33** · And tell it it's more that it the skill becomes more like a series of steps, a series of a real process.

**1:03:40** · Uh and I think over time we'll see that skills get smaller and smaller, you know, more compact. Um and yeah, they're very compatible. Or you can you know, if you want, why not read our skills, right? And come and combine them in in your of your own, right?

**1:03:57** · Combine Wayfinder with Potato mode and make your own custom mode, right? Like like skills are the the the thing I love about skills are that is are that they're so malleable. You can do anything you want. It's just language.

**1:04:10** · Absolutely.

**1:04:10** · There's nothing magical in them, right? They're just words. And if there if there is any magic in them, it's just the words chosen and the phrases used and the thinking that's been done to turn those like take abstract process and turn them into language. And once that thinking has been done, then it's just there. It's available. It's on the surface and you just nick it. Um Lauren, thank you so much. This has been glorious.

**1:04:36** · Yeah, this has been super fun. I I really enjoyed talking to you. Hopefully we can do it again.

**1:04:42** · I'd love to do it again. I'd love to do it again. Absolutely. Um yeah, we'll check in in I don't know, through yeah, Monday.

**1:04:49** · Let's do it.

**1:04:50** · \[laughter\] Yeah, let's do it.

**1:04:52** · Part two.

**1:04:53** · Well, thank you so much. I'm going to close the stream here. Lauren and I will uh chat a little bit and stay here. But thank you guys so much for watching.

**1:04:59** · Been glorious.