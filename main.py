class A:
    def method(self):
        return "A"

class B(A):
    def method(self):
        return "B"

class C(A):
    def method(self):
        return "C"

class D(B, C):
    pass

d = D()
print(d.method())

class E:
    def method(self):
        return "E"

class F(E):
    def method(self):
        return "F"

class G(E):
    def method(self):
        return "G"

class H(F, G):
    pass

h = H()
print(h.method())

class I:
    def method(self):
        return "I"

class J(I):
    def method(self):
        return "J"

class K(I):
    def method(self):
        return "K"

class L(J, K):
    pass

l = L()
print(l.method())

class M:
    def method(self):
        return "M"

class N(M):
    def method(self):
        return "N"

class O(M):
    def method(self):
        return "O"

class P(N, O):
    pass

p = P()
print(p.method())

class Q:
    def method(self):
        return "Q"

class R(Q):
    def method(self):
        return "R"

class S(Q):
    def method(self):
        return "S"

class T(R, S):
    pass

t = T()
print(t.method())

print(D.mro())
print(H.mro())
print(L.mro())
print(P.mro())
print(T.mro())