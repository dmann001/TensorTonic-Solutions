# Implement Dot Product

A dot product turns two lists of measurements into one number. In a linear model, one list holds feature values and the other holds the weight assigned to each feature. The sign of each contribution tells you whether that feature raises or lowers the score.

## Coordinates have to line up

Suppose a delivery costs 2 credits per kilometre and 3 credits per extra stop. A route with 4 kilometres and 1 extra stop has measurement vector $x=(4,1)$ and weight vector $y=(2,3)$. Its score is

$$
x\cdot y=4(2)+1(3)=11.
$$

Swapping the two weights changes the result even though the same four numbers are present. The meaning of a coordinate depends on its position. This is why the two vectors need the same length and a shared ordering of features.

## What a zero score means

Contributions can cancel. For $x=(2,1)$ and $y=(1,-2)$ the two contributions are 2 and $-2$. Their sum is zero even though both vectors have positive length.

Geometrically, two nonzero vectors with zero dot product are **orthogonal**, meaning they meet at a right angle. A positive dot product means the angle is acute and a negative one means it is obtuse. The zero vector also has zero dot product with every vector, but has no direction.

## Common mistakes to avoid

- **Stopping at the coordinate products** leaves several values where a single score is needed.
- **Ignoring negative signs** turns cancellations into extra contributions.
- **Reading the score as an angle** overlooks length. Doubling one vector doubles the score without changing its direction.