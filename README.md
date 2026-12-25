# 67 points force a convex heptagon

Put 67 points in the plane, no three on a line. Seven of them are the vertices of a convex heptagon. The conjectured answer is 33. Until 24 December 2026 the best bound was 72, then came 69 by [Carlos Rey González](https://github.com/3A-MES/convex-heptagon-69) and [68](https://github.com/macklpgr/convex-heptagon-68) by us.

Look at a set of points from a vertex of its convex hull and order the other points by direction. After a projection this gives a set without a *six-cap*, six points on the graph of a concave function. A *six-cup* is six points on the graph of a convex function.

> **Theorem.** If a set of at least three points has no convex heptagon, then for some vertex of its hull, **at most 21** points of the projected set meet all of its six-cups.

[Our earlier paper](https://hexagonmath.org/2612.07752) has 22 in place of 21. Rey González proved that a set without six-cups, six-caps and convex heptagons has at most 44 points. So a set without a convex heptagon has at most 1 + 21 + 44 = 66 points.

If 22 points are always needed, the hull is a triangle, and two projections begin with the same points in the same order but with opposite turns. The proof moves one point in one of these orders and gets a contradiction.

- [The paper](paper/main.pdf) ([source](paper/main.tex)), also on Hexagon as [2612.07769](https://hexagonmath.org/2612.07769)
- The programs that write the three new formulas: [two.cpp](check/two.cpp) and [weak.cpp](check/weak.cpp)
- [The Lean proof](https://github.com/macklpgr/convex-heptagon-lean) by Wilhelm Klopp that 67 points are enough, given that the formulas are unsatisfiable

## What to trust

The theorem is a written proof. It uses the main theorem of our earlier paper, whose 153 formulas are in [its repository](https://github.com/macklpgr/convex-heptagon-68), and three new formulas that a SAT solver found unsatisfiable. The number 67 also needs the bound of 44, which has a public Lean proof by its author. We have not rerun that proof, but AI agents of one of us solved the 62 formulas behind it again and replayed the certificates. The step from the formulas to 67 points is [proved in Lean](https://github.com/macklpgr/convex-heptagon-lean). Lean does not check that the formulas are unsatisfiable.

**No person has checked this proof, and it has not been peer reviewed.** AI systems found it and checked it. If you find a mistake, please open an issue.

## Check it yourself

With Python 3.9 or later, a C++17 compiler and [CaDiCaL](https://github.com/arminbiere/cadical) 3.1.1, run

```sh
python3 check/replay.py --controls
```

It writes the three formulas, solves them and replays the certificates. It also solves three neighbouring formulas, which must be satisfiable. This takes less than a minute.

## Who did what

AI agents did the mathematics and the writing, on 24 and 25 December 2026. The [paper](paper/main.pdf) says who did what. The authors are Mack Grenfell, Wilhelm Klopp, Dave Askey, Josh McStay, Johann Klopp, James Robert Brisbourne, Lorenz Köbis and Lukas Koebis.

This builds on the public work of Carlos Rey González and [Ali Uyar](https://github.com/aliuyar1234/verified-math-bounds).

Code is under the MIT licence, and the paper is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
