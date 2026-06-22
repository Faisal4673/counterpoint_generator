Hey -

This is a personal project. This is my first python project and mostly meant to help me learn python. 

This is a simple generator of 2-voice musical counterpoint. It creates a random list of numbers, and if that list breaks any western counterpoint rules, it tries again with a new random list.

2 random lists are compared, and if their comparisons break any rules, two new lists are generated and compared.

Thats it. The numbers are then converted into notes. 0 = C, 6 = B. All in 'c major.' Has hard limits due to the nature of random generation. It regens an entire new series each try, so asking for series of more than 16 in length gets pretty difficult.

The output is straight up note names in the terminal. You'll have to convert them yourself. Most of the library is in counterpoint_series.py

Thanks,
Faisal
