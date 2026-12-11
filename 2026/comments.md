#### Ready to go find some supplies: https://adventofcode.com/2026

For day 1 I thought "well, this is an easy one". Yeah, maybe if you know the right tools.

Day 3 gave me some troubles, not sure why. But I first counted rectangles. Surprinsingly, the rotation wasn't so difficult afterwards. Paper and pen helped here too :grin:. In the end the solution is slow (it runs in about 1.5sec for P2), but I find the code clean and concise and this is satisfying.

Haha first trouble on day 4! It took me too long, but at least I avoided bruteforce and part 2 was straightforward. So overall, I'm happy.

As I was going to plug my laptop and letting the bruteforce P2 run, I figured I misinterpreted the "any number of buttons" instruction. So I had to think a bit more, and surprinsingly, I found a way. Not fast, but reasonable (~18sec with python, almost 3sec with pypy). Edit: down to 1.5sec with python! Edit 2: finally under the second!

I liked day 6 because it's one of those puzzles where you don't really need to code to get the solution (for P2). Still, I tried to find a way to do it programmatically afterwards.

I knew day 8 P2 would involve a (way too) big number, but ran into naive implementation for part 1 anyway. Solved part 2 with recursion. I really like this kind of puzzle (even more when I get the trick :laughing:)

I finally finished day 7 P2. As I added a solver last year, I wanted to use it here. But it doesn't work here, so I had to use sympy. Too bad I couldn't solve this only with standard libraries.

Day 9 P2 is highly unefficient, with a lot of things hard coded, but it got me to the result. I first went for an approach with a heap, which was correct but ran forever on the real input. A more naive approach was better.P2 runs in ~20sec with pypy, and almost 2minutes with python. Funny to see that pypy and python do not take the same path (some `print` in the loops give different results in both cases).

I loved day 10 because I finally understood a new algorithm! I've seen A* mentionned in the past, but now I get why we use it, and how we build it.

Day 10 P2 may not be the most beautiful code, but at least I'm happy I found how to handle this.
