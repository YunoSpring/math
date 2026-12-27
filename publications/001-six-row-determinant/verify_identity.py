"""Exact polynomial identity in four indeterminates. Python 3 standard library."""
from itertools import combinations, permutations, product
from collections import Counter

def add_term(out, factors, multiplier):
    for term in product(*factors):
        degree = tuple(sum(i == j for block in term for i in block) for j in range(4))
        out[degree] += multiplier

def verify():
    # A monomial is an index tuple. Empty tuple is 1, empty list is 0.
    Z = [[], [], []]
    def v(i,j):
        return [[()], [(i,), (j,)], [(i,j)]]
    # Reverse the signs of both last rows. The determinant is unchanged.
    M = [v(0,1)+Z, v(2,3)+Z, Z+v(0,2), Z+v(1,3),
         v(0,3)*2, v(1,2)*2]
    lhs = Counter()
    for s in permutations(range(6)):
        sign = (-1)**sum(i > j for i,j in combinations(s,2))
        add_term(lhs,[M[i][j] for i,j in enumerate(s)],sign)
    rhs = Counter()
    pairs = list(combinations(range(4),2))
    for bits in product([0,1], repeat=6):
        term = [[(pair[b],)] for b,pair in zip(bits,pairs)]
        add_term(rhs,term,-2*(-1)**bits.count(0))
    clean = lambda v: {k:x for k,x in v.items() if x}
    if clean(lhs) != clean(rhs) or len(clean(rhs)) != 24:
        raise ValueError('coefficients disagree')
    print('All coefficients agree. 24 nonzero monomials.')

if __name__ == '__main__':
    verify()
