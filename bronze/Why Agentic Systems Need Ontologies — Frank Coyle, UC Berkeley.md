---
title: "Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley"
source: "https://www.youtube.com/watch?v=Sir59K8ZDPU&t=141s"
author:
  - "[[AI Engineer]]"
published: 2026-07-23
created: 2026-12-10
description: "A second refund on the same order. A payout sent to the support desk instead of the buyer. An order status of \"probably shipped.\" These are the kinds of mistakes a probabilistic agent makes and a para"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=Sir59K8ZDPU)

A second refund on the same order. A payout sent to the support desk instead of the buyer. An order status of "probably shipped." These are the kinds of mistakes a probabilistic agent makes and a paragraph of instructions cannot reliably stop. Frank Coyle argues that most agent failures, from brittle tools to fragile handoffs, are symptoms of one missing layer: a formal ontology sitting outside the model as logical guardrails. LLMs reason probabilistically over domains they only half understand, and no amount of prompt engineering closes that gap.  
  
His fix is neurosymbolic: probabilistic reasoning inside, logic outside. An ontology is just typed entities, relationships, and constraints, expressed with old and boring standards like RDFS and OWL, that let you say a payment status must be one of three values, that a customer and a support rep are different things, that an order can only be refunded once. Wrap a Claude tool use loop with a validator: when the model proposes a tool call, check its types with Pydantic and its results against the ontology, and only then let it act. The catches that are painful to write in English become a few lines of logic.  
  
Speaker info:  
\- https://x.com/coyle\_frankp  
\- https://www.linkedin.com/in/frank-coyle/  
\- https://www.frank-coyle.ai/  
  
Timestamps:  
0:00 - Intro and an educator's philosophy  
2:21 - Two lineages: agents and ontologies  
4:04 - Neurosymbolic AI: guardrails around a probabilistic model  
5:23 - What an ontology actually is  
6:14 - Building one, and the expert systems era  
7:55 - Reusing existing taxonomies  
9:12 - RDFS and OWL: inference and constraints  
12:12 - Agents, loops, and how they break  
14:22 - A Claude tool use loop with an ontology validator  
17:47 - Pydantic at the door, ontology at the ledger  
18:52 - The errors an ontology catches that English cannot  
  
\---  
  
Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.  
Get tickets → https://ai.engineer/europe/2027  
  
Read the transcript on the official AI Engineer talk page:  
https://ai.engineer/talks/Sir59K8ZDPU-ontologies-for-agentic-systems  
  
Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):  
  
\- AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney  
  
\---

## Transcript

### Intro and an educator's philosophy

**0:01** · \[music\] Um, okay, we're going to launch here.

**0:15** · So, my name is Frank Coyle.

**0:17** · Um, I'm I'm an educator and teaching at Berkeley now. I've been doing this computer science stuff for oh, 30, 35 years.

**0:26** · And um \[snorts\] I'm intro and right now it's kind of a critical time for uh poor computer science students. Used to be the used to be the only game in town.

**0:36** · Degree was a guaranteed job, and now thanks to AI, it's not. But then again, 5,000 people are here. So, AI and and agents are um seem to be the way to go.

**0:48** · So, the question is how do we leverage this new universe that we are moving quickly into. And so, I want to talk about how agents and ontologies will big word fit together. But before you do before I do that, I wanted to um wanted to give you my uh my educational philosophy.

**1:09** · And this comes \[clears throat\] from uh someone called Sister Corita Kent.

**1:13** · And it was made popular by John Cage, who is a uh an avant-garde musician.

**1:19** · And you got to think about this little bit.

**1:23** · Nothing is a mistake.

**1:25** · There is no win.

**1:26** · There's no fail. There's only make.

**1:30** · And more and more today, that's what's important. Get down and make stuff, and that's how you're going to learn, not by necessarily reading.

**1:38** · I'm also a big fan of writing.

**1:41** · My early career was in neuroscience. I'm kind of coming back into it now that Agent AI is bringing uh kind of cognitive science back. But engage your senses. Get a notebook. Get a pen, a pencil. Draw pictures, write stuff down.

**2:00** · Just don't type because when you type you when you're typing your brain is thinking about the letters on the keyboard. When you're writing in a book, your whole brain, your your whole all your all your sensory systems are engaged and you're going to learn faster that way.

**2:16** · Okay.

**2:18** · On to our talk.

### Two lineages: agents and ontologies

**2:21** · Agents and ontology. So, there are two lineages here and I want to talk about both, give you a little philosophical background. Um agents, when did we start talking about agents? Well, goes goes back to the early initial days of AI. People like John McCarthy, uh uh uh uh uh Selfridge, Marvin Minsky, Society of Mind.

**2:43** · People started thinking about the fact that this new computing technology was going to lead us into some kind of artificial intelligence, which is a term that came in 1956 when all these characters got together and tried to figure out where the future was going. Okay? And the concept of an agent finally evolved, things that perceive and decide and then act and that's what we're seeing now.

**3:09** · Now, what about ontologies? Well, it turns out ontologies are not that new.

**3:13** · Okay? It was actually Aristotle who first came up with the concept of we need a philosophy of of being. Like, whoa, kind of heavy. Um but came up with categories of being and this kind of relates to what people are doing now with graph databases and knowledge representation. And there are a couple of other people who kind of formalized it.

**3:36** · Uh Von Quine was a philosopher and then this guy Gruber, 1993. And I think this captures what knowledge and uh graph technology really represents. It is a a formal specification of a shared conceptualization. And that's what we want to give to our agents. We want to give them our concept our conceptualization of the universe, our universe, our domains. Okay?

### Neurosymbolic AI: guardrails around a probabilistic model

**4:04** · And now, what's happening is you're getting the convergence of something that is probabilistic, the agents, the LLMs, with the the more formal representations that you have with ontologies. And so, this term is now being used you hearing this a lot, neuro-symbolic AI.

**4:28** · Sounds pretty fancy, but it's really neural networks tied into symbolic AI, which rule-based systems come under that category, um as do the knowledge graphs that we're that we're assembling. And so, what I'd like to argue is that neuro-symbolic AI sort of represents a way to keep the LLM on its guardrails, because LLMs are by nature probabilistic.

**5:02** · People worry about hallucinations, but that's the feature. That's actually a feature of large language models. It's who we are. We hallucinate in a way. We imagine things that may not exist, and then we turn them into reality.

**5:17** · And that's what large language models do in in a way.

**5:20** · Okay? So, let's just quickly overview what ontologies are. It's not They're not complicated. They're basically a representation of entities and their relationships to other entities. And these entities have properties. And this whole concept of graph databases arose when people began to realize that relational databases sticking data into tables was too restrictive.

### What an ontology actually is

**5:52** · You wanted to add something new to a relational database, so you have to add a new column. Man, I had then then you have to redo the whole structure.

**6:02** · With a with a graph database, you can just attach another item. You can just attach a property. You can attach a relationship. Okay? So, the question often arises, okay, I I get it. I need to have an ontology to represent in a formal way what my organization is doing. How do I do it?

### Building one, and the expert systems era

**6:21** · Okay? There are a couple of ways you can approach it. You can have a top-down approach or a bottom-up approach.

**6:26** · Top-down approach is you get the experts together and they sit down and analyze the domain, come up with the entities. What do we have? We have purchase orders, we have customers, we have customer representatives, and we're going to structure them. They have properties. These are the relationships.

**6:44** · Okay, that's one way. And this models what we were doing back in the '80s when I was involved in expert systems.

**6:51** · Everybody thought expert systems was the way to do AI. Symbolic AI was the way to go. Companies rose, millions of dollars were spent.

**7:01** · Uh the the Japanese created this uh future world project in the late '80s.

**7:09** · People in America were my my son was taking Japanese in school because of these expert systems. And but they couldn't scale. They couldn't scale, and then we went into a kind of AI winter.

**7:23** · Where did neural networks came come from? Neural networks were put out there in the '60s, but they couldn't scale because we didn't happen to have Nvidia who was off making GPUs to make make reality of the of the video games fantastic, and then someone said, let's turn these things over to the neural networks, and of course, that's kind of why we're here now. So, the other way you can that that people are adding to or creating ontologies is is from the bottom up.

### Reusing existing taxonomies

**7:55** · For example, customer reactions.

**8:01** · What are the things the customers are involved in? Wait.

**8:04** · Do you these entities, these relationships, let's add this to our ontology. Let's Let's add this information to the graph. Now, as as a help, it's helpful to be aware that there are existing taxonomies that people have been working on for the last 15 to 20 years. Things like schema.org, which has a whole set of terms and relationships, so you don't have to reinvent the wheel. In fact, you it's to your advantage to use some of these ontologies. FOAF, Friend of a Friend, for modeling social networks.

**8:40** · The Dublin Core, which was an early an early attempt to come up with terms for describing uh research papers and books and so forth. So, there's a whole series of things. In fact, Wikipedia is based on an ontology called DBpedia. So, when you do a search on Wikipedia, it's looking things up in its giant graph database.

**9:02** · So, this stuff has been out there underlying a lot of what we already do.

**9:07** · So, take advantage of these things that already exist.

### RDFS and OWL: inference and constraints

**9:12** · Okay. Now, what do you do when you build your ontology? Okay, so what? I know what these entities are, I know what their relationships are, they have properties. How can I do anything with them? Well, there are other augmenting technologies, auxiliary technologies.

**9:29** · Things that we call the things like RDFS, which is a technology, and OWL, which I'll talk more about. So, these have these kind of sit over to the side of your graph. So, I'm not going to talk about on I mean ontology is a big word and it's often confusing and used in many ways, but think of it as a graph data structure. Okay?

**9:50** · And you have the entities and relationships, but you want to apply some control over them. Or you want to be able to make inference over them. So, for example, there is uh some terms in this technology called RDFS.

**10:05** · Domain and range. So, if I say teaches has a domain of teacher. That means if I say Bob teaches Scooter in my text, I can infer that Bob is a teacher.

**10:21** · And if I say all teachers are persons, then this statement lets me know if I say Bob teaches Scooter, now I know Bob is a person, Bob is a teacher. What about Scooter? If I say teaches has a range of student, that means the the right side of the verb, then Scooter is a student. And now I have this extra information into my system.

**10:43** · OWL also has a series of of of properties that allow you to make some inferences. So, a transitive property transitive property says, if Sue is an ancestor like ancestor is a transitive property. If Sue is an ancestor of Mary and Mary is an ancestor of Ann, then Sue is an ancestor of Ann.

**11:07** · Okay? This was not initially into my graph system, but with applying these functional properties, I can then add and augment the system with this extra data. So, that's very useful.

**11:21** · Then there's some properties called functional properties, which means only one.

**11:28** · So, has father is a functional property. You can only have one father. You can only have one mother. That is a functional property.

**11:38** · Okay? So, that's that can serve as a constraint. So, when if you say Bob is my Bob is Jim's father, BB is Jim's father, well, the inference here is that Bob and BB are two ways of representing the same individual because that is a functional property. Can only have one.

**12:01** · So, these derivations and constraints that don't sit in the graph, they sit sort of on the side and they can help as we're going to see, I'm going to propose, when we deal with agents, how they can they can help us out. So, what about agents?

### Agents, loops, and how they break

**12:21** · Everybody's talking about agents now and everybody's talking about loops. Loops, loops, loops everywhere.

**12:28** · Loops have been around for a long time.

**12:31** · Back in the '60s, people were debating who has the best programming language?

**12:35** · Fortran or COBOL? No, mine is better.

**12:37** · No, mine is better. Oh, you don't know anything. You don't know what you're talking about.

**12:42** · Bohm and Jacopini in 1966 came out and said, "Okay, there is no real difference in programming languages if they have three aspects.

**12:51** · Sequence. I can put statement A, statement B, statement C. Fine. I have conditionals. I can have if then.

**12:58** · And the last piece, I have a loop.

**13:01** · If I have a loop, if I have iteration, if I take these three things, the the language is what's called Turing complete. Can do any can compute anything that a can be computed by computational devices from the work of Alan Turing.

**13:19** · Okay?

**13:20** · And now we're seeing this in agentic AI.

**13:24** · Agents are now have loops. Loops give us the last piece in the equation of giving us a technology that is capable of doing anything that computational devices can do.

**13:40** · The danger though of loops is that they can break.

**13:45** · If you're If you're a programmer, you know, you've all go into infinite loop.

**13:49** · Not good.

**13:51** · Loops can drift as agents start talking to each other, things get all go off off the rails. And loops can cost you money.

**14:02** · Token counts crank up as the loops continue. So, you don't you need to be careful, okay? But in a way we are revisiting some of the early stuff with symbolic AI. I would argue we're going back to the world of expert systems.

**14:20** · Which is the symbolic part of the whole thing. So, I want to show you a little example using Claude agent. So, little code here. Don't get scared, but I know nobody does Python anymore, but you got to look at what the agent's giving you and you got to you got to move in and and manipulate it. So, here's a here's a loop while true, classic Python loop. Okay? And so, we have a client.

### A Claude tool use loop with an ontology validator

**14:44** · So, we're actually So, the first little chunk here that you see, r e s p, the response, this is just some code where we have a model and we have uh we have a prompt, that's part of part of the messages, and we have a tool, and we're we're asking the LLM to solve this problem using a tool. Now, here's the here's the catch.

**15:14** · LLMs can't do anything. All they can do is give us the next word with a high probability. Amazingly, we can now have these conversations it, but they can't do anything. But, we can give it a tool, and we can give it what we want, and say, "How do you think this tool can help us get what we want?" And then the LLM will set up the parameters, and come back to us, and say, "Okay, here's my response.

**15:46** · I can't execute this tool, but I know what the input parameters are. I know what your context is. I know what your prompt is. So, here is the call that you need to make of the tool, because I can't do it. I'm the LLM. I'm just locked in this box.

**16:03** · Okay? So, the second box the second chunk is stop reason. So, stop reason means the LLM has stopped for some reason.

**16:15** · The The reason here is that it can't do anything, and if the reason is tool use, ah, now it's time. Let's go execute that tool. So, that second line, get tool. It takes the response, which is formulating the the parameters, and triggering the action.

**16:32** · Okay. Now, I have this stuff in red here. This is where I think the LLMs and other uh I'm sorry, not LLMs.

**16:41** · The ontologies and stuff can come in.

**16:43** · So, if you look down there, after the the tool is called, it said tool runs. This is where ontologies could come in.

**16:56** · The tool's going to give us information.

**16:59** · We put the information in a form that our our our our validator can use, and think about the validator as operating with this these ontologies about our domain, then we can make some sense of whether the response of the LLM is reasonable. So, this is the loop. Call a tool, check the stop reason.

**17:28** · If it's a reasonable result, then let's go with it. If it's not reasonable, go back to the LLM. Say, "Oh, this is this is not working." Or get a human in the loop. But the idea is to surround the input with checks. Now, I've got this something that you that you should be at least taking a look at if you're doing some of this coding is something called Pydantic. Pydantic is a way to specify the types of what you want the types of the parameters to be.

### Pydantic at the door, ontology at the ledger

**17:58** · Those of you who who do know Python, know Python is a unstructured type language. So, you can have a variable x = 20, x = hello, no problem. There's no typing.

**18:12** · Pydantic adds typing to that. So, you want to check your types with Pydantic and then check your results with the ontology.

**18:23** · So, Pydantic at the door, ontology at the ledger, and pure agents and by the way, your agents should try to have no side effects.

**18:32** · That helps the whole logic. Meaning, they're not running off doing something that they're they're changing they're changing things in the database not yet.

**18:40** · You want to run them through the ontology first and make sure that works.

**18:44** · Okay.

**18:45** · I only got an I've got I've got another I've just a short time. I'm going to try to show you some of the things that um that you can some logical constructs from from something called OWL, the uh the web object language for for objects.

### The errors an ontology catches that English cannot

**19:01** · So, you have these functional properties, disjoint properties. I'll just put these you can look at the slides, but essentially the errors it can catch. Look over in the the right-hand column. A second refund on the same order is a is is a problem. But ontologies could catch it, whereas it's it's very tricky to do that in in English. A payout sent to the support desk instead of the buyer. Okay?

**19:27** · You can catch that with an owl disjoint property where customer and support rep are two separate entities. Okay?

**19:34** · Uh one of may a made-up value like probably shipped. You can specify you must have certain kinds of value.

**19:44** · So, uh the status paid, shipped, or refunded, nothing else. And when you're in the pure text world, this can get this can get funky because the the LLMs are again probabilistic and um return some crazy stuff. Okay. Uh so, really what the point I want to make here is use these re- you can have a reasoner built on ontology to check keep the LLM on track, have guardrails to keep it honest. Okay?

**20:18** · And for the guardrails, I'm referring to these concepts re- these support technologies with RDFS and owl.

**20:28** · And my my bottom line is and nothing is a mistake, there's no win, no fail, only a make.

**20:37** · Okay. Feel free to reach out to me coil@burkly.

**20:40** · I've got a I've got a I've got a little website codesupreme.ai. I'm a big fan of if you're John Coltrane has a has a some jazz called uh called Love Supreme. So, I've named my site Code Supreme. And if you go there, I've got some music and it's all good. Okay.

**20:57** · Thanks very much. 20 minutes.

**20:59** · \[applause\] \[music\] Woo!