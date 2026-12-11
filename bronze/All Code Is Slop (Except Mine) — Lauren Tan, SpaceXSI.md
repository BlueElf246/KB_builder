---
title: "All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI"
source: "https://www.youtube.com/watch?v=O_zcc6Xl12g&t=12s"
author:
  - "[[AI Engineer]]"
published: 2026-11-15
created: 2026-11-25
description: "11,000 pull requests in one month, with a revert rate around 0.5%. Lauren Tan (poteto) shares how the Grok Bot team at SpaceXSI scales AI coding agents through software architecture, lint rules, autom"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=O_zcc6Xl12g)

11,000 pull requests in one month, with a revert rate around 0.5%. Lauren Tan (poteto) shares how the Grok Bot team at SpaceXSI scales AI coding agents through software architecture, lint rules, automated testing, runtime verification and formal verification with TLA+ and Lean. See how Cursor agents and pstack turn these software engineering foundations into reliable software factories.  
  
Speaker info:  
\- https://x.com/poteto  
\- https://github.com/poteto  
\- https://github.com/cursor/plugins/tree/main/pstack  
  
Timestamps:  
0:00 - Turning slop into gold  
2:03 - The trust pyramid and codebase quality  
5:00 - Dune and enforceable architecture  
6:56 - Replacing comments with lint rules  
9:40 - Runtime verification and feature maps  
10:50 - Formal verification and UI testing  
11:51 - Spending tokens on verification  
13:32 - 11,000 PRs and a 0.5% revert rate  
15:11 - Foundations before software factories

## Transcript

### Turning slop into gold

**0:01** · \[music\] All right. Um so again I'm my name is Potato. Uh I work on Grokbot at SpaceX SI.

**0:21** · And can I just get a quick show of hands? How many of you have ever looked at code that somebody else wrote and you thought that's all slop.

**0:31** · Well, I have too.

**0:35** · But today I'm going to convince you that you can turn that slop into gold.

**0:42** · Uh and so I did something crazy last month and I shipped 3,000 pull requests to production.

**0:48** · Now before agents we never really cared about volume uh except for the outliers.

**0:54** · And at my previous company we called these people coding machines. People like Brett Taylor who famously rewrote all of Google Maps uh in a weekend.

**1:03** · Just an insanely productive engineer.

**1:06** · Uh and well with agents anyone can now be a coding machine. And my thesis is that the job of the software engineer, the meta of being a software engineer is figuring out how to maintain or even improve the quality of your code while massively increasing your productivity.

**1:23** · To get there some people like to call this a software factory. Uh but I like to keep it simple and I think of it as all about trust.

**1:32** · Not blind trust but investing in your agents environment so you can trust that your agents are going to do the right thing.

**1:40** · Now it takes quite a lot of effort to get there um and it took me six months to get to a point where I could ship thousands of pull requests, a lot of them in my sleep.

**1:51** · But it's certainly possible and it will take you much less time than I did.

**1:56** · So let's start by talking about how we move from a low trust to a high-trust one.

### The trust pyramid and codebase quality

**2:03** · So, this inverse pyramid is how I think about where to spend time on your agent's environment.

**2:09** · The first two layers are deterministic, so using your code itself. So, things like good API design, architecture, refactoring, or using lint rules, type systems, compilers, or you know, different kinds of testing.

**2:24** · And you can use both of these layers together to constrain what agents can do and force them to do the right thing by default.

**2:32** · Verification, both runtime and formal, are great tools to layer on to find bugs and check properties and the invariance in your system that you want to hold true and also help you check whether or not the agent understood your goals and your intent.

**2:48** · And then finally, you want to layer with a little bit of prose. So, things like rules, skills, agents.md, things that require judgment.

**2:59** · But let's start with your codebase.

**3:01** · Agents generate their outputs based on their inputs. And so the the quality of the input really matters, and it just so happens that your codebase is one of the largest inputs.

**3:12** · So, whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.md because it's far more reproducible when it's in code and it lets you trust it more.

**3:27** · And the analogy that I like to use is that your codebase is kind of like a garden.

**3:32** · You know, code used to arrive a few pull requests at a time.

**3:36** · And uh I remember going into work in 2024 and reviewing the three pull requests that my colleagues wrote colleagues wrote.

**3:44** · And today, that number is more like 300.

**3:47** · So, you know, every engineer is now a team of hundreds or even thousands of agents, and code is arriving so rapidly that it almost feels like a continuous stream, and it almost feels organic, like a living thing.

**4:03** · And in this analogy, your codebase, the constraints that you impose, the guardrails that you put up are the concrete foundations that the new code that your agents write grow around, just like uh the building in this picture.

**4:18** · And so in many ways, the job of being a software engineer is kind of becoming like gardening.

**4:24** · Because code is the biggest input for agents, it means that any workarounds, um anti-patterns, deprecated code, tech debt, it's now likely to be just copied by the next agent since it looks like the established pattern in your codebase.

**4:39** · And uh it's like you have some weeds or pests growing in your garden, and then they spread everywhere before you know it.

**4:51** · So you want to make your codebase as pristine as possible so that agents are always copying the good stuff.

**4:58** · All right, let's look at some real examples.

### Dune and enforceable architecture

**5:00** · Uh so Dune is a client framework that we created for Graph Bot to implement this idea for organic architecture.

**5:08** · It's not really that interesting technically. Uh you can kind of think of Dune as um kind of like Next.js for Electron apps.

**5:15** · But the interesting part of Dune is that it has a lot of constraints and lint rules that we've encoded uh a lot of the lessons that we've learned building desktop applications.

**5:26** · And one such lesson is that anything that requires nuance to use well often leads to slop.

**5:33** · Uh you know your classic example is uh you know use effect in React, right? It has its use cases, uh but it's often misused. You know some people joke that you need a PhD to use use effect.

**5:45** · Um and in in other words, it really requires a lot of nuance to use well.

**5:50** · And agents are not good at using it.

**5:52** · Um so our solution has been to just ban it in product code, and it's really only allowed in some places inside of Dune APIs.

**6:02** · And effectively, this problem has now been categorically eliminated, and we never need to catch that during code review again.

**6:10** · Another interesting pattern that we use is context through directory structure.

**6:15** · Uh so one anti-pattern that we saw with Cursor, which is an Electron app, is that agents would often import main thread code into the renderer thread, which would cause long tasks and jank.

**6:28** · So in uh Gulp bot and in Dunanaps, we've made this very very conventional.

**6:32** · Uh we have these two top-level directories literally called Electron renderer and Electron main, and imports between them are forbidden or banned by our dependency graph analyzer and some lint rules.

**6:46** · And again, you know, these are simple lint rules to set up, but it means one less thing that we need to review and think about uh you know, during code review.

### Replacing comments with lint rules

**6:56** · And then one more surprising thing that I've seen is agents using Markdown. So things like documentation, uh code comments, rules or skills, and they use this as a place to write down their justifications for not doing the right thing. Or I don't know if you've ever seen this, but they'll over rotate on some small correction that you made, and they treat it like a hard rule that can never be broken ever again.

**7:22** · And here's another example from Cursor.

**7:24** · So agents really loved using imperative timers, so things like set timeout, request animation frame, request idle callback. And they were using these as quick fixes because they were really patching over an architecture clash between uh VS Code's imperative style and React's declarative style.

**7:44** · So our choice of architecture actually made both the client and the agent performance much worse.

**7:51** · And if you've ever done any performance work in JavaScript, you'll know that when you have tons of timers being rapidly created and destroyed, causes a lot of uh major garbage collection, which causes a lot of lag and jank.

**8:03** · Uh but the worst part is that agents wrote a a of code comments, like you can see in red here, explaining why this quick fix was justified.

**8:12** · And before you know it, we had timers spreading everywhere and the you know the performance of the app really suffered.

**8:20** · Now in Grabot, uh we learned our lesson there and we decided to just ban 99% of comments uh because they go stale easily. Uh you know humans just really don't bother reading the comment slot anyway.

**8:33** · And again it gives an agent the an escape hatch to justify not doing the right thing because it's hard.

**8:41** · Um and the worst part about comments though is that they're not enforceable.

**8:45** · So what seems well intentioned, you know like I'm going to tell the the next agent not to do something, never ends up actually being anything that you can trust.

**8:54** · So in Grabot and Dune and in Dune uh we now have lint rules that give uh good and very helpful error messages telling the agent to fix the root cause, the real problem uh rather than just patch around it.

**9:10** · And so our general principle is that every time we correct our agents, it turns into one of these deterministic checks or we think about how to categorically eliminate that problem in the code through better API design, through better architecture.

**9:23** · And if you do this enough times, you'll find that you have just less things to look out for in code review.

**9:30** · And at some point you'll realize there's there's nothing left to review.

**9:34** · And you can just let agents merge their most of their own pull requests.

### Runtime verification and feature maps

**9:40** · All right. Uh moving on, verification is also a really big part of how we make our agent more autonomous and also increase our confidence and trust in their work.

**9:50** · And our code review process has now really shrunk into looking at verification artifacts instead. So things like videos, screenshots, diagrams, formal verification.

**10:02** · Um and the most basic example of this is runtime verification uh which is just a fancy way of saying giving your agent a way to run the code for itself and use debugging tools that, you know, human developers use as well, like the Chrome DevTools protocol.

**10:16** · Um, in our runtime verification skills, we have this thing that we call a feature map.

**10:21** · And that's basically kind of like a site map of all of the features that are available in your application from the user's point of view.

**10:29** · And so with this, agents don't need to guess when you say, you know, the thingy in the left sidebar, it gives you some shared vocabulary.

**10:37** · And we also make use of custom CLIs inside these skills so that agents can reuse the the CLI and the driver every time, which cuts down on token usage and is also testable.

### Formal verification and UI testing

**10:50** · Um, and then recently we've also started looking at formal verification.

**10:54** · Uh, so we now use TLA Plus to do some model checking of major user flows such as notifications across multiple devices and platforms.

**11:03** · Uh, we use a lean as well for proving certain algorithms.

**11:06** · Uh, for example, we have our own we wrote our own custom virtualization library and we use lean there to check that we don't have, you know, flickering or jittering problems.

**11:16** · Um, and we're still experimenting with this approach overall. It seems very promising. Uh, we've already found quite a few bugs with formal verification.

**11:25** · Uh, but it's certainly not a silver bullet and we're treating it as another tool, another layer in our agents' environment.

**11:35** · Uh, and then this is a very fast video, but another thing that we just started looking at is property-based testing as well for UIs.

**11:43** · Uh, so we use this library called Bombadil.

**11:45** · Um, and this has also caught a few UI bugs for us already.

### Spending tokens on verification

**11:51** · Okay, so zooming out, I saw this tweet from Cindy and 6 months ago she she said that she was oh, she was talking about not being able to trust her agents because of subtle bugs that were getting merged.

**12:05** · And really what was missing for her in being able to trust her agents was the verification process. And now, 6 months later, she says that 70% of her daily tokens go into verification. And I'd say that that tracks with what I see as well, that most of my token usage goes to verification.

**12:22** · And if you really look closely at her process, none of these things here are new or novel techniques that we've never had before.

**12:30** · These are just good software engineering tools, but ones that might have been prohibitively expensive to use before as they were hard to understand or write or maintain.

**12:40** · But agents drastically cut this cost down.

**12:43** · And really, we are entering a golden age of software testing and verification because agents let us test everything to a much greater degree than used to be economical.

**12:54** · And then formal verification can also help you better reason about how your product should work and whether your agents really understand your intent and goals.

**13:02** · Uh I made this new skill called state chart uh in my plugin P stack, potato stack, uh which helps you visualize state machines from uh from the user's point of view.

**13:13** · Uh and it's I find this much easier to review alongside the videos and screenshots that we provide.

**13:18** · Um and so that's been great.

**13:21** · Sorry for the flashback.

**13:22** · Uh okay, now let's look at what the promised land looks like. What do you get in return for all of this uh you know investment?

### 11,000 PRs and a 0.5% revert rate

**13:32** · So on the Growth Bot team, our velocity is uh taking off and rapidly increasing.

**13:37** · And last month, our team shipped a ridiculous 11,000 pull requests to production, which is a wild number.

**13:45** · And our pace of releasing the client has also increased. And we cut a new stable version about once a day.

**13:54** · And then the core team is also shipping much more. And we also have uh a lot more casual or drive-by contributors who don't always have a lot of context, uh but they're also contributing. Um and in October, we had about 227 people who contributed at least one pull request.

**14:14** · So So this velocity accelerating, you might be thinking to yourself like isn't this going to be chaos? You know, isn't this going to be a bunch of slop?

**14:21** · But actually, the number of PRs that get reverted has actually gotten lower on a relative basis and is steady at about half a percent.

**14:30** · But I think the really interesting thing about this shipping pace and this volume of pull requests is that the performance of Graph Bot has stayed not just stable, but has improved on multiple dimensions compared to when we launched. So startup, typing, opening new chats, switching chats, all of this has gotten faster.

**14:51** · And keep in mind, Graph Bot is still an Electron app for now.

**14:56** · So there is a ceiling, right? But it's already much faster than many other agent UIs out there.

**15:02** · And for an Electron app with this high velocity and this many people contributing, I'd say that's pretty good.

### Foundations before software factories

**15:11** · So before you jump into building out a software factory and you know, automating everything that you can, whenever you correct your agent, try and do it by improving your codebase first.

**15:21** · You know, start with a lint rule to prevent new occurrences of anti-patterns and then clean up those old patterns as well.

**15:28** · And then make sure that your verification story is really strong.

**15:33** · A lot of this work is a prerequisite to automation anyway. And if your inner coding loop produces slop, then automating that loop just produces more slop and you need to throw more and more and more tokens at the problem, which we all know is very expensive.

**15:49** · And once you meet these investments into, you know, code into your codebase, static analysis, runtime informal verification, you'll start to find that many things become possible with these foundations and that you can really easily build your own factory on top of these foundations.

**16:07** · And when you're ready, Graph Bot is a great way to build that outer loop. We have tons of connectors, routines that can kick off cursor, cloud agents, and projects uh which let you orchestrate thousands of uh hundreds or even thousands of agents.

**16:21** · And as a quick example, you know, whenever we cut a new release now, Grokbot will automatically spin up a new cursor project for us that will fuzz the entire application, the entire build, and it will find bugs uh by running the app and using it like a real user.

**16:35** · And then it's going to open fixed PRs for each of those bugs that it finds and it's going to auto merge it as uh crazy as that sounds. And that's because our codebase is good enough that pull requests tend to just be good by default and most product code that we land no longer really requires deep human review.

**16:56** · So when you have solid foundations and good organic architecture, you can turn slop into gold and you can ship with high quality uh high velocity without compromising on quality.

**17:09** · My name is Potato, also known as Lauren.

**17:11** · Thanks to you again for listening to my talk.

**17:14** · \[applause\]